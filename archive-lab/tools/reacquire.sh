#!/usr/bin/env bash
# Fetches again every file that acquisition_log.jsonl records as acquired, to the same local path.
# Then compares SHA-256 with the logged value. Run from archive-lab/. Needs network access to the archive hosts.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 - <<'PY'
import json, subprocess, hashlib, pathlib
seen = {}
for l in open("acquisition_log.jsonl", encoding="utf-8"):
    r = json.loads(l)
    if r["acquisition_status"] == "acquired" and r.get("source_url"): seen[r["local_path"]] = r  # user uploads have no URL; a person must supply them again
for path, r in seen.items():
    p = pathlib.Path(path)
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["curl", "-sSL", "-m", "300", "-A", "archive-lab-research/1.0", "-o", str(p), r["source_url"]], check=False)
    ok = p.exists() and hashlib.sha256(p.read_bytes()).hexdigest() == r["sha256"]
    print("OK      " if ok else "MISMATCH", path)
PY
