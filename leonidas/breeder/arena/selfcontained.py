"""SELF-CONTAINED, FULLY BUILT rule (user requirement, hard gate; part of G7 since 2026-12-21) and the G10
change-part check.

    /home/user/s3dvenv/bin/python selfcontained.py BUILD_DIR      # BUILD_DIR = <run>/ (holds export/ + machine.json)

check(workdir, machine):
  1. arena/to_ldraw.py  workdir/export/machine.trace.json -> workdir/model.mpd (+ workdir/ldraw_report.json)
  2. arena/connect.py   workdir/model.mpd                  -> workdir/connect.json
     (real LDraw geometry: stud planes + coaxial Technic lines; a geometric check, NOT a physical build)
  3. sensor on the ball path: a real sensor part (26912 Boost Colour & Distance, 37308 Colour, 37316 Distance) whose
     world bounding box lies within SENSOR_GAP_MM of the outlet marker box (the arena's ideal counting box is the
     model of that real sensor, so the real part must sit at it). SENSOR_GAP_MM = 16 mm = one ball diameter: ASSUMED.
  passes when custom_parts == 0 (to_ldraw: every part a real LDraw part), connect.py self_contained is true
  (1 component, motor 21980 + Pybricks hub + sensor in it) and a sensor is on the ball path.

change_diff(p1_dir, class_dir, declared_c, declared_p1): the parts that differ between the P1 build and a payload
class build (LEONIDAS_PAYLOAD=<class>): names present in only one, or the same name with a different world bbox
(> 0.05 mm). Allowed: the class's declared change part (at most one) and the P1 build's own declared change part.
"""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
SENSOR_IDS = {"26912": "Boost Colour & Distance Sensor", "37308": "SPIKE Colour Sensor", "37316": "SPIKE Distance Sensor"}
SENSOR_GAP_MM = 16.0        # ASSUMED: one ball diameter between the sensor's bbox and the outlet (counting) box
BBOX_TOL_MM = 0.05


def _leaves(node, out):
    kids = node.get("parts") or []
    if not kids and node.get("bbox"):
        out.append(node)
    for k in kids:
        _leaves(k, out)
    return out


def leaves(trace_path):
    """Every part (leaves + joint parents with their own bbox: to_ldraw.all_parts), markers excluded."""
    import to_ldraw
    parts, _ = to_ldraw.all_parts(json.load(open(trace_path)), trace_path)
    return [p for p in parts if not p["name"].startswith("marker")]


def _pid(name):
    import loader
    return loader.ldraw_id(name)


def _box_gap_mm(a, b):
    a, b = np.array(a, float) * 1000, np.array(b, float) * 1000
    d = np.maximum(0.0, np.maximum(a[0] - b[1], b[0] - a[1]))
    return float(np.linalg.norm(d))


def _run(cmd, timeout=300):
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout[-3000:], p.stderr[-2000:]


