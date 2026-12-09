#!/usr/bin/env python3
"""A07 audit writer. Composes audit.md files from test_results.json, browser_check.json and g6_results.json. Run after build_records.py."""
import json, pathlib
LAB = pathlib.Path(__file__).resolve().parent.parent
man = json.loads((LAB / "manifest.json").read_text())
bc = json.loads((LAB / "browser_check.json").read_text()) if (LAB / "browser_check.json").exists() else None
g6 = json.loads((LAB / "g6_results.json").read_text()) if (LAB / "g6_results.json").exists() else {}
def short(x, n=150):
    s = json.dumps(x, ensure_ascii=False); return s if len(s) <= n else s[:n] + "…"
EXTRA = {
 "POEX-PERMUTA-1977": ["The historical listing was not inspected. Gates G1 and G2 are BLOCKED, not PASS.",
   "The page shows the candidate status above the instrument.",
   "Finding: the text filter accepts 4 rows for water | water | nothing (T-DUP-3). The filter cannot see positions.",
   "Finding: the 2014 web engine samples with replacement. It is a different mechanism from a permutation (T-SLOT-1, PX-05).",
   "Untested: browsers other than Chromium; real touch input; screen readers."],
 "POEX-TEXAL-1977": ["The lab read the listing from page images of a user-supplied scan (pp. 163–164). The evidence pointers were checked against the page images on 2026-12-09.",
   "ALETOR and NCHAVE are external to the listing. The random function in engine.js is a stand-in. No output of this build is a 1976 output.",
   "Finding: TEXAL chooses with replacement. This is the same family of rule as the 2014 Poemario engine (PX-05). Cycle 1 treated sampling as a possible change by the edition. That reading is revised.",
   "Finding: the factor .999999999 keeps the index in range when the random value is 1 (T-MUT-1).",
   "Gate G6 is NOT_TESTED. No independent reviewer worked with this build.",
   "Gate G1 is BLOCKED: no rights statement was read for the scan. The scan is not in the git tree.",
   "The same rule runs over film shots in cineosis/. That transfer is a contemporary experiment and has its own tests (cineosis/test_results.json).",
   "Untested: browsers other than Chromium; real touch input on the key-hold button; screen readers."],
 "NISV-1927-ONKANTELBARE-REDDINGSBOOT": ["A07 ran the test file again after the builder. Result: the same 6 of 6.",
   "T-MUT-1 is not a blind prediction. The builder chose cgHeight 0.62 after a scan of 0.3–0.7. At 0.40 the upright position stays stable and a rest angle near 154° appears.",
   "The builder raised the default damping from 0.012 to 0.03 after the first run. No expectation changed.",
   "Difference from the source: the model returns the way it went (peak 158.7°). The catalog says the boat turns on through. See zettel Z-NISV-27-01.",
   "Difference from the source: the film shows a dwell of about one minute far over. The default model has no rest angle there. See zettel Z-NISV-27-02.",
   "The hull shape, masses and time scale are synthetic. The page says so.",
   "Untested: real touch input; browsers other than Chromium; replay of an exported run."],
}
for r in man["records"]:
    if r["status"] != "built": continue
    d = LAB / r["archive_id"] / r["id"]
    tests = json.loads((d / "test_results.json").read_text())
    L = [f"# Audit — {r['id']}", "", "Auditor role: A07. Language: STE-style controlled English (not certified ASD-STE100).", "", "## Gates", "", "| Gate | Status | Note |", "|---|---|---|"]
    for g, v in sorted(r["gates"].items()): L.append(f"| {g} | {v} | {(r.get('gate_notes') or {}).get(g) or ''} |")
    L += ["", "## Tests (actual outputs)", "", "| Test | Engine | Status | Actual |", "|---|---|---|---|"]
    for t in tests: L.append(f"| {t['test_id']} | {t['engine']} | {t['status']} | `{short(t['actual']).replace('|', '¦')}` |")
    L += ["", "## Independent reviewer (gate G6)", ""]
    q = g6.get(r["id"])
    if q:
        L += [f"Status: {q['status']}. {q['note']}", ""]
        for p in q.get("predictions", []): L.append(f"- {p['id']}: {'correct' if p['correct'] else 'WRONG'}")
        if q.get("modification"): L.append(f"- Modification: {q['modification']}")
        if q.get("difficulties"): L += ["", f"Reviewer difficulties: {q['difficulties']}"]
    else: L.append("NOT_TESTED.")
    L += ["", "## Findings and untested conditions", ""] + [f"- {x}" for x in EXTRA[r["id"]]]
    (d / "audit.md").write_text("\n".join(L) + "\n", encoding="utf-8")
# top-level audit
L = ["# Audit — archive-lab, cycles 1 and 2", "", "Language: STE-style controlled English (not certified ASD-STE100).", "", "## QUICKCHECK", "",
     f"- Candidate records: {man['counts']['candidates']} (PO.EX {man['counts']['by_archive']['ARCHIVE-POEX']}, Sound & Vision {man['counts']['by_archive']['ARCHIVE-NISV']}).",
     f"- Files acquired: {man['counts']['files_acquired']}. Requests refused: {man['counts']['requests_failed']}. Downloaded: {man['limits']['downloaded_mb']} MB of 500 MB.",
     f"- Tested builds: {man['counts']['built']}.", "- Measured fact parity: NOT_MEASURED. No fact inventory was compared.", "", "## Gate status", "", "| Item | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |", "|---|---|---|---|---|---|---|---|---|"]
