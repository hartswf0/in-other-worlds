#!/usr/bin/env python3
"""A02 acquisition tool. Downloads one URL, checks it, and appends a record to acquisition_log.jsonl.
Usage: acquire.py URL DEST_PATH [--note TEXT]
The tool does not send custom browser headers and does not retry refused requests."""
import sys, os, json, hashlib, subprocess, datetime, pathlib
LAB = pathlib.Path(__file__).resolve().parent.parent
LOG = LAB / "acquisition_log.jsonl"
SIGS = [(b"%PDF", "application/pdf"), (b"\x89PNG", "image/png"), (b"\xff\xd8\xff", "image/jpeg"),
        (b"<?xml", "text/xml"), (b"GIF8", "image/gif"), (b"OggS", "application/ogg"), (b"\x1aE\xdf\xa3", "video/webm")]
def sniff(b):
    for sig, mime in SIGS:
        if b.startswith(sig): return mime
    if b[4:8] == b"ftyp": return "video/mp4"
    s = b.lstrip()[:200].lower()
    if s.startswith(b"<!doctype html") or s.startswith(b"<html"): return "text/html"
    if s[:1] in (b"{", b"["): return "application/json"
    return None
def main():
    url, dest = sys.argv[1], pathlib.Path(sys.argv[2])
    note = sys.argv[4] if len(sys.argv) > 4 and sys.argv[3] == "--note" else None
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    r = subprocess.run(["curl", "-sSL", "-m", "300", "-A", "archive-lab-research/1.0", "-o", str(tmp),
                        "-w", "%{http_code}\t%{content_type}\t%{url_effective}", url], capture_output=True, text=True)
    parts = (r.stdout or "\t\t").split("\t")
    code, ctype, eff = (parts + ["", "", ""])[:3]
    rec = {"retrieved_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
           "source_url": url, "effective_url": eff, "http_status": int(code) if code.isdigit() else None,
           "server_content_type": ctype or None, "note": note}
    ok = r.returncode == 0 and code == "200" and tmp.exists()
    if ok:
        data = tmp.read_bytes()
        rec.update({"local_path": str(dest.resolve().relative_to(LAB)), "bytes": len(data),
                    "sha256": hashlib.sha256(data).hexdigest(), "signature_mime": sniff(data[:512]),
                    "acquisition_status": "acquired"})
        tmp.replace(dest)
    else:
        if tmp.exists(): tmp.unlink()
        rec.update({"local_path": None, "bytes": None, "sha256": None, "signature_mime": None,
                    "acquisition_status": "failed", "error": (r.stderr or "").strip()[:300] or f"HTTP {code}"})
    with LOG.open("a", encoding="utf-8") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(rec["acquisition_status"], rec["http_status"], rec.get("bytes"), rec.get("signature_mime"), dest.name)
if __name__ == "__main__": main()
