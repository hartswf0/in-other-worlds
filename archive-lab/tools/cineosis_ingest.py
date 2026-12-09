#!/usr/bin/env python3
"""Cuts every acquired Sound & Vision film into shots and writes them in the Cineosis Lab shot shape
(cineosis-lab/lab/DATA_CONTRACT.md). Steps mirror the lab: segment -> thumb/strip -> palette. CLIP runs after (clip_shots.mjs).
Output: cineosis/shots.json, cineosis/thumbs/, cineosis/strips/. Shot boundaries come from ffmpeg scene detection; nobody checked them by eye."""
import json, subprocess, pathlib, re, colorsys
from PIL import Image
LAB = pathlib.Path(__file__).resolve().parent.parent
OUT = LAB / "cineosis"; (OUT / "thumbs").mkdir(parents=True, exist_ok=True); (OUT / "strips").mkdir(exist_ok=True)
THRESH, MINLEN = 0.30, 0.8
def run(a): return subprocess.run(a, capture_output=True, text=True)
shots = []
for l in (LAB / "ARCHIVE-NISV/candidates.jsonl").read_text(encoding="utf-8").splitlines():
    c = json.loads(l); vids = sorted((LAB / "ARCHIVE-NISV" / c["id"] / "originals").glob("*.mp4"))
    if not vids: continue
    v = vids[0]; dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)]).stdout)
    err = run(["ffmpeg", "-hide_banner", "-i", str(v), "-vf", f"select='gt(scene,{THRESH})',showinfo", "-an", "-f", "null", "-"]).stderr
    cuts = [0.0] + [float(x) for x in re.findall(r"pts_time:([0-9.]+)", err)] + [dur]
    segs = []
    for a, b in zip(cuts, cuts[1:]):
        if b - a < MINLEN and segs: segs[-1][1] = b      # a flash or a splice: join it to the shot before
        elif b - a >= MINLEN: segs.append([a, b])
    lic = c["licence"]; year = int(c["date"][:4]); n = 0
    remote = next(f["url"] for f in c["files"] if f["url"].endswith(v.name))
    for a, b in segs:
        mid = (a + b) / 2; sid = f"nisv_{year}_{n:02d}"
        th = OUT / "thumbs" / f"{sid}.jpg"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{mid:.2f}", "-i", str(v), "-frames:v", "1", "-q:v", "4", str(th)])
        im = Image.open(th).convert("RGB"); px = list(im.resize((32, 24)).get_flattened_data())
        lum = sum(0.299 * r + 0.587 * g + 0.114 * bl for r, g, bl in px) / (255 * len(px))
        if lum < 0.06: th.unlink(); continue               # black leader
        sat = sum(colorsys.rgb_to_hsv(r / 255, g / 255, bl / 255)[1] for r, g, bl in px) / len(px)
        q = im.quantize(5, method=Image.Quantize.MEDIANCUT); pal = q.getpalette()[:15]; counts = sorted(q.getcolors(), reverse=True)
        palette = ["#%02x%02x%02x" % tuple(pal[i * 3:i * 3 + 3]) for _, i in counts]
        step = (b - a) / 8
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.2f}", "-t", f"{b - a:.2f}", "-i", str(v), "-vf", f"fps=1/{step:.4f},scale=160:120,tile=8x1", "-frames:v", "1", "-q:v", "5", str(OUT / "strips" / f"{sid}.jpg")])
        shots.append({"id": sid, "title": c["title"], "year": year, "decade": year // 10 * 10, "slug": c["id"], "page": c["record_url"],
                      "video": remote, "clip": None, "thumb": f"thumbs/{sid}.jpg", "start": round(a, 2), "end": round(b, 2), "match": round(mid, 2), "read_t": None,
                      "bw": sat < 0.08, "palette": palette, "hue": None, "lum": round(lum, 3), "sat": round(sat, 3),
                      "subjects": None, "scale": None, "xy": None, "sim": None, "signs": [], "found": [], "strip": f"strips/{sid}.jpg", "frames": 8,
                      "cutouts": [], "audio": None, "affinity": None, "aff_top": None, "segments": None, "collections": ["archaive-nisv"], "wygwyl": None,
                      "rights": {"license": lic, "attribution": "Polygoon-Profilti / Polygoon Hollands Nieuws (producent) / Nederlands Instituut voor Beeld en Geluid (beheerder)"},
                      "source_item": c["id"]})
        n += 1
    print(c["id"], n, "shots")
json.dump({"contract": "cineosis-lab/lab/DATA_CONTRACT.md (shot shape) + fields rights, source_item", "segmentation": {"tool": "ffmpeg scene", "threshold": THRESH, "min_len_s": MINLEN, "checked_by_eye": False},
           "shots": shots}, open(OUT / "shots.json", "w"), indent=1, ensure_ascii=False)
print("total", len(shots))