for r in man["records"]:
    if r.get("gates"): L.append(f"| {r['id']} | " + " | ".join(r["gates"][f"G{i}"] for i in range(1, 9)) + " |")
L += ["", "## Browser check (headless Chromium)", ""]
if bc:
    for vp, v in bc["viewports"].items():
        L.append(f"- {vp} px: PERMUTA page — 6 rows after run, {v['acceptedWithGroup1First']} accepted with the filter, ablation '{v['ablationUnique']}', mutation '{v['mutationUnique']}', horizontal overflow {v['overflowX']} px, export '{v['exportFile']}'. "
                 f"Lifeboat page — images loaded: {v.get('lifeboat', {}).get('archivalImageLoaded')}, overflow {v.get('lifeboat', {}).get('overflowX')} px. "
                 f"Index — {v['indexCards']} cards, broken images {len(v['brokenImages'])}, dead local links {len(v['deadLocalLinks'])} of {v['localLinksChecked']}, overflow {v['indexOverflowX']} px. Console errors: {len(v['consoleErrors'])}.")
else: L.append("NOT_TESTED.")
if bc:
    for vp, v in bc["viewports"].items():
        t, c = v.get("texal"), v.get("cineosis")
        if t: L.append(f"- {vp} px: TEXAL page — {t['rows']} texts, random value 1 with factor: '{t['edgeWithFactor']}', without factor: '{t['edgeWithoutFactor']}', NEXC 61: '{t['nexc61']}', overflow {t['overflowX']} px.")
        if c: L.append(f"- {vp} px: TEXAL-cuts-film page — wall {c['wall']} shots, {c['cuts']} cuts, {c['thumbsInCuts']} thumbnails, broken images {c['brokenImages']}, PERMUTA cuts {c['permutaCuts']}, class with one shot: '{c['oneShotClass']}', EDL {c['edl']}, overflow {c['overflowX']} px.")
ct = json.loads((LAB / "cineosis" / "test_results.json").read_text())
L += ["", "## Cycle 2: Cineosis method and shot operator", "",
      "- Ten Sound & Vision films are local (originals/, not in git). ffmpeg scene detection gave 101 shots. No person checked the cuts.",
      "- CLIP ViT-B/16 ran inside this container (ONNX). No frame went to an external service. The model files came from the Hugging Face CDN.",
      "- Sign affinity uses text prototypes from the Cineosis grounding files only. It has no read exemplars. It is a pointer, not a reading.",
      "- CLIP scale labels are skewed (63 of 101 'close-up'). Do not use them as findings.",
      "- Playback from the Sound & Vision server inside the page was NOT_TESTED in the headless browser.",
      "- The Cineosis Lab repository was read only. Its lab-data.json was not changed.",
      f"- Shot operator tests: {sum(t['status'] == 'PASS' for t in ct)} PASS, {sum(t['status'] == 'FAIL' for t in ct)} FAIL, {sum(t['status'] == 'MEASURED' for t in ct)} measured.", "",
      "| Test | Status | Actual |", "|---|---|---|"] + [f"| {t['test_id']} | {t['status']} | `{short(t['actual'])}` |" for t in ct]
if bc:
    L += ["", "## Cycle 3: films page and SCION board", ""]
    for vp, v in bc["viewports"].items():
        if v.get("films"): L.append(f"- {vp} px: films page {v['films']}; SCION board {v['scion']}; SCION operators {v['scionOps']}.")
    L += ["- The SCION board assigns 443 instructions by family and keyword. The assignment is INFERRED. No person checked it.",
          "- Three SCION clauses run as shot operators with tests. Each is one clause of an instruction, not the instruction. 440 SCIONs did not run.",
          "- Similarity in the pairing operator is CLIP similarity. That is this lab's reduction of 'correspondence'. A person did not judge the pairs."]
L += ["", "## Failures and refusals in this run", "",
      "- po-ex.net refused 4 of 4 requests (HTTP 403). The PERMUTA listing, the cover scan and the TEXAL page were not acquired.",
      "- The run made one request with a browser-style client name and one lookup for an archived copy of the PO.EX files. The session's permission system denied both. Neither produced data.",
      "- Open Images search pages answered 'Cookies required'. The run used the PeerTube API instead.",
      "- The first browser check failed: a second local server held the port. The check now starts its own server.",
      "- Mission M03 has an artifact since cycle 2 (TEXAL). Mission M04 has no artifact. Secondary archives: not attempted.",
      "- The PERMUTA listing is still not inspected. The file that the user supplied is the TEXAL listing.",
      "", "## Rights decisions", "",
      "- originals/ directories are outside the git tree. The ELC3 text matrices are CC BY-NC-ND 4.0.",
      "- cineosis/thumbs and cineosis/strips hold frames from ten films: 63 shots free of known copyright restrictions, 38 shots CC BY-SA. Each shot record keeps licence and attribution.",
      "- The two user-supplied scans are in originals/ (not in git). No rights statement was read for them.",
      "- The git tree holds frames and contact sheets from two films free of known copyright restrictions (1927, 1942) and one CC BY-SA film (1954). Those derived images keep attribution; the 1954 sheet stays CC BY-SA.",
      "- The git tree holds the archive's own preview images for ten records, with attribution in the index.",
      "- No archive file went to an external AI service. Frame reading happened inside this session."]
(LAB / "audit.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("audits written")
