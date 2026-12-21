#!/usr/bin/env python3
"""Write data/builds.json: one summary row per build for the index (from data/<id>.json and <id>.motion.json)."""
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for f in glob.glob(os.path.join(HERE, "data", "*.json")):
    if f.endswith((".motion.json", "builds.json", ".steps.json")):
        continue
    i = json.load(open(f))
    mp = f[:-5] + ".motion.json"
    out = None
    if os.path.exists(mp) and not i.get("static"):
        m = json.load(open(mp))
        c = [x["outcome"] for x in m["commands_log"]]
        out = {"n": len(c), "one": c.count("one"), "zero": c.count("zero"), "double": c.count("double"),
               "jam": c.count("jam"), "payload": m.get("payload", "P1"), "end": (m.get("summary") or {}).get("end_reason"),
               "kind": m.get("kind", "dispense"), "home": c.count("home"), "miss": c.count("miss")}
    con = i.get("connect") or {}
    sp = f[:-5] + ".steps.json"
    st = json.load(open(sp)) if os.path.exists(sp) else None
    rows.append({"id": i["id"], "title": i["title"], "species": i["species"], "lineage": i["lineage"],
                 "group": i.get("group"), "order": i.get("order", 99), "note": i.get("note"),
                 "static": bool(i.get("static")) or out is None, "real_parts": i["real_parts"],
                 "custom": len(i.get("custom") or []), "components": con.get("components"),
                 "self_contained": con.get("self_contained"), "gates_passed": i.get("gates_passed"),
                 "motor": i.get("motor"), "run": out,
                 "pieces": st["parts_total"] + len(i.get("custom") or []) if st else i["real_parts"],
                 "steps": st["steps_total"] if st else None, "bags": len(st["bags"]) if st else None,
                 "subassemblies": [a["name"] for a in st["assemblies"][1:] if a["steps"]] if st else [],
                 "book": os.path.exists(os.path.join(HERE, "books", i["id"] + ".pdf"))})
rows.sort(key=lambda r: r["order"])
json.dump(rows, open(os.path.join(HERE, "data", "builds.json"), "w"), indent=1)
print(len(rows), "builds")
# embed each thumbnail as a data: URI, so the index shows pictures even where the page cannot load image files
import base64
for r in rows:
    for ext, mime in ((".webp", "image/webp"), (".jpg", "image/jpeg")):   # light box art first, old render as fallback
        t = os.path.join(HERE, "data", "thumbs", r["id"] + ext)
        if os.path.exists(t):
            r["thumb"] = f"data:{mime};base64," + base64.b64encode(open(t, "rb").read()).decode()
            break
json.dump(rows, open(os.path.join(HERE, "data", "builds.json"), "w"), indent=1)
