#!/usr/bin/env python3
"""Assigns every SCION in the Atlas catalog to a station of the archive work, and states what it needs from the archive.
Usage: python3 tools/scion_dispatch.py PATH_TO_BOLAS_REPO
Reads: scion/atlas.html (catalog), the SCION registries in the two repositories, manifest.json, cineosis/shots.json. Writes: scion/dispatch.json.
The assignment uses the family of the SCION and keywords in its own text. It is INFERRED. No SCION instruction was executed by this script."""
import json, re, sys, pathlib, collections
LAB = pathlib.Path(__file__).resolve().parent.parent
BOLAS = pathlib.Path(sys.argv[1]) / "paeleo"
atlas = (LAB / "scion" / "atlas.html").read_text(encoding="utf-8")
CAT = json.loads(re.search(r'<script[^>]*id="catalog"[^>]*>(.*?)</script>', atlas, re.S).group(1))
pae = {x["id"]: x for x in json.loads((BOLAS / "scion/swarms.json").read_text())}
mesa_raw = json.loads((BOLAS / "mesa-chip/swarms.json").read_text()) if (BOLAS / "mesa-chip/swarms.json").exists() else []
mesa = {str(x.get("id")): x for x in (mesa_raw if isinstance(mesa_raw, list) else next((v for v in mesa_raw.values() if isinstance(v, list)), []))}
allw = {x["id"]: x for x in json.loads((BOLAS / "allways/scion/scion-allways.json").read_text())}
iow_html = (LAB.parent / "library" / "scion.html").read_text(encoding="utf-8")
i = iow_html.index("const records=") + len("const records="); iow = {x["site_id"]: x for x in json.JSONDecoder().raw_decode(iow_html, i)[0]}
def first(s, n=260):
    s = re.sub(r"\s+", " ", s or "").strip(); m = re.match(r"(.+?[.!?])(\s|$)", s); s = m.group(1) if m else s
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "…"
def section(md, pat):
    m = re.search(pat + r"[^\n]*\n+(.+?)(?:\n##|\Z)", md or "", re.S); return m.group(1) if m else ""
STATIONS = {  # id: (name, what the station does in the archive work, material it takes)
 "FORAGE": ("Forage and provenance", "Find items, record source, date, licence. Keep the chain from record to file.", "catalog records"),
 "SEGMENT": ("Segment and label", "Cut films into shots, objects and tracks. Give pointers, not readings.", "films"),
 "READ": ("Read and witness", "State what a shot or a listing shows, with timecode or page. One reader at a time.", "shots, listings"),
 "RECONSTRUCT": ("Reconstruct a mechanism", "Build a model that runs, from a documented machine, program or event. Test it.", "mechanism films, program listings"),
 "OPERATE": ("Operate on shots", "Apply a rule of selection or order to shots. Export an edit list.", "labelled shots"),
 "REMANIFEST": ("Re-manifest", "Render archive material in another visual system. The output is synthetic and must say so.", "frames with adaptation rights, cut-outs"),
 "EXHIBIT": ("Exhibit and interface", "Give a public a way to act on the archive.", "all records, shots"),
 "COORDINATE": ("Coordinate and audit", "Order the other stations. Check gates. Record failures.", "logs, test results"),
}
FAMILY = {("PAE", "Archives & Provenance"): "FORAGE", ("PAE", None): "REMANIFEST", ("MESA", None): "REMANIFEST", ("META", None): "COORDINATE", ("VID", None): "EXHIBIT",
 ("OUL", "Compiler"): "COORDINATE", ("OUL", None): "OPERATE", ("ALL", "Interactive and database media"): "EXHIBIT", ("ALL", "Observational and collective documentaries"): "READ", ("ALL", None): "OPERATE",
 ("IOW", "archive"): "RECONSTRUCT", ("IOW", "physical"): "RECONSTRUCT", ("IOW", "world"): "RECONSTRUCT", ("IOW", "engineering"): "SEGMENT", ("IOW", "cinema"): "OPERATE", ("IOW", "creative"): "OPERATE"}
# What the archive does not hold yet. Keyword → missing material. Checked against the SCION's own list of primitives or state.
MISSING = [("cutouts", r"cut-?out|matte|mask|segment(ation)? mask|\brig\b|joint|puppet|mesh|skeleton|depth|silhouette|layer", "cut-outs or masks (no segmentation was run; shots have cutouts: [])"),
 ("sound", r"sound|audio|stem|voice|music|narrat|laugh|speech|song", "sound analysis (the audio tracks were not analysed)"),
 ("words", r"caption|subtitle|transcript|intertitle|word|lettering|text line|utterance", "transcripts or intertitles (none were made)"),
 ("people", r"participant|testimon|interview|contributor|community|user-submitted|consent|audience", "living participants with consent"),
 ("apparatus", r"circuit|voltage|hardware|source code|firmware|schematic|console|punched|tape|loom|lens|projector", "the original apparatus, or its technical documents"),
 ("readings", r"reading|annotation|critic|reviewer|human judg", "human readings of the shots (none exist; CLIP gives pointers only)"),
 ("colour", r"colou?r|chroma|hue", "colour material (most of the ten films are black and white)")]
