"""Stage 1 of the loader: build a candidate program in a fresh process and export it.

Usage (normally called by loader.py in a subprocess with a timeout):
    s3dvenv/bin/python build_candidate.py CANDIDATE.py OUTDIR

Writes OUTDIR/machine.urdf (+ machine_meshes/*.obj), OUTDIR/machine.glb (+ .trace.json),
OUTDIR/meta.json  ({"META": ..., "ok": true} or {"ok": false, "error": ...}).
"""
import importlib.util
import json
import os
import sys
import time
import traceback


def main():
    cand, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    t0 = time.time()
    res = {"ok": False, "candidate": os.path.abspath(cand)}
    try:
        import sand3d as s3d
        res["sand3d_version"] = getattr(s3d, "__version__", "?")
        spec = importlib.util.spec_from_file_location("candidate", cand)
        mod = importlib.util.module_from_spec(spec)
        sys.path.insert(0, os.path.dirname(os.path.abspath(cand)))
        spec.loader.exec_module(mod)
        if not hasattr(mod, "build"):
            raise RuntimeError("candidate defines no build()")
        meta = getattr(mod, "META", None)
        if not isinstance(meta, dict):
            raise RuntimeError("candidate defines no META dict")
        root = mod.build()
        s3d.export(root, os.path.join(out, "machine.urdf"))
        try:
            s3d.export(root, os.path.join(out, "machine.glb"), trace=True)
            res["glb"] = True
        except Exception as e:  # GLB is for viewing only; physics needs the URDF
            res["glb"] = False
            res["glb_error"] = repr(e)
        res["META"] = json.loads(json.dumps(meta, default=str))
        res["ok"] = True
    except Exception as e:
        res["error"] = repr(e)
        res["traceback"] = traceback.format_exc()
    res["build_seconds"] = round(time.time() - t0, 3)
    with open(os.path.join(out, "meta.json"), "w") as f:
        json.dump(res, f, indent=1)
    sys.exit(0 if res["ok"] else 1)


if __name__ == "__main__":
    main()
