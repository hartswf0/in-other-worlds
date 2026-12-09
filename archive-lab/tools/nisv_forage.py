#!/usr/bin/env python3
"""A01 forager for ARCHIVE-NISV. Fetches PeerTube video detail records for resolved seeds."""
import json, subprocess, time, pathlib
LAB = pathlib.Path(__file__).resolve().parent.parent
OUT = LAB / "ARCHIVE-NISV" / "_catalog"
SEEDS = [  # (item id, seed label from the brief, uuid resolved by API search, search term used)
 ("NISV-1970-ACHTERGELATEN-FIETSEN", "Left Behind Bicycles and Mopeds; 1970", "00663a1e-d877-4a53-9c83-0e898f0dd292", "Achtergelaten fietsen"),
 ("NISV-1927-ONKANTELBARE-REDDINGSBOOT", "Demonstration of a lifeboat which can't capsize; 1927", "3825fbb5-87ad-4aeb-bc82-42995d7ce54f", "reddingboot"),
 ("NISV-1932-MICHELIN-AUTOTREIN", "Demonstration of Michelin auto-train; 1932", "533cb45e-51c9-43cb-8e3d-2f9027a92f46", "Micheline"),
 ("NISV-1934-STROOMLIJNFIETS", "The streamlined bicycle; 1933-34", "f842c980-ad12-4488-9661-dafddc9e1d5a", "stroomlijn fiets"),
 ("NISV-1935-ZEILPROPELLOR", "Demonstration with a sail propeller; 1935", "460198c5-87dc-451d-8563-e5aaf04af995", "zeil propeller"),
 ("NISV-1939-VERAART-REGEN", "New attempt of Mr. Veraart to make rain; 1939", "c8c42555-0de8-4483-98fa-43e62277ba34", "Veraart"),
 ("NISV-1942-FIETSEN-BENEN-ARMEN", "Cycling with arms and legs; 1942", "fd7f2bc2-e76d-4232-affe-ce0147b5942d", "armen en benen"),
 ("NISV-1951-TRAININGSTOESTEL-VOETBAL", "Training device for football players; 1951", "3001fc5a-38a1-4975-8420-8b09b9ca9c7d", "voetballers"),
 ("NISV-1954-TRAPPEN-VRIJWIELEN", "1 km pedaling, 4 km freewheeling; 1954", "70f622eb-4c61-49c6-b132-9de1a5c2dc25", "trappen fiets"),
 ("NISV-1940-EXCENTRIEKE-FIETS", None, "a91bb662-b899-440c-b820-0a786b560c94", "trappen fiets"),
]
OUT.mkdir(parents=True, exist_ok=True)
rows = []
for item, seed, uuid, term in SEEDS:
    url = f"https://peertube.beeldengeluid.nl/api/v1/videos/{uuid}"
    r = subprocess.run(["curl", "-sS", "-m", "60", "-A", "archive-lab-research/1.0", "-w", "\n%{http_code}", url], capture_output=True, text=True)
    body, code = r.stdout.rsplit("\n", 1)
    if code != "200":
        rows.append({"id": item, "seed": seed, "api_url": url, "http_status": code, "status": "blocked"}); continue
    (OUT / f"{item}.peertube.json").write_text(body, encoding="utf-8")
    d = json.loads(body)
    files = list(d.get("files") or [])
    for pl in d.get("streamingPlaylists") or []: files += pl.get("files") or []
    rows.append({"id": item, "seed": seed, "search_term": term, "api_url": url, "http_status": 200,
                 "title": d["name"], "record_url": d["url"], "date": (d.get("originallyPublishedAt") or "")[:10] or None,
                 "duration_s": d["duration"], "licence": d["licence"]["label"], "tags": d.get("tags"),
                 "description": d.get("description"),
                 "files": [{"res": f["resolution"]["label"], "bytes": f["size"], "url": f.get("fileDownloadUrl") or f.get("fileUrl")} for f in files]})
    time.sleep(0.7)
(LAB / "ARCHIVE-NISV" / "candidates.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
for r in rows:
    print(r["id"], "|", r.get("date"), r.get("duration_s"), r.get("licence"), "|", r.get("title"))
    print("   ", (r.get("description") or "")[:260].replace("\n", " "))
    for f in r.get("files", []): print("    ", f["res"], f["bytes"], f["url"])