ENACTED = {"ALL:056": "cineosis/operator.js pairingCut · T-SCION-PAIR-1", "OUL:cercle-vicieux": "cineosis/operator.js palindromeCut · T-SCION-PAL-1, T-SCION-PAL-2", "IOW:S064": "cineosis/operator.js slotsCut · T-SCION-SLOT-1, M-SCION-SLOT-2"}
out = []
for c in CAT:
    ns, says, needs, inv, mode = c["ns"], "", "", [], None
    if ns == "PAE":
        r = pae.get(c["key"], {}); says = first(section(r.get("prompt"), r"## 1 · Creative theorem to prove")); needs = first(section(r.get("prompt"), r"## 2 · Native formal language"), 400)
    elif ns == "MESA":
        r = mesa.get(str(c["key"]), {}); says = first(section(r.get("prompt"), r"## 1 ·")); needs = first(section(r.get("prompt"), r"## 2 ·"), 400)
    elif ns == "ALL":
        r = allw.get(c["key"], {}); says = first(r.get("creative_theorem")); needs = "; ".join(r.get("native_primitives", [])); inv = r.get("protected_invariants", []); mode = r.get("execution_mode")
    elif ns == "IOW":
        r = iow.get(c["key"], {}); says = first(r.get("goal")); needs = r.get("atomic_state", ""); inv = [r["proof"]] if r.get("proof") else []
    elif ns in ("OUL", "VID", "META"):
        p = None
        if isinstance(c["key"], str) and "raw.githubusercontent.com/hartswf0/bolas/main/" in c["key"]: p = BOLAS.parent / c["key"].split("/bolas/main/")[1]
        elif isinstance(c["key"], str) and "/in-other-worlds/main/" in c["key"]: p = LAB.parent / c["key"].split("/in-other-worlds/main/")[1]
        md = p.read_text(encoding="utf-8") if p and p.exists() else ""
        says = first(section(md, r"## 2 · Creative thesis") or section(md, r"## .*?(thesis|theorem|purpose|mission)") or "")
        needs = first(section(md, r"## 3 ·"), 400) if ns == "OUL" else ""; inv = [first(section(md, r"## 4 · Invariants"), 300)] if section(md, r"## 4 · Invariants") else []
    station = FAMILY.get((ns, c["family"])) or FAMILY[(ns, None)]
    hay = f"{c['title']} {needs}".lower()
    missing = [{"key": k, "what": w} for k, pat, w in MISSING if re.search(pat, hay)]
    if station == "REMANIFEST" and not any(m["key"] == "cutouts" for m in missing): missing.insert(0, {"key": "cutouts", "what": MISSING[0][2]})
    # An In Other Worlds SCION has its own subject (for example Spacewar! or Sketchpad). That subject is not in the two archives. Only its method can move.
    state = "enacted" if c["id"] in ENACTED else ("needs" if missing else ("transfer" if ns == "IOW" else ("ready" if (says or needs) else "unread")))
    poex = bool(re.search(r"poem|po[eè]me|sonnet|text|writer|oulipo|alamo|house of dust|eliza|adventure|permut|combinat|hypertext|ars brevis|note g", c["title"].lower() + " " + says.lower()))
    habitat = "POEX+NISV" if ns == "OUL" else ("POEX" if poex and ns == "IOW" else ("ALL" if station in ("FORAGE", "EXHIBIT", "COORDINATE") else ("NISV" if station != "RECONSTRUCT" else ("POEX" if poex else "NISV"))))
    out.append({"id": c["id"], "ns": ns, "title": c["title"], "family": c["family"], "source": c["source"], "instruction": c["key"] if isinstance(c["key"], str) and c["key"].startswith("http") else c["source"],
                "registry_status": c["status"], "says": says, "needs": needs, "invariants": inv[:4], "mode": mode, "station": station, "habitat": habitat, "missing": missing, "state": state, "enacted": ENACTED.get(c["id"])})
man = json.loads((LAB / "manifest.json").read_text()); shots = json.loads((LAB / "cineosis" / "shots.json").read_text())["shots"]
holdings = [{"id": r["id"], "archive": r["archive_id"], "title": r["title"], "date": r["date"], "status": r["status"], "license": r["rights"]["license"], "adaptation": r["rights"].get("adaptation"),
             "record_url": r["record_url"], "shots": sum(s["source_item"] == r["id"] for s in shots), "mechanism": r["mechanism"]} for r in man["records"]]
unlock = collections.Counter(m["key"] for s in out for m in s["missing"])
only = collections.Counter(s["missing"][0]["key"] for s in out if len(s["missing"]) == 1)
doc = {"generated_from": "scion/atlas.html (SCION Atlas snapshot 2026-12-09) and the registries in hartswf0/bolas and hartswf0/in-other-worlds", "epistemic_type": "INFERRED",
       "method": "Station from namespace and family. Missing material from keywords in the SCION's own primitives or state. Not checked by a person. No instruction was executed to make this file.",
       "stations": {k: {"name": v[0], "does": v[1], "takes": v[2]} for k, v in STATIONS.items()},
       "counts": {"scions": len(out), "by_station": collections.Counter(s["station"] for s in out), "by_state": collections.Counter(s["state"] for s in out), "by_habitat": collections.Counter(s["habitat"] for s in out),
                  "blocked_by_material": dict(unlock), "unlocked_by_one_material_alone": dict(only)},
       "states": {"enacted": "One clause runs over the archive shots, with a test of the SCION's own invariant.", "ready": "The archive holds the material that the SCION names. Not run.", "needs": "The SCION names material that the archive does not hold yet.", "transfer": "The SCION has its own subject outside the two archives. Its method can move to an archive item. Not run.", "unread": "No statement was found in the local registry."},
       "missing_material": {k: w for k, _, w in MISSING}, "holdings": holdings, "scions": out}
(LAB / "scion" / "dispatch.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(json.dumps(doc["counts"], indent=1)); print("no statement found:", sum(not s["says"] for s in out), collections.Counter(s["ns"] for s in out if not s["says"]))
