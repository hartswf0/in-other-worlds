#!/usr/bin/env python3
"""Mark bench, run 1. Joins the two blind readings with the key and adds two measured properties per mark:
the nearest look-alike (overlap of the filled shapes at 48 px) and survival at 20 px (overlap after shrinking and re-enlarging).
The readings themselves were made once by two model readers and are stored in research/visual/blind/; this script only scores them."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
B = ROOT / "research/visual/blind"


def build():
    import numpy as np
    from PIL import Image
    marks = json.loads((ROOT / "design/marks.json").read_text())["marks"]
    key = json.loads((B / "key.json").read_text()); gloss = {int(k): v for k, v in json.loads((ROOT / "research/visual/mark-glosses.json").read_text()).items()}
    code_of = {v: k for k, v in key["marks"].items()}
    R = [(json.loads((B / ("reader%d-phase1.json" % i)).read_text()), json.loads((B / ("reader%d-phase2.json" % i)).read_text())) for i in (1, 2)]
    def mask(m, size):
        a = np.zeros((192, 192), bool) if m["id"][0] != "e" else np.zeros((320, 320), bool)
        for l in m["layers"]:
            a |= np.asarray(Image.open(ROOT / "design/marks" / ("%s-%s.png" % (m["id"], l))).getchannel("A")) > 127
        im = Image.fromarray((a * 255).astype("uint8")); return im, np.asarray(im.resize((size, size), Image.LANCZOS)) > 127
    big, small = {}, {}
    for m in marks:
        im, s48 = mask(m, 48); small[m["id"]] = s48
        full = np.asarray(im.resize((192, 192), Image.LANCZOS)) > 127
        back = np.asarray(im.resize((20, 20), Image.LANCZOS).resize((192, 192), Image.NEAREST)) > 127
        big[m["id"]] = round(float((full & back).sum() / max((full | back).sum(), 1)), 2)
    iou = lambda a, b: float((a & b).sum() / max((a | b).sum(), 1))
    out = []
    for m in marks:
        c = code_of[m["id"]]
        near = max((x for x in marks if x["id"] != m["id"]), key=lambda x: iou(small[m["id"]], small[x["id"]]))
        rec = {"id": m["id"], "code": c, "survives_20px": big[m["id"]], "lookalike": near["id"], "lookalike_overlap": round(iou(small[m["id"]], small[near["id"]]), 2),
               "readers": [{"sees": r[0][c]["sees"], "does": r[0][c]["does"], "conf": r[0][c]["conf"]} for r in R]}
        if m["number"]:
            rec["gloss"] = gloss[m["number"]][1]; hits = []
            for r in R:
                f, s = key["gloss"].get(r[1][c]["first"]), key["gloss"].get(r[1][c]["second"])
                hits.append({"first": f, "second": s, "hit": 2 if f == m["number"] else 1 if s == m["number"] else 0})
            rec["match"] = hits
            best = max(h["hit"] for h in hits); both = min(h["hit"] for h in hits)
            rec["verdict"] = ("breaks small" if big[m["id"]] < .5 else "reads without its gloss" if both >= 1 else "reads for one reader" if best >= 1 else "needs its gloss")
        else:
            conf = sum(r[0][c]["conf"] for r in R) / 2
            rec["verdict"] = "breaks small" if big[m["id"]] < .5 else "readers were fairly sure" if conf >= 1.5 else "readers were guessing"
        out.append(rec)
    v2 = [r for r in out if "match" in r]
    summ = {"marks": len(out), "tested_against_glosses": len(v2), "chance_first_choice": round(1 / 48, 3),
            "reader_first_choice_hits": [sum(1 for r in v2 if r["match"][i]["hit"] == 2) for i in (0, 1)],
            "reader_first_or_second_hits": [sum(1 for r in v2 if r["match"][i]["hit"] >= 1) for i in (0, 1)],
            "both_readers_hit": sum(1 for r in v2 if min(h["hit"] for h in r["match"]) >= 1), "neither_hit": sum(1 for r in v2 if max(h["hit"] for h in r["match"]) == 0),
            "break_at_20px": sum(1 for r in out if r["survives_20px"] < .5)}
    fam = {}
    for m in marks:
        if m["number"]:
            r = next(x for x in v2 if x["id"] == m["id"]); fam.setdefault(m["family"], [0, 0]); fam[m["family"]][0] += sum(1 for h in r["match"] if h["hit"] >= 1); fam[m["family"]][1] += 2
    summ["hits_by_family_of_16"] = {str(k): v[0] for k, v in sorted(fam.items())}
    (ROOT / "research/visual/mark-bench.json").write_text(json.dumps({"note": "Run 1. Two model readers saw the marks shuffled, unnamed and in one neutral accent colour. Phase 1: free description. Phase 2: choose a first and second gloss out of 48 for each Volume 02 mark, repeats allowed. hit: 2 = first choice correct, 1 = second choice correct, 0 = neither. Two readers of the same kind are not a study of human readers.",
                                                                     "summary": summ, "marks": out}, indent=1, ensure_ascii=False) + "\n")
    return summ


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
