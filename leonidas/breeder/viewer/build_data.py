#!/usr/bin/env python3
"""Build the three.js viewer's data for one design.

Writes, into viewer/data/:
  <id>.mpd   one PACKED LDraw file: the main model holds one submodel per sim link (link_<i>.ldr), and every
             LDraw part / primitive those use is embedded (0 FILE ...), so the page needs no parts library.
  <id>.json  facts for the page: link names, link rest poses, the custom (not-LEGO) boxes, referee gates,
             connect.py result, markers.

Usage: build_data.py ID MACHINE.json TRACE.json [--report REPORT.json] [--connect CONNECT.json]
                     [--title T] [--species S] [--lineage L]
The motion file (<id>.motion.json) comes from arena/record_motion.py.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ARENA = os.path.join(HERE, "..", "arena")
sys.path.insert(0, os.path.join(HERE, "..", "..", "forge", "facts", "tools"))
from ldraw_bbox import Library, DEFAULT_LIB  # noqa: E402


def refs(text):
    out = []
    for line in text.splitlines():
        t = line.split()
        if len(t) >= 15 and t[0] == "1":
            out.append(" ".join(t[14:]))
    return out


def pack(lib, top_refs):
    """Embed every referenced library file once (recursively). Returns list of (name, text)."""
    seen, files, stack = set(), [], list(top_refs)
    while stack:
        r = stack.pop()
        key = r.replace("\\", "/").lower()
        if key in seen:
            continue
        seen.add(key)
        try:
            path = lib.find(r)
        except FileNotFoundError:
            print("missing in library:", r, file=sys.stderr)
            continue
        text = open(path, encoding="utf-8", errors="replace").read()
        text = "\n".join(l for l in text.splitlines() if not l.startswith("0 FILE") and not l.startswith("0 NOFILE"))
        files.append((key, text))
        stack.extend(refs(text))
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("id")
    ap.add_argument("machine")
    ap.add_argument("trace")
    ap.add_argument("--report")
    ap.add_argument("--connect")
    ap.add_argument("--title", default="")
    ap.add_argument("--species", default="")
    ap.add_argument("--lineage", default="")
    ap.add_argument("--note", default="")
    ap.add_argument("--group", default="")
    ap.add_argument("--order", type=int, default=0)
    a = ap.parse_args()
    out_dir = os.path.join(HERE, "data")
    os.makedirs(out_dir, exist_ok=True)
    static = a.machine == "-"          # no referee machine: one fixed link, no motion
    machine = json.load(open(a.machine)) if not static else {"links": {"static": {"parts": [], "world_T": None}}}
    ldraw_in = a.trace.lower().endswith((".mpd", ".ldr"))   # an LDraw file given directly (e.g. FORGE's model)
    con_auto = None
    with tempfile.TemporaryDirectory() as td:
        mpd = os.path.join(td, "named.mpd")
        if ldraw_in:
            open(mpd, "w").write(open(a.trace).read())
        else:
            subprocess.run([sys.executable, os.path.join(ARENA, "to_ldraw.py"), a.trace, mpd, "--names"], check=True,
                           stdout=subprocess.DEVNULL)
        lines = open(mpd).read().splitlines()
        if not a.connect:   # no saved connect.py result: compute it on this LDraw
            cj = os.path.join(td, "connect.json")
            subprocess.run([sys.executable, os.path.join(ARENA, "connect.py"), mpd, "--json", cj],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if os.path.exists(cj):
                con_auto = json.load(open(cj))
    if ldraw_in:   # keep the file's own sections; its first FILE becomes link_0.ldr
        secs, cur = [], None
        for ln in lines:
            if ln.startswith("0 FILE "):
                cur = [ln[7:].strip(), []]
                secs.append(cur)
            elif ln.startswith("0 NOFILE"):
                cur = None
            elif cur is not None:
                cur[1].append(ln)
        if not secs:
            secs = [["main", lines]]
        by_name = [(f"p{i}", l) for i, l in enumerate(x for x in secs[0][1] if x.startswith("1 "))]
        customs = []
    # part name -> LDraw line ; custom comments
    else:
        by_name, customs, pending = [], [], None   # list: the trace may repeat a part name
    for ln in ([] if ldraw_in else lines):
        if ln.startswith("0 // part "):
            pending = ln[len("0 // part "):].strip()
        elif ln.startswith("1 ") and pending:
            by_name.append((pending, ln))
            pending = None
        elif ln.startswith("0 // CUSTOM"):
            m = re.search(r":\s*(\S+)(?:\s+bbox_mm=(\[.*\]))?", ln)
            if m:
                customs.append({"name": m.group(1), "bbox_mm": json.loads(m.group(2)) if m.group(2) else None})
    links = list(machine["links"].keys())
    part_link = {}
    for li, ln in enumerate(links):
        for p in machine["links"][ln]["parts"]:
            part_link[p["name"]] = li
    # custom parts: the referee's own part record gives the link and the world bounds
    for c in customs:
        c["link"] = part_link.get(c["name"], 0)
        for p in machine["links"][links[c["link"]]]["parts"]:
            if p["name"] == c["name"]:
                c["bounds_world_m"] = p.get("bounds_world")
    link_lines = {i: [] for i in range(len(links))}
    unassigned = 0
    for name, l in by_name:
        li = 0 if static else part_link.get(name)
        if li is None:   # the referee may have renamed a repeated name with a suffix
            li = next((v for k, v in part_link.items() if k.startswith(name)), None)
        if li is None:
            unassigned += 1
            li = 0
        link_lines[li].append(l)
    main_name = f"{a.id}.mpd"
    body = [f"0 FILE {main_name}", f"0 {a.title or a.id} (LEONIDAS breeder viewer, packed)", f"0 Name: {main_name}",
            "0 Author: LEONIDAS viewer/build_data.py (geometric export of a simulated design; not a verified build)"]
    for i in range(len(links)):
        body.append(f"1 16 0 0 0 1 0 0 0 1 0 0 0 1 link_{i}.ldr")
    body.append("0 NOFILE")
    all_refs = []
    own = set()
    if ldraw_in:
        body += [f"0 FILE link_0.ldr", "0 Name: link_0.ldr"] + secs[0][1] + ["0 NOFILE"]
        all_refs += refs("\n".join(secs[0][1]))
        for nm, sl in secs[1:]:
            body += [f"0 FILE {nm}"] + sl + ["0 NOFILE"]
            own.add(nm.replace("\\", "/").lower())
            all_refs += refs("\n".join(sl))
        all_refs = [r for r in all_refs if r.replace("\\", "/").lower() not in own]
        real = sum(1 for nm_l in all_refs)
    else:
        for i in range(len(links)):
            body += [f"0 FILE link_{i}.ldr", f"0 link {links[i]}", f"0 Name: link_{i}.ldr"] + link_lines[i] + ["0 NOFILE"]
            all_refs += refs("\n".join(link_lines[i]))
    lib = Library(DEFAULT_LIB)
    for key, text in pack(lib, all_refs):
        # three.js LDrawLoader looks up s/... as parts/s/... and 48/... as p/48/...
        if key.startswith("s/"):
            key = "parts/" + key
        elif key.startswith("48/"):
            key = "p/" + key
        body += [f"0 FILE {key}", text, "0 NOFILE"]
    open(os.path.join(out_dir, main_name), "w").write("\n".join(body) + "\n")
    rep = json.load(open(a.report)) if a.report and os.path.exists(a.report) else None
    gates = None
    if rep:
        v = rep.get("verdict", rep)
        gates = {k: {"status": g.get("status"), "why": g.get("why")} for k, g in (v.get("gates") or {}).items()}
    con = json.load(open(a.connect)) if a.connect and os.path.exists(a.connect) else con_auto
    info = {
        "id": a.id, "title": a.title, "species": a.species, "lineage": a.lineage, "note": a.note,
        "links": links,
        "link_rest_T": {ln: machine["links"][ln].get("world_T") for ln in links},
        "link_parts": {ln: len(link_lines[i]) for i, ln in enumerate(links)},
        "static": static,
        "real_parts": (con or {}).get("parts", len(by_name)) if ldraw_in else len(by_name), "custom": customs, "unassigned_parts": unassigned,
        "markers": machine.get("markers"),
        "gates": gates, "gates_passed": (rep or {}).get("verdict", {}).get("gates_passed") if rep else None,
        "connect": {k: con.get(k) for k in ("parts", "custom_parts", "components", "largest_component",
                                             "self_contained", "electronics_connected", "floating")} if con else None,
        "motor": machine.get("META", {}).get("motor"),
        "group": a.group, "order": a.order,
    }
    json.dump(info, open(os.path.join(out_dir, f"{a.id}.json"), "w"), indent=1)
    print(json.dumps({"id": a.id, "links": len(links), "real_parts": len(by_name), "custom": len(customs),
                      "unassigned": unassigned, "mpd_kB": os.path.getsize(os.path.join(out_dir, main_name)) // 1024}))


if __name__ == "__main__":
    main()