def check(workdir, machine=None):
    trace = os.path.join(workdir, "export", "machine.trace.json")
    out = {"rule": "0 custom parts; connect.py self_contained (1 component; motor 21980 + Pybricks hub + sensor "
                   "connected); a real sensor (26912/37308/37316) within %.0f mm of the outlet box (ASSUMED)" % SENSOR_GAP_MM,
           "rung": "geometric check on real LDraw geometry (connect.py), not a physical build"}
    if not os.path.exists(trace):
        out.update({"pass": False, "reason": f"no {trace} (the GLB/trace export failed): cannot check the build"})
        return out
    mpd, lrep, cj = (os.path.join(workdir, f) for f in ("model.mpd", "ldraw_report.json", "connect.json"))
    rc, so, se = _run([PY, os.path.join(HERE, "to_ldraw.py"), trace, mpd, "--report", lrep])
    if rc != 0 or not os.path.exists(lrep):
        out.update({"pass": False, "reason": "to_ldraw.py failed: " + se[-500:]})
        return out
    L = json.load(open(lrep))
    rc, so, se = _run([PY, os.path.join(HERE, "connect.py"), mpd, "--json", cj])
    if not os.path.exists(cj):
        out.update({"pass": False, "reason": "connect.py failed: " + se[-500:]})
        return out
    C = json.load(open(cj))
    # sensor on the ball path
    sens = []
    outlet = (machine or {}).get("markers", {}).get("outlet")
    for p in leaves(trace):
        pid = _pid(p["name"])
        if pid in SENSOR_IDS:
            sens.append({"part": p["name"], "id": pid,
                         "gap_to_outlet_mm": None if outlet is None else round(_box_gap_mm(p["bbox"], outlet), 2)})
    on_path = [s for s in sens if s["gap_to_outlet_mm"] is not None and s["gap_to_outlet_mm"] <= SENSOR_GAP_MM]
    custom = max(len(L.get("custom", [])), int(C.get("custom_parts", 0)))
    ok = custom == 0 and bool(C.get("self_contained")) and bool(on_path)
    why = []
    if custom:
        why.append(f"{custom} custom (non-LDraw) part(s): {L.get('custom')[:6]}")
    if not C.get("self_contained"):
        why.append(f"connect.py: {C.get('components')} components, electronics {C.get('electronics_connected')}, "
                   f"{len(C.get('floating', []))} floating part(s)")
    if not on_path:
        why.append("no real sensor (26912/37308/37316) at the outlet box" + (f" (sensors: {sens})" if sens else " (none in the build)"))
    out.update({
        "pass": ok, "custom_parts": custom, "custom": L.get("custom", [])[:20], "real_parts": L.get("real"),
        "ldraw_unmatched": L.get("unmatched", [])[:10], "max_fit_err_ldu": L.get("max_fit_err_ldu"),
        "self_contained": bool(C.get("self_contained")), "components": C.get("components"),
        "largest_component": C.get("largest_component"), "connected_fraction": C.get("connected_fraction"),
        "links": C.get("links"), "electronics_connected": C.get("electronics_connected"),
        "floating": C.get("floating", [])[:15], "sensors": sens, "sensor_on_ball_path": bool(on_path),
        "files": {"mpd": os.path.relpath(mpd, workdir), "ldraw_report": os.path.relpath(lrep, workdir),
                  "connect": os.path.relpath(cj, workdir)},
        "why": "; ".join(why) if why else "self-contained: 0 custom, 1 component, motor + hub + sensor connected, sensor at the outlet",
    })
    return out


def _bboxes(trace_path):
    out = {}
    for p in leaves(trace_path):
        out.setdefault(p["name"], []).append(np.array(p["bbox"], float) * 1000)
    return out


def change_diff(p1_dir, class_dir, declared_c, declared_p1=()):
    """Which parts differ between the P1 build and a class build; are they exactly the declared change part?"""
    A = _bboxes(os.path.join(p1_dir, "export", "machine.trace.json"))
    B = _bboxes(os.path.join(class_dir, "export", "machine.trace.json"))
    diff = []
    for n in sorted(set(A) | set(B)):
        a, b = A.get(n, []), B.get(n, [])
        if len(a) != len(b) or any(np.abs(x - y).max() > BBOX_TOL_MM for x, y in zip(sorted(a, key=lambda v: v.ravel().tolist()),
                                                                                  sorted(b, key=lambda v: v.ravel().tolist()))):
            diff.append(n)
    declared_c, declared_p1 = list(declared_c or []), list(declared_p1 or [])
    allowed = set(declared_c) | set(declared_p1)
    undeclared = [n for n in diff if n not in allowed]
    missing = [n for n in declared_c if n not in B]
    ids = {n: _pid(n) for n in declared_c}
    reasons = []
    if len(declared_c) > 1:
        reasons.append(f"{len(declared_c)} change parts declared (at most one per class)")
    if undeclared:
        reasons.append(f"undeclared differences from the P1 build: {undeclared[:8]}")
    if missing:
        reasons.append(f"declared change part(s) not in the class build: {missing}")
    bad_id = [n for n, i in ids.items() if not i]
    if bad_id:
        reasons.append(f"change part(s) without an LDraw ID: {bad_id}")
    return {"declared": declared_c, "differs": diff, "undeclared": undeclared, "missing": missing, "ldraw_ids": ids,
            "ok": not reasons, "why": "; ".join(reasons) if reasons else
            (f"change part {declared_c[0]} only" if declared_c else "no change part: identical build")}


if __name__ == "__main__":
    sys.path.insert(0, HERE)
    wd = sys.argv[1]
    mj = os.path.join(wd, "machine.json")
    print(json.dumps(check(wd, json.load(open(mj)) if os.path.exists(mj) else None), indent=1))
