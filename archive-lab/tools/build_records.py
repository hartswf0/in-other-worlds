#!/usr/bin/env python3
"""A00 record builder. Writes the per-item records, manifest.json, task_graph.json, blocked.json and index.html.
The data below records what this run inspected. Values that the run did not establish are null or UNKNOWN.
Run from anywhere: python3 tools/build_records.py"""
import json, pathlib, hashlib, datetime, html

LAB = pathlib.Path(__file__).resolve().parent.parent
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
RUN_DATE = "2026-12-09"

def jdump(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
def jl(p, rows):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
def text(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s.strip() + "\n", encoding="utf-8")

acq = [json.loads(l) for l in (LAB / "acquisition_log.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
def files_under(prefix):
    out = []
    for a in acq:
        if a.get("local_path") and a["local_path"].startswith(prefix):
            out.append({"local_path": a["local_path"], "source_url": a["source_url"], "MIME_type": a["signature_mime"] or a["server_content_type"],
                        "bytes": a["bytes"], "sha256": a["sha256"], "acquisition_status": a["acquisition_status"], "retrieved_at": a["retrieved_at"]})
    return out
def failed(url_part):
    return [{"local_path": None, "source_url": a["source_url"], "MIME_type": None, "bytes": None, "sha256": None,
             "acquisition_status": f"failed: HTTP {a['http_status']}", "retrieved_at": a["retrieved_at"]}
            for a in acq if a["acquisition_status"] == "failed" and url_part in a["source_url"]]
def ev(cid, typ, claim, src, loc, unc):
    return {"claim_id": cid, "epistemic_type": typ, "claim": claim, "source_or_test_id": src, "locator": loc, "uncertainty": unc}
def load_tests(item_dir):
    p = item_dir / "test_results.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
def gate_g5(tests):
    if not tests: return "NOT_TESTED"
    preds = [t for t in tests if t["status"] in ("PASS", "FAIL")]
    return "PASS" if preds and all(t["status"] == "PASS" for t in preds) else "FAIL"

RIGHTS = {
 "PD": {"license": "Free of known copyright restrictions", "local_use": "permitted", "adaptation": "permitted (no known copyright restriction)",
        "redistribution": "permitted (no known copyright restriction)", "model_training": "unknown"},
 "BYSA": {"license": "Creative Commons Attribution-ShareAlike (PeerTube label gives no version; the Open Images page for item 54180 states 3.0)",
          "local_use": "permitted", "adaptation": "permitted with attribution and the same licence", "redistribution": "permitted with attribution and the same licence",
          "model_training": "unknown"},
 "ELC3": {"license": "CC BY-NC-ND 4.0", "local_use": "permitted", "adaptation": "not permitted for sharing (NoDerivatives)",
          "redistribution": "verbatim copies only, non-commercial, with attribution", "model_training": "unknown"},
 "GPL": {"license": "GNU GPL v3 or later", "local_use": "permitted", "adaptation": "permitted under GPL v3 or later",
         "redistribution": "permitted under GPL v3 or later", "model_training": "unknown"},
 "UNK": {"license": None, "local_use": "unknown", "adaptation": "unknown", "redistribution": "unknown", "model_training": "unknown"},
}
NISV_ATTR = "Polygoon-Profilti (producent) / Nederlands Instituut voor Beeld en Geluid (beheerder)"

records, blocked = [], []

# ============================================================ ARCHIVE-NISV
cands = [json.loads(l) for l in (LAB / "ARCHIVE-NISV/candidates.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
MECH = {"1970": "none (storage and scrapping of vehicles)", "1927": "buoyancy and self-righting", "1932": "pneumatic tyres on rails", "1934": "aerodynamic fairing",
        "1935": "sail propeller drive", "1939": "weather modification attempt (fire)", "1942": "two chain drives, hand and foot", "1951": "training apparatus",
        "1954": "wind-up spring on the rear axle", "1940": "eccentric rear wheel"}
BUILT_NISV = "NISV-1927-ONKANTELBARE-REDDINGSBOOT"
NISV_EVID = {
 "NISV-1927-ONKANTELBARE-REDDINGSBOOT": [
  ev("N27-01", "OBSERVED", "A man climbs through a deck hatch into the boat. Other men then close the hatch from outside.", "contact_sheet", "00:00–00:10; catalog text, shot 1", "Low resolution (352×288)."),
  ev("N27-02", "OBSERVED", "A crowd stands on the quay.", "contact_sheet", "00:15", "None."),
  ev("N27-03", "OBSERVED", "The boat heels over in stages between about 00:50 and 01:55. The catalog says winches pull it over.", "contact_sheet; catalog description", "00:52–01:55; 'mbv lieren wordt de boot omgetrokken'", "The winches are not visible in the sampled frames. The catalog text is the source for the winch."),
  ev("N27-04", "OBSERVED", "Two propellers and the keel are above the water for about one minute.", "contact_sheet", "01:02–01:50", "None."),
  ev("N27-05", "OBSERVED", "The fast recovery takes about 3 seconds. The boat is upright at about 02:03.5.", "sheet_righting_112s-127s", "120.5 s–123.5 s", "Frame sampling is 2 per second. The time error is about ±0.5 s."),
  ev("N27-06", "OBSERVED", "After the recovery the boat rocks and then settles.", "sheet_righting_112s-127s", "124.0 s–126.5 s", "The number of oscillations was not counted."),
  ev("N27-07", "OBSERVED", "The catalog says the boat turns on through by itself and comes upright.", "catalog description (PeerTube API record)", "'waarna hij uit zichzelf doordraaid en weer recht komt'", "The sampled frames do not let this run decide the roll direction."),
  ev("N27-08", "OBSERVED", "The catalog names Niestern as designer, Delfzijl as place, and H. de Booy of the NZHRM as present.", "catalog description", "PeerTube API field 'description'", "Catalog claim. This run did not check other sources."),
  ev("N27-09", "INFERRED", "A low centre of gravity and a buoyant watertight superstructure cause the recovery.", "naval architecture; no document from this source", "theory.md", "The film gives no dimensions, masses or drawings. Alternatives: shifting water ballast, residual winch pull."),
  ev("N27-10", "UNKNOWN", "Hull lines, displacement, centre of gravity, and the designer's own account of the mechanism.", "none", "none", "No source in this run."),
 ],
 "NISV-1942-FIETSEN-BENEN-ARMEN": [
  ev("N42-01", "OBSERVED", "The bicycle has a second crank set at the handlebar. The rider turns it with both hands.", "contact_sheet", "00:19–00:21", "Close-up; low resolution."),
  ev("N42-02", "OBSERVED", "A chain runs from the handlebar unit down the fork to a sprocket at the front hub.", "contact_sheet", "00:13–00:17", "The exact gear ratio is not readable."),
  ev("N42-03", "OBSERVED", "The rider pedals and hand-cranks at the same time while he rides.", "contact_sheet", "00:02–00:08; 00:38–00:44", "None."),
  ev("N42-04", "OBSERVED", "The catalog says the feet drive the rear wheel and the hands steer and drive the front wheel. Place: Groningen.", "catalog description", "PeerTube API field 'description'", "The inventor is not named."),
  ev("N42-05", "UNKNOWN", "Whether the front drive has a freewheel, and how steering torque interacts with cranking.", "none", "none", "Not visible in the sampled frames."),
 ],
 "NISV-1954-TRAPPEN-VRIJWIELEN": [
  ev("N54-01", "OBSERVED", "A drum unit sits at the rear wheel of the bicycle.", "contact_sheet", "00:14–00:20; 00:25–00:31", "None."),
  ev("N54-02", "OBSERVED", "Close-ups show a drum, a toothed ring, a small sprocket with chain, and a lever at the unit.", "contact_sheet", "00:33–00:39", "The function of each part is not established by the frames."),
  ev("N54-03", "OBSERVED", "The catalog says Mr Hazenberg of Amsterdam mounted a wind-up spring on the rear axle. It says 1 km of pedalling winds the spring for 4 km of travel.", "catalog description", "PeerTube API field 'description'", "The 1 km : 4 km figure is a claim in the catalog text. The film does not measure it."),
  ev("N54-04", "INFERRED", "A spring cannot return more work than the rider stores in it. A 1:4 distance ratio therefore needs a qualification, such as lower speed or extra pedalling effort during winding.", "energy conservation", "none", "This run built no model for this item."),
 ],
}
for c in cands:
    year = c["date"][:4]
    lic = "PD" if c["licence"].startswith("Free") else "BYSA"
    idir = LAB / "ARCHIVE-NISV" / c["id"]
    files = files_under(f"ARCHIVE-NISV/{c['id']}/") + files_under(f"ARCHIVE-NISV/_catalog/thumbs/{c['id']}") + \
            [{"local_path": f"ARCHIVE-NISV/_catalog/{c['id']}.peertube.json", "source_url": c["api_url"], "MIME_type": "application/json",
              "bytes": (LAB / f"ARCHIVE-NISV/_catalog/{c['id']}.peertube.json").stat().st_size,
              "sha256": hashlib.sha256((LAB / f"ARCHIVE-NISV/_catalog/{c['id']}.peertube.json").read_bytes()).hexdigest(), "acquisition_status": "acquired", "retrieved_at": None}]
    has_video = any(f["local_path"].endswith(".mp4") for f in files)
    rights = dict(RIGHTS[lic]); rights.update({"rights_source": c["api_url"] + " (field 'licence')", "attribution": NISV_ATTR})
    if c["id"] == "NISV-1970-ACHTERGELATEN-FIETSEN":
        rights["license"] = "CC BY-SA 3.0"
        rights["rights_source"] = "https://www.openbeelden.nl/media/54180/Achtergelaten_fietsen_en_brommers.en (licence link) and " + c["api_url"]
    evidence = NISV_EVID.get(c["id"], [])
    tests = load_tests(idir)
    built = c["id"] == BUILT_NISV and (idir / "reconstruction/index.html").exists()
    status = "built" if built else ("evidence" if evidence else "candidate")
    rec = {"id": c["id"], "archive_id": "ARCHIVE-NISV", "title": c["title"], "creator": "Polygoon-Profilti (producer)" if year not in ("1932", "1934", "1935") else "Polygoon Hollands Nieuws (producer)",
           "date": c["date"], "record_url": c["record_url"], "asset_urls": [f["url"] for f in c["files"]], "retrieved_at": RUN_DATE,
           "media_type": "video", "mechanism": MECH[year], "duration_s": c["duration_s"], "seed": c["seed"],
           "seed_resolution": None if not c["seed"] else f"PeerTube API search term '{c['search_term']}'; title, year and duration match the seed",
           "rights": rights, "files": files, "evidence": [e["claim_id"] for e in evidence],
           "theory": {"purpose": None, "mechanism": None, "invariants": [], "unknowns": []}, "translations": [], "tests": [t["test_id"] for t in tests],
           "new_capacities": [], "lost_capacities": [], "status": status, "blockers": [], "next_questions": [],
           "thumbnail": f"ARCHIVE-NISV/_catalog/thumbs/{c['id']}.jpg",
           "links": {"catalog_json": f"ARCHIVE-NISV/_catalog/{c['id']}.peertube.json"}}
    if evidence:
        jl(idir / "evidence.jsonl", evidence)
        jdump(idir / "rights.json", {"item": c["id"], **rights, "checked_at": RUN_DATE,
              "note": "Licence label read from the PeerTube API record. Model training permission is not stated by the source."})
        rec["links"].update({"evidence": f"ARCHIVE-NISV/{c['id']}/evidence.jsonl", "rights": f"ARCHIVE-NISV/{c['id']}/rights.json"})
        if (idir / "extracted/contact_sheet.jpg").exists(): rec["links"]["contact_sheet"] = f"ARCHIVE-NISV/{c['id']}/extracted/contact_sheet.jpg"
    if c["id"] == "NISV-1970-ACHTERGELATEN-FIETSEN":
        rec["seed_check"] = {"title": "match ('Left behind bicycles and mopeds' on Open Images; 'Achtergelaten fietsen en brommers' on PeerTube)", "date": "1970-03-01 (PeerTube field originallyPublishedAt)",
                             "duration": "121 s (PeerTube) — matches the seed", "licence": "CC BY-SA 3.0 (Open Images licence link) — matches the seed",
                             "mp4_url_in_brief": "present on the Open Images page; this run did not download it", "frame_png_in_brief": "referenced as poster on the Open Images page; this run did not download it"}
    records.append(rec)

# ---- built NISV item
L = LAB / "ARCHIVE-NISV" / BUILT_NISV
lt = load_tests(L)
lrec = next(r for r in records if r["id"] == BUILT_NISV)
lrec["theory"] = {"purpose": "Show a crowd that the boat returns upright from a capsize with a man inside.",
                  "mechanism": "INFERRED: gravity acts at a low centre of gravity; buoyancy of the hull and a watertight superstructure leaves no stable inverted position.",
                  "invariants": ["Upright is the only stable floating position.", "Released from any heel angle, the boat returns upright."],
                  "unknowns": ["Hull dimensions and mass distribution", "The designer's stated mechanism", "Roll direction during recovery"]}
lrec["translations"] = [{"from": "35 mm newsreel record of a physical test", "to": "2D hydrostatic section model in JavaScript", "kind": "functional reconstruction", "engine": "reconstruction/engine.js"}]
lrec["new_capacities"] = ["A reader can move the centre of gravity and remove the superstructure buoyancy.", "A reader can read the righting-arm curve for every angle.", "A run exports as JSON."]
lrec["lost_capacities"] = ["Three-dimensional hull form, waves, water on deck, the crew member, the crowd.", "Real time: model time is not film time.", "The sound track was not analysed."]
lrec["next_questions"] = ["Z-NISV-27-01", "Z-NISV-27-02"]
if lrec["status"] == "built":
    lrec["links"].update({"artifact": f"ARCHIVE-NISV/{BUILT_NISV}/reconstruction/index.html", "tests": f"ARCHIVE-NISV/{BUILT_NISV}/test_results.json",
                          "theory": f"ARCHIVE-NISV/{BUILT_NISV}/theory.md", "audit": f"ARCHIVE-NISV/{BUILT_NISV}/audit.md", "zettel": f"ARCHIVE-NISV/{BUILT_NISV}/zettel.json"})
text(L / "theory.md", """
# Theory — the lifeboat that does not stay capsized (1927)

Language: STE-style controlled English. This text is not certified ASD-STE100.

## The artifact and its world
The source is a Polygoon newsreel item of 1927. It shows a public test in the harbour of Delfzijl. The catalog names Niestern as the designer.
A lifeboat crew works in breaking seas. A capsized boat that stays inverted kills its crew. The test shows a boat that does not stay inverted.

## Documented behaviour (OBSERVED)
1. A man goes into the hull. Other men lock the hatch from outside (00:00–00:10).
2. The boat heels over in stages for about one minute (00:50–01:55). The catalog says winches pull it.
3. The boat recovers in about 3 seconds (120.5 s–123.5 s). It rocks and settles (124 s–127 s).

## Proposed mechanism (INFERRED)
Weight acts down at the centre of gravity G. Buoyancy acts up at the centre B of the submerged section.
The horizontal distance between B and G is the righting arm GZ. A positive GZ turns the boat toward upright.
If G is low and a watertight superstructure adds buoyancy when the boat is inverted, GZ stays positive from 0° to 180°.
Then the inverted position is not stable. A small disturbance starts the recovery.

## Alternatives that the film does not exclude
- Water ballast that moves during the capsize.
- A pull from a line that is still attached.
- A hull form effect that a 2D section cannot show.

## What a practitioner must know to modify the model
- Inputs: section polygons, displacement, height of G, winch torque, damping.
- State: roll angle, roll rate, heave (solved from displacement).
- Transition: torque = −displacement × GZ(θ) + winch − damping × rate.
- Invariant: submerged area equals displacement at every angle.
- To change the behaviour, move G or remove the superstructure. Predict the GZ sign near 180° first.

## Testable statements (written before the build)
- P1: The default boat has one stable position, upright.
- P2: With a higher G, a stable inverted position appears or upright becomes unstable.
- P3: Without superstructure buoyancy, the boat stays capsized.

## Limits
The hull shape, the masses and the time scale are SYNTHESIZED. A passing test shows the behaviour of the model. It does not show how the 1927 boat worked.
""")
jdump(L / "theory.json", {"item": BUILT_NISV, "inputs": ["hull polygon", "superstructure polygon", "displacement", "cgHeight", "winchTorque", "damping"],
      "outputs": ["roll angle over time", "righting arm GZ(θ)", "equilibria"], "states": ["theta", "omega", "heave"],
      "transitions": ["torque = −displacement·GZ(θ) + winch − damping·ω"], "invariants": ["submerged area = displacement", "GZ(0) = 0 by symmetry"],
      "dependencies": ["2D section assumption", "quasi-static heave"], "purposes": lrec["theory"]["purpose"],
      "documented_mechanisms": [], "plausible_alternatives": ["moving water ballast", "residual line pull", "3D hull form effect"], "unknowns": lrec["theory"]["unknowns"]})
jdump(L / "behavior_spec.json", {"item": BUILT_NISV, "behavior": "Return to upright after a forced capsize", "observable_invariant": "No stable equilibrium at 180° in the default configuration",
      "baseline": "T-BASE-1, T-BASE-2", "mutation": "T-MUT-1 (raise cgHeight)", "ablation": "T-ABL-1 (superstructure off)", "observer_change": "T-OBS-1", "units": "dimensionless; hull beam = 1"})
jdump(L / "rules.json", {"item": BUILT_NISV, "models_used": [{"id": "HYDROSTATIC-2D", "kind": "functional reconstruction", "note": "Continuous mechanics. None of the five discrete models (CA, TM, SK, REG, GRAPH) was forced onto this object."}],
      "rule": "GZ = horizontal offset between centre of buoyancy and centre of gravity; torque = −displacement·GZ + winch − damping·ω"})
jdump(L / "translation_matrix.json", {"item": BUILT_NISV, "rows": [
      {"from": "physical harbour test (1927)", "to": "newsreel film", "preserved": ["sequence of events", "approximate timing"], "lost": ["forces", "dimensions", "interior view"], "type": "archival record"},
      {"from": "newsreel film", "to": "2D hydrostatic model", "preserved": ["capsize then recovery", "settling oscillation (qualitative)"], "lost": ["3D form", "water motion", "real time"], "type": "functional reconstruction", "claim_of_equivalence": False}],
      "operative_distance": {"RULIAL": "not applicable (no cross-model emulation)", "NAURIAN": "see audit.md, gate G6", "MEDIAL": "film image → line drawing and curve; passive viewing → hold-to-pull control",
                             "MATERIAL": "static page, one JS module, no network", "OPERATIVE": "before: watch. after: pull, release, move G, remove superstructure, export", "INSTITUTIONAL": "source free of known copyright restrictions; attribution kept"}})
jdump(L / "zettel.json", [
  {"ID": "Z-NISV-27-01", "SOURCE": lrec["record_url"], "OBSERVATION": "The catalog says the boat turns on through. The sampled frames do not show the roll direction clearly.",
   "QUESTION": "Does the boat complete a full 360° turn, or does it return the way it came?", "DEEPER_QUESTION": "Does a held, winched capsize test the same property as a wave capsize?",
   "TENSION": "The model returns by the shorter path from 175°. 'Doordraaien' suggests the longer path.", "MISSING": "Frame-by-frame deck orientation between 118 s and 123 s at full frame rate.",
   "BOUNDARY": "352×288 video; one camera position.", "CITATION_TRAIL": ["evidence.jsonl N27-05", "evidence.jsonl N27-07"], "TEST": "Extract all 25 fps frames 118–124 s. Track the wheelhouse position. Compare with both model paths.", "NEXT_ACTION": "Run the frame tracking in the next cycle."},
  {"ID": "Z-NISV-27-02", "SOURCE": lrec["record_url"], "OBSERVATION": "The boat stays far over for about one minute before it recovers.",
   "QUESTION": "Do the lines hold the boat during that minute, or is there a second, shallow equilibrium?", "DEEPER_QUESTION": "Which archive holds the Niestern drawings or the NZHRM test report?",
   "TENSION": "The model has no stable position between 0° and 180°. The film shows a long dwell.", "MISSING": "A written account of the test procedure.", "BOUNDARY": "No document beyond the catalog text.",
   "CITATION_TRAIL": ["evidence.jsonl N27-03", "evidence.jsonl N27-04"], "TEST": "Search the NZHRM/KNRM records for the 1927 Delfzijl test.", "NEXT_ACTION": "Forage for a written test report."}])

# ============================================================ ARCHIVE-POEX
P = LAB / "ARCHIVE-POEX"
POEX_HOST_NOTE = "po-ex.net answered HTTP 403 ('Access to this page is forbidden') to 4 of 4 requests from this container. The run did not retry with other headers or other routes."
blocked.append({"id": "B-POEX-01", "archive_id": "ARCHIVE-POEX", "what": "All files on po-ex.net and www.po-ex.net, including the 1977 PERMUTA listing (pages 157–159 and 162)",
                "cause": POEX_HOST_NOTE, "attempts": [a["source_url"] for a in acq if a["acquisition_status"] == "failed"], "consequence": "The P3 swap order and the acceptance function identifier remain unverified. In cycle 2 the user supplied two other scans by upload: the TEXAL listing and part 1 of the book. The PERMUTA listing is still missing.",
                "next_action": "A person downloads pb_lc1_programapermuta_1977.pdf in a browser and puts it in ARCHIVE-POEX/POEX-PERMUTA-1977/originals/."})
blocked.append({"id": "B-POEX-02", "archive_id": "ARCHIVE-POEX", "what": "Sharing an adapted version of Barbosa's text matrices", "cause": "The ELC3 edition is CC BY-NC-ND 4.0.",
                "attempts": [], "consequence": "The reconstruction page uses new sample text only. The matrices stay in originals/ and are not in the git tree.", "next_action": "Ask the rights holders before any adapted publication."})
blocked.append({"id": "B-NISV-01", "archive_id": "ARCHIVE-NISV", "what": "Search and browse pages on www.openbeelden.nl", "cause": "The site answers 'Cookies required' to a client without cookies.",
                "attempts": ["https://www.openbeelden.nl/media.en?q=…"], "consequence": "The run resolved the seeds through the PeerTube API instead. The Open Images record of item 54180 loaded without cookies.", "next_action": "None needed."})
blocked.append({"id": "B-SEC-01", "archive_id": "ARCHIVE-SECONDARY", "what": "Connecting Cities, MEET, NEWART, Ob.EMMA, ARCHAIVE", "cause": "Not attempted in this run. Priority 2; the hosts are not on the environment allowlist.",
                "attempts": [], "consequence": "No record, no rights check, no claim about holdings.", "next_action": "Start a reference-only forage in a later cycle."})
blocked.append({"id": "B-M04-01", "archive_id": None, "what": "Mission M04 (The Memory of Water)", "cause": "Not started. Resources went to M01 and M02.", "attempts": [], "consequence": "No attention instrument exists.",
                "next_action": "The 1927 lifeboat film and the 1939 Veraart film are acquired or resolved candidates for water and weather."})

def poex(id_, title, url, status, mech, files=None, rights="UNK", creator=None, date=None, media="document", note=None, attempted=True):
    r = dict(RIGHTS[rights]); r.update({"rights_source": None, "attribution": None})
    rec = {"id": id_, "archive_id": "ARCHIVE-POEX", "title": title, "creator": creator, "date": date, "record_url": url, "asset_urls": [url], "retrieved_at": RUN_DATE if attempted else None,
           "media_type": media, "mechanism": mech, "rights": r, "files": files or [], "evidence": [], "theory": {"purpose": None, "mechanism": None, "invariants": [], "unknowns": []},
           "translations": [], "tests": [], "new_capacities": [], "lost_capacities": [], "status": status, "blockers": ["B-POEX-01"] if status == "blocked" else [], "next_questions": [],
           "thumbnail": None, "links": {}, "note": note}
    records.append(rec); return rec
U = "https://po-ex.net/"
perm = poex("POEX-PERMUTA-1977", "PERMUTA program listing (in Literatura Cibernética 1, 1977)", U + "images/stories/pedrobarbosa/lc1/pb_lc1_programapermuta_1977.pdf", "built",
            "permutation of three text groups", failed("programapermuta"), creator="Azevedo Machado (program, per the brief); Pedro Barbosa (book)", date="1977", media="program listing (scan)",
            note="Source file blocked. The build is a candidate study with new text. See blocked.json B-POEX-01.")
perm["blockers"] = ["B-POEX-01"]
poex("POEX-LC1-COVER-1977", "Cover scan, Literatura Cibernética 1 (1977)", U + "images/stories/capas/pb_lc1_1977_capa.jpg", "blocked", "none", failed("pb_lc1_1977_capa"), date="1977", media="image")
poex("POEX-PUNCHED-TAPE", "Punched tape image ('dadosporto2')", U + "images/stories/capas/thumbs/pb_01_dadosporto2.jpg", "blocked", "data carrier", media="image", attempted=False, note="Not attempted. Same host as B-POEX-01.")
poex("POEX-TEXAL", "Azevedo Machado — TEXAL", U + "taxonomia/materialidades/digitais/azevedo-machado-texal/", "blocked", "text generation program", failed("azevedo-machado-texal"), media="web page")
poex("POEX-LACA", "Azevedo Machado — LACA", U + "taxonomia/materialidades/digitais/azevedo-machado-laca/", "blocked", "computing hardware documentation", media="web page", attempted=False, note="Not attempted. Same host as B-POEX-01.")
poex("POEX-LC1-TEXTOS", "Pedro Barbosa — Literatura Cibernética 1, textos", U + "taxonomia/materialidades/digitais/pedro-barbosa-literatura-cibernetica-1-textos/", "blocked", "generated texts (scans)", media="web page", attempted=False, note="Not attempted. Same host as B-POEX-01.")
poex("POEX-DIGITAL-INDEX", "PO.EX taxonomy: digital materialities", U + "category/taxonomy/materialities/digital/", "blocked", "catalog index", media="web page", attempted=False, note="Not attempted. Same host as B-POEX-01.")
poex("POEX-PB-ELC3-MIRROR", "Cyberliterature, PO.EX-hosted copy", "https://www.po-ex.net/pedrobarbosa/PB_ELC3.html", "blocked", "slot substitution text generator", failed("www.po-ex.net"), media="executable web work")
cyb = poex("POEX-BARBOSA-CYBERLIT", "Pedro Barbosa — Cyberliterature (1977–1993), ELC3 edition", "https://collection.eliterature.org/3/works/cyberliterature/PB_ELC3.html", "evidence",
           "slot substitution text generator", [f for f in files_under("ARCHIVE-POEX/POEX-BARBOSA-CYBERLIT/") if "Poemario.js" not in f["local_path"]], rights="ELC3",
           creator="Pedro Barbosa; edition by Rui Torres; translations and design by Carlos Amaral", date="1977-1993 (edition 2014–2016)", media="executable web work with XML text matrices")
cyb["rights"].update({"rights_source": "ARCHIVE-POEX/POEX-BARBOSA-CYBERLIT/originals/elc3_works_updated.js, line 1363 (field 'copyright' of work 'cyberliterature')", "attribution": "Pedro Barbosa, Cyberliterature (1977–1993), Electronic Literature Collection Volume 3"})
pj = poex("POEX-POEMARIO-JS", "Poemario.js (text engine of the ELC3 edition)", "https://collection.eliterature.org/3/works/cyberliterature/js/Poemario.js", "evidence", "slot substitution text generator",
          [f for f in files_under("ARCHIVE-POEX/POEX-BARBOSA-CYBERLIT/") if "Poemario.js" in f["local_path"]], rights="GPL", creator="Nuno Ferreira", date="2014", media="source code")
pj["rights"].update({"rights_source": "licence notice in the file header, lines 1–24", "attribution": "Poemario.js, Copyright (C) 2014 Nuno Ferreira"})

C = P / "POEX-BARBOSA-CYBERLIT"
cy_ev = [
  ev("PX-01", "OBSERVED", "The edition says Barbosa programmed the six poems in 1976 with the text-generation programs «Permuta» and «Texal».", "originals/intro_en.xml", "line 2", "A statement by the 2014 editors, not a 1976 document."),
  ev("PX-02", "OBSERVED", "The edition names Fortran, Algol, Neat, Basic and BCPL as original languages.", "originals/intro_en.xml", "line 4", "The ELC3 artist statement names only Fortran and Basic. The two lists differ."),
  ev("PX-03", "OBSERVED", "The edition's licence is CC BY-NC-ND 4.0.", "originals/elc3_works_updated.js", "line 1363", "None."),
  ev("PX-04", "OBSERVED", "Each matrix file holds verse templates with attributes 'verso', 'ordem' and 'taxon', and category lists of phrases.", "originals/porto_en.xml", "lines 2–29", "None."),
  ev("PX-05", "OBSERVED", "The engine replaces each listed word slot with a random phrase from its category list. It samples with replacement by Math.random.", "originals/js/Poemario.js", "lines 384–391 (growing mode); lines 362–374 (static mode)", "None."),
  ev("PX-06", "OBSERVED", "The engine contains no permutation routine and no acceptance function.", "originals/js/Poemario.js", "whole file; search for 'swap', 'permut', 'serve' gives no match", "Absence in the 2014 engine says nothing about the 1977 program."),
  ev("PX-07", "OBSERVED", "The poems passed through Syntext (C++, 1996) before the XML adaptation (2014).", "originals/aveiro-en.xml", "line 50 (element 'explicacao')", "An editorial statement."),
  ev("PX-08", "ENACTED", "The English Porto matrix has 4 slots and one category of 24 phrases. Slot substitution allows 331,776 lines.", "M-ELC3-1", "POEX-PERMUTA-1977/test_results.json", "A count from the file. Not a count of lines in the 1977 book."),
  ev("PX-09", "UNKNOWN", "Whether the 1976 Porto poem came from PERMUTA or from TEXAL.", "none", "none", "Revised in cycle 2: the TEXAL listing (POEX-TEXAL-1977, TX-03) chooses with replacement, so sampling is a 1976 rule and not a 2014 invention. Which program made which poem stays open."),
]
jl(C / "evidence.jsonl", cy_ev); cyb["evidence"] = [e["claim_id"] for e in cy_ev]
jdump(C / "rights.json", {"item": "POEX-BARBOSA-CYBERLIT", **cyb["rights"], "checked_at": RUN_DATE,
      "components": [{"what": "HTML page and XML text matrices", "license": "CC BY-NC-ND 4.0"}, {"what": "js/Poemario.js", "license": "GNU GPL v3 or later", "source": "file header"}],
      "decision": "Keep unchanged local copies for research. Do not put them in the git tree. Do not publish adapted text."})
cyb["links"] = {"evidence": "ARCHIVE-POEX/POEX-BARBOSA-CYBERLIT/evidence.jsonl", "rights": "ARCHIVE-POEX/POEX-BARBOSA-CYBERLIT/rights.json"}
cyb["new_capacities"], cyb["lost_capacities"] = [], []
cyb["theory"]["mechanism"] = "OBSERVED in the 2014 engine: slot substitution by random sampling with replacement."

M = P / "POEX-PERMUTA-1977"
mt = load_tests(M)
pm_ev = [
  ev("PM-01", "UNKNOWN", "The printed P3 swap order on pages 157–159 and 162.", "none", "blocked.json B-POEX-01", "The scan was not inspected."),
  ev("PM-02", "UNKNOWN", "The identifier and the body of the acceptance function.", "none", "blocked.json B-POEX-01", "The brief reports the name 'I SERVE' and an accept-all body. This run did not see them."),
  ev("PM-03", "INFERRED", "P3 exchanges position 1 with positions 2, 0, 2, 0, 2.", "ARCHIVE-SWARM.poml, mission M01, test_fixture", "CDATA block", "Assumption: the brief's author read the scan correctly. Alternative: any other order that visits six arrangements."),
  ev("PM-04", "ENACTED", "The candidate order gives six unique lines from three distinct groups.", "T-BASE-1", "test_results.json", "Behaviour of this reconstruction only."),
  ev("PM-05", "ENACTED", "A register machine gives the same sequence as the direct engine for all 243 swap orders of length 5.", "T-XENG-2", "test_results.json", "Agreement over a finite test set under one encoding. Not a proof of equivalence."),
  ev("PM-06", "ENACTED", "The filter 'group 1 first' accepts exactly two lines.", "T-FILTER-1", "test_results.json", "The filter is a contemporary experiment (2026)."),
  ev("PM-07", "ENACTED", "With groups water | water | nothing the engine gives 6 rows and 3 unique lines. The text filter then accepts 4 rows.", "T-DUP-1; T-DUP-3", "test_results.json", "None."),
  ev("PM-08", "ENACTED", "One repeated exchange gives 2 unique lines. A disabled exchange gives 1.", "T-MUT-1; T-ABL-1; T-ABL-2", "test_results.json", "None."),
  ev("PM-09", "SYNTHESIZED", "The sample text 'water | remembers | nothing'.", "project brief, 2026", "ARCHIVE-SWARM.poml, mission M01", "New text. Not by Barbosa."),
]
jl(M / "evidence.jsonl", pm_ev); perm["evidence"] = [e["claim_id"] for e in pm_ev]
jdump(M / "rights.json", {"item": "POEX-PERMUTA-1977", **RIGHTS["UNK"], "rights_source": None, "attribution": None, "checked_at": RUN_DATE,
      "note": "The source file was not reachable, so its rights statement was not read. The reconstruction holds no text from the source. Its code and sample text are new."})
text(M / "theory.md", """
# Theory — PERMUTA, three groups

Language: STE-style controlled English. This text is not certified ASD-STE100.

## Status
The run did not inspect the 1977 listing. Every statement about the historical program below is INFERRED or UNKNOWN.

## The artifact and its world
The ELC3 edition says Pedro Barbosa made poems in 1976 with the programs «Permuta» and «Texal» (OBSERVED, intro_en.xml line 2).
The brief says Azevedo Machado wrote PERMUTA in FORTRAN and that a subroutine P3 permutes three groups (not verified).

## Three separate parts
1. The generator. It visits arrangements of the groups.
2. The text matrix. It holds the groups. The generator does not read their meaning.
3. The output filter. It accepts or rejects a finished line.
A person can change one part and keep the other two. The tests do this.

## Candidate rule (INFERRED)
Keep three groups in positions 0, 1, 2. Position 1 is the pivot. Exchange the pivot with position 2, then 0, then 2, then 0, then 2. Print after each exchange.
Two alternating exchanges visit all six orders once. A sixth exchange returns to the start (T-STRUCT-1).

## A second documented mechanism (OBSERVED)
The 2014 web edition does not permute. It samples a phrase for each slot, with replacement (Poemario.js lines 384–391).
A permutation uses each group once in each line. Sampling can repeat a group in one line.
So the change of apparatus from 1977 to 2014 possibly changed the rule, not only the language. The 1977 side of that comparison is UNKNOWN.

## What a practitioner must know to modify the engine
- The swap list is the generator. Its length sets the number of rows.
- Positional identity and textual identity differ. Duplicate groups give six rows but fewer unique lines.
- The filter sees text. It cannot tell two equal groups apart (T-DUP-3).

## Testable statements (written before the build)
- P1: Three distinct groups give six unique lines.
- P2: 'Group 1 first' accepts exactly two lines.
- P3: One repeated exchange gives two unique lines.
- P4: A disabled exchange gives one unique line.

## Limits
A passing test shows the behaviour of this reconstruction. It does not confirm the printed order.
""")
jdump(M / "theory.json", {"item": "POEX-PERMUTA-1977", "inputs": ["three text groups", "swap list", "filter"], "outputs": ["ordered list of lines", "accepted flags"],
      "states": ["array of three positions", "step counter"], "transitions": ["exchange position 1 with position j"], "invariants": ["each line holds each positional group exactly once", "rows = swaps + 1"],
      "dependencies": [], "purposes": "Enumerate the arrangements of text groups for a combinatory poem (INFERRED).", "documented_mechanisms": [],
      "plausible_alternatives": ["another swap order", "a recursive permutation", "random sampling as in the 2014 edition"], "unknowns": ["printed P3 order", "acceptance function", "group delimiters and input format"]})
jdump(M / "behavior_spec.json", {"item": "POEX-PERMUTA-1977", "behavior": "Enumerate the six arrangements of three groups", "observable_invariant": "6 rows; set of rows = set of all 3! orders when groups are distinct",
      "baseline": "T-BASE-1, T-BASE-2", "mutation": "T-MUT-1, T-MUT-2", "ablation": "T-ABL-1, T-ABL-2", "observer_change": "T-OBS-1", "fixture_source": "ARCHIVE-SWARM.poml (candidate)"})
jdump(M / "rules.json", {"item": "POEX-PERMUTA-1977", "models_used": [
      {"id": "DIRECT", "primitive": "array element", "operation": "exchange", "kind": "functional reconstruction (candidate)", "engine": "permutaDirect"},
      {"id": "REG", "primitive": "integer register", "operation": "SET, MOV, DEC, JZ, JMP, OUT, HALT", "kind": "formal translation of the candidate rule", "engine": "RegisterMachine + compileRegisterProgram"},
      {"id": "SLOT", "primitive": "word slot", "operation": "seeded random substitution", "kind": "restatement of the mechanism observed in Poemario.js", "engine": "slotSubstitute"}],
      "models_not_used": {"CA": "no local-neighbourhood structure in the behaviour", "TM": "not built in this cycle", "SK": "not built in this cycle", "GRAPH": "not built in this cycle; T-STRUCT-1 shows the six orders form one cycle, which a later graph engine can use"},
      "filters": [{"id": "acceptAll", "status": "reported, not verified"}, {"id": "group1First", "status": "contemporary experiment (2026)"}]})
rm_meas = next((t["actual"] for t in mt if t["test_id"] == "M-RULIAL-1"), None)
jdump(M / "translation_matrix.json", {"item": "POEX-PERMUTA-1977", "rows": [
      {"from": "DIRECT", "to": "REG", "encoding": "group at start position p → integer p+1 in register Rp", "decoding": "OUT tuple (R0,R1,R2) → groups[k−1]", "preserved": ["output sequence for every swap list of length 5 over {0,1,2} (T-XENG-2)"],
       "permitted_differences": ["instruction count", "no access to text inside the machine"], "type": "formal emulation over a finite test set", "claim_of_equivalence": False},
      {"from": "permutation (candidate 1977 rule)", "to": "SLOT (2014 edition rule)", "preserved": ["vocabulary", "line length"], "lost": ["each group once per line", "finite exhaustive list"], "gained": ["unbounded stream", "larger line space"],
       "type": "different mechanism; not a translation", "claim_of_equivalence": False}],
      "operative_distance": {"RULIAL": rm_meas, "NAURIAN": "see audit.md, gate G6", "MEDIAL": "printed listing and printout → phone screen with stepped display", "MATERIAL": "static page, one JS module, no network; 1977 hardware requirements UNKNOWN",
                             "OPERATIVE": "before (2014 edition): stop, resume, change speed, read matrix. after: enter groups, edit swap list, disable exchange, filter, step, export", "INSTITUTIONAL": "source scan blocked; ELC3 text is NoDerivatives, so the study uses new text"}})
jdump(M / "zettel.json", [
  {"ID": "Z-POEX-01", "SOURCE": perm["record_url"], "OBSERVATION": "The run could not read the listing. The brief supplies a swap order.", "QUESTION": "Does the printed P3 exchange in the order 2, 0, 2, 0, 2 around position 1?",
   "DEEPER_QUESTION": "Does the listing hold the general N-group routine, and is P3 a special case or a separate subroutine?", "TENSION": "The engine passes every test, and none of the tests can confirm the historical order.",
   "MISSING": "Page images of pages 157–159 and 162.", "BOUNDARY": "HTTP 403 from po-ex.net.", "CITATION_TRAIL": ["evidence.jsonl PM-01", "evidence.jsonl PM-03", "blocked.json B-POEX-01"],
   "TEST": "Put the PDF in originals/. Render the four pages. Compare the DO loop and the exchange statements with CANDIDATE_SWAPS, line by line.", "NEXT_ACTION": "Obtain the PDF by hand. Then set PM-03 to OBSERVED or correct the fixture."},
  {"ID": "Z-POEX-02", "SOURCE": cyb["record_url"], "OBSERVATION": "The 2014 engine samples with replacement. A permutation does not repeat a group in a line. Cycle 2: the 1976 TEXAL listing also samples with replacement (POEX-TEXAL-1977, TX-03).", "QUESTION": "Did the 1976 Porto poem come from PERMUTA or from TEXAL?",
   "DEEPER_QUESTION": "When a translation changes the rule and keeps the vocabulary, which one is the poem?", "TENSION": "Cycle 1 read sampling as a change made by the 2014 edition. The TEXAL listing shows that sampling is historical. The edition keeps one of the two 1976 rules and drops the other.",
   "MISSING": "The 1977 printed outputs (PO.EX 'textos' page).", "BOUNDARY": "Text matrices are CC BY-NC-ND 4.0.", "CITATION_TRAIL": ["POEX-BARBOSA-CYBERLIT/evidence.jsonl PX-05", "PX-06", "PX-09", "test_results.json T-SLOT-1"],
   "TEST": "Count repeated phrases inside single lines of the 1977 printout. A permutation predicts zero.", "NEXT_ACTION": "Acquire the 1977 text scans and run the count."},
  {"ID": "Z-POEX-03", "SOURCE": "test_results.json T-DUP-3", "OBSERVATION": "With duplicate groups the text filter accepts 4 rows, not 2.", "QUESTION": "Does an acceptance rule belong to positions or to text?",
   "DEEPER_QUESTION": "Does the same question decide what counts as 'the same shot' when the operation moves to film editing?", "TENSION": "The generator knows positions. The filter knows only strings.",
   "MISSING": "The original acceptance function.", "BOUNDARY": "Contemporary experiment.", "CITATION_TRAIL": ["evidence.jsonl PM-07"], "TEST": "Add a positional filter. Predict 2 accepted rows for water | water | nothing. Run both filters.", "NEXT_ACTION": "Carry the positional/textual distinction into the first cross-habitat test."}])
perm["theory"] = {"purpose": "Enumerate arrangements of text groups (INFERRED).", "mechanism": "Candidate: alternate two exchanges around a pivot position.",
                  "invariants": ["6 rows", "each positional group once per line"], "unknowns": ["printed order", "acceptance function"]}
perm["translations"] = [{"from": "DIRECT", "to": "REG", "kind": "formal emulation over a finite test set"}]
perm["tests"] = [t["test_id"] for t in mt]
perm["new_capacities"] = ["Edit the swap list and see the order change.", "Disable the exchange.", "Step a register machine and read its registers.", "Apply a filter and separate positional from textual counts.", "Export a run as JSON."]
perm["lost_capacities"] = ["The FORTRAN source and its input format (not inspected).", "Barbosa's text matrices (not used; NoDerivatives).", "Printed output as a physical object."]
perm["next_questions"] = ["Z-POEX-01", "Z-POEX-02", "Z-POEX-03"]
perm["links"] = {"artifact": "ARCHIVE-POEX/POEX-PERMUTA-1977/reconstruction/index.html", "tests": "ARCHIVE-POEX/POEX-PERMUTA-1977/test_results.json", "evidence": "ARCHIVE-POEX/POEX-PERMUTA-1977/evidence.jsonl",
                 "rights": "ARCHIVE-POEX/POEX-PERMUTA-1977/rights.json", "theory": "ARCHIVE-POEX/POEX-PERMUTA-1977/theory.md", "audit": "ARCHIVE-POEX/POEX-PERMUTA-1977/audit.md", "zettel": "ARCHIVE-POEX/POEX-PERMUTA-1977/zettel.json"}


# ============================================================ cycle 2: TEXAL listing and book part 1 (user uploads)
X = P / "POEX-TEXAL-1977"
xt = load_tests(X)
UP = "Supplied by the user as an upload on 2026-12-09. The lab did not download it. Its PO.EX URL was not confirmed by a request."
tex = poex("POEX-TEXAL-1977", "TEXAL program listing (in Literatura Cibernética 1, 1977)", U + "images/stories/pedrobarbosa/lc1/pb_lc1_programatexal_1977.pdf", "built",
           "random choice of one alternative per text section", files_under("ARCHIVE-POEX/POEX-TEXAL-1977/"), creator="Azevedo Machado (program); Pedro Barbosa (book)", date="1976-05-12 (job line 12/05/76, day-first reading INFERRED); printed 1977", media="program listing (scan)", note=UP)
tex["asset_urls"] = []; tex["record_url"] = "https://po-ex.net/taxonomia/materialidades/digitais/azevedo-machado-texal/"
SRC = "originals/pb_lc1_programatexal_1977.pdf"
tx_ev = [
  ev("TX-01", "OBSERVED", "The scan has two pages with printed page numbers 163 and 164. They hold a FORTRAN listing under the heading «O PROGRAMA TEXAL». Its first line is \"& JOB; TEXAL; 12/05/76;\".", SRC, "pp. 163–164; job line p. 163", "The scan has no text layer. The lab read the characters from page images on 2026-12-09. INFERRED: 12/05/76 is 12 May 1976 (day first)."),
  ev("TX-02", "OBSERVED", "The program reads a number of sections NT (1 to 10). Each section has a fixed string IT of 0 to 24 characters and NTL alternatives (2 to 99), each of 0 to 24 characters.", SRC, "p. 163, from READ(4, 100) NT to label 51; DIMENSION line", "The test is NTLI .GE. 100, so 99 is the highest count. An alternative of 0 characters is permitted."),
  ev("TX-03", "OBSERVED", "For each section the program computes ITO = ALETOR(K)*NTL(NO)*.999999999, then ITO = ITO+1, and writes alternative ITO. One choice does not change the next choice.", SRC, "p. 164, label 30 and the next line", "The body of ALETOR is not in the listing."),
  ev("TX-04", "OBSERVED", "The program collects output in a buffer LINHA of 144 characters and when the count passes 120 it prints the characters before the last piece and moves the last piece to the start.", SRC, "p. 164, labels 20, 56, 40, 58, 200", "FORMAT(1X, 120A1) sets a line of 120 characters."),
  ev("TX-05", "OBSERVED", "The number of executions NEXC is 1 to 60. The program has five STOP statements with codes 1 to 5 for input outside the limits.", SRC, "STOP 1 to 4 on p. 163; STOP 5 on p. 164", "None."),
  ev("TX-06", "OBSERVED", "The seed K counts loop passes until the function NCHAVE(2) returns 1. Then K = IABS(2*K+1).", SRC, "p. 163, labels 53 and 52", "NCHAVE is external. INFERRED: it reads a console key, so the time the operator waits sets the seed."),
  ev("TX-07", "UNKNOWN", "The bodies of ALETOR and NCHAVE, the input medium, and the exact data of any 1976 run.", "none", "none", "Not in the two pages."),
  ev("TX-08", "ENACTED", "A matrix with 12 possible texts gives 12 distinct texts and 48 repeats in 60 executions.", "M-REPEAT-1", "test_results.json", "Uses a stand-in for ALETOR (SYNTHESIZED)."),
  ev("TX-09", "ENACTED", "Without the factor .999999999 a random value of 1 gives an index one above the list. With the factor it does not.", "T-MUT-1; T-ITO-1", "test_results.json", "Shows what the factor prevents in this restatement. Whether ALETOR could return 1 is UNKNOWN."),
  ev("TX-10", "ENACTED", "A random function fixed at 0 gives one text in every execution.", "T-ABL-1", "test_results.json", "None."),
  ev("TX-11", "ENACTED", "The same rule orders film shots: 12 executions over three CLIP classes give 12 cuts of 3 shots, each from its class.", "T-CUT-1", "../../cineosis/test_results.json", "Contemporary experiment (2026). Not a historical use."),
]
jl(X / "evidence.jsonl", tx_ev); tex["evidence"] = [e["claim_id"] for e in tx_ev]
jdump(X / "rights.json", {"item": "POEX-TEXAL-1977", **RIGHTS["UNK"], "rights_source": None, "attribution": "Listing: Azevedo Machado, program TEXAL (1976), printed in Pedro Barbosa, Literatura Cibernética 1 (1977), pp. 163–164", "checked_at": RUN_DATE,
      "note": "The lab did not read a rights statement for the scan. The scan and page images stay in originals/ and are not in the git tree. The reconstruction is new code (2026) that restates the rule. It quotes three short statements from the listing as evidence. Sample text and film use are new."})
text(X / "theory.md", """
# Theory — TEXAL

Language: STE-style controlled English. This text is not certified ASD-STE100.

## Status
The lab read the two-page listing (pp. 163–164) in a scan that the user supplied. Statements about the listing are OBSERVED. Statements about its use are INFERRED or UNKNOWN.

## The artifact and its world
Part 1 of the book says the programs ran on an NCR-Elliott 4130 at LACA, Faculty of Sciences, Porto, and that Eng. Azevedo Machado wrote them (OBSERVED, POEX-LC1-PARTE1-1977).
The book speaks of two methods and two programs. PERMUTA is one. TEXAL is the other.

## The rule
A text is a row of sections. Each section has a fixed part and a list of alternatives. For each execution the program writes each fixed part and one alternative.
The alternative comes from ALETOR, a random function. One choice does not depend on another choice. Thus the same alternative can come again, in the next execution or in the next section.

## Three small parts that carry theory
1. The factor .999999999. It keeps the index inside the list if the random value is 1. The programmer knew the edge and closed it.
2. The seed. K counts until the operator sets a key. The wait of a person becomes the start of the series. The body of NCHAVE is UNKNOWN.
3. The line buffer. The program prints when the buffer passes 120 characters. A text has no line ends of its own. The printer width makes them.

## What this changes in the lab
Cycle 1 said: the 2014 edition samples, and a permutation does not. It asked if sampling was a change by the edition.
The listing answers a part of this. Sampling with replacement is a 1976 rule. The 2014 engine keeps the TEXAL rule. The PERMUTA rule has no successor in that edition.

## Transfer to film (contemporary experiment)
Replace "alternative string" with "shot". Replace "list of alternatives" with "class of shots". The rule runs without change (cineosis/operator.js).
The class comes from CLIP, from a sign affinity, or from the source film. CLIP gives a pointer. It does not give a reading. A person reads the shot.

## Unknowns
ALETOR. NCHAVE. The input medium. Which poems came from which program. The PERMUTA listing.
""")
jdump(X / "behavior_spec.json", {"item": "POEX-TEXAL-1977", "inputs": {"NT": "1..10 sections", "IT": "fixed string, 0..24 characters", "NTL": "2..99 alternatives per section", "alternative": "0..24 characters", "NEXC": "1..60 executions", "key": "operator sets console key; loop count gives K"},
      "outputs": "lines of at most 144 buffered characters, printed when the buffer passes 120", "stops": {"1": "NT outside 1..10", "2": "fixed string too long", "3": "NTL outside 2..99", "4": "alternative too long", "5": "NEXC outside 1..60"}, "checked_against_scan": "2026-12-09, pp. 163–164"})
jdump(X / "rules.json", {"item": "POEX-TEXAL-1977", "rules": [
      {"id": "R1", "type": "OBSERVED", "rule": "ITO = trunc(ALETOR(K) * NTL(NO) * .999999999) + 1"}, {"id": "R2", "type": "OBSERVED", "rule": "K = |2K + 1| after the key wait"},
      {"id": "R3", "type": "OBSERVED", "rule": "flush LINHA when length > 120"}, {"id": "R4", "type": "SYNTHESIZED", "rule": "ALETOR stand-in: mulberry32 seeded with K"}]})
jdump(X / "translation_matrix.json", {"item": "POEX-TEXAL-1977", "rows": [
      {"from": "FORTRAN listing (1976)", "to": "engine.js (2026)", "preserved": ["limits", "choice formula", "seed formula", "line flush rule", "STOP codes"], "lost": ["ALETOR number series", "console key", "printer"], "gained": ["trace of each choice", "replaceable random function"], "type": "restatement from a reading of the scan; not an emulation", "claim_of_equivalence": False},
      {"from": "TEXAL rule on strings", "to": "TEXAL rule on film shots (cineosis/operator.js)", "preserved": ["sections", "2..99 alternatives", "independent choice", "seed"], "lost": ["24-character limit", "line buffer"], "gained": ["classes from CLIP or from source film", "EDL export"], "type": "contemporary transfer of an operation to another medium", "claim_of_equivalence": False},
      {"from": "TEXAL (1976)", "to": "Poemario.js (2014)", "preserved": ["choice with replacement from a list"], "lost": ["fixed parts as separate fields", "seed from operator"], "gained": ["word slots inside verse templates", "continuous stream"], "type": "same family of rule (compare PX-05 with TX-03); lineage through Syntext not inspected", "claim_of_equivalence": False}]})
jdump(X / "zettel.json", [
  {"ID": "Z-TEXAL-01", "SOURCE": SRC, "OBSERVATION": "The seed is a count of loop passes until the operator sets a key.", "QUESTION": "Is the operator's wait the only source of difference between two runs with the same data?",
   "DEEPER_QUESTION": "Where is the author when a hand on a console key starts the series?", "TENSION": "The book speaks of the machine that writes. The listing puts a human time at the start.", "MISSING": "The body of NCHAVE and the NCR-Elliott 4130 console manual.",
   "BOUNDARY": "Two pages only.", "CITATION_TRAIL": ["evidence.jsonl TX-06", "TX-07"], "TEST": "Find the 4130 FORTRAN library documentation. Check what NCHAVE(2) reads.", "NEXT_ACTION": "Forage for NCR-Elliott 4130 documentation."},
  {"ID": "Z-TEXAL-02", "SOURCE": "../../cineosis/test_results.json", "OBSERVATION": "The rule cuts film when a class of shots stands for a list of alternatives.", "QUESTION": "Which classes make a cut that a person can read: CLIP subject, sign affinity, or source film?",
   "DEEPER_QUESTION": "Is a Deleuze sign a class (many shots can fill it) or a reading (one viewer, one shot)?", "TENSION": "TEXAL needs lists. Cineosis says a sign is read, not detected.", "MISSING": "Human readings of the 101 shots.",
   "BOUNDARY": "Sign affinity here uses text prototypes only.", "CITATION_TRAIL": ["evidence.jsonl TX-11", "cineosis/shots.json clip block"], "TEST": "Three people read 30 shots in the Cineosis reader. Build classes from readings. Compare cuts with CLIP classes at the same seed.", "NEXT_ACTION": "Load collection archaive-nisv into the Cineosis Lab reader."},
  {"ID": "Z-TEXAL-03", "SOURCE": "POEX-BARBOSA-CYBERLIT/evidence.jsonl PX-05", "OBSERVATION": "The 1976 TEXAL rule and the 2014 Poemario rule both choose with replacement.", "QUESTION": "Did Syntext (1996) carry the TEXAL rule to 2014, and where did PERMUTA go?",
   "DEEPER_QUESTION": "Why does one of two sibling programs get a lineage and the other does not?", "TENSION": "The edition names both programs and runs one rule.", "MISSING": "Syntext source. PERMUTA listing.", "BOUNDARY": "po-ex.net refused requests.",
   "CITATION_TRAIL": ["TX-03", "PX-05", "PX-07"], "TEST": "Read the PERMUTA listing. Search Syntext documentation for a permutation mode.", "NEXT_ACTION": "Obtain pb_lc1_programapermuta_1977.pdf."}])
tex["theory"] = {"purpose": "Generate texts by one random choice per section (OBSERVED).", "mechanism": "Independent choice with replacement; seed from operator key wait.", "invariants": ["one alternative per section per execution", "index always inside 1..NTL"], "unknowns": ["ALETOR", "NCHAVE", "input medium"]}
tex["translations"] = [{"from": "FORTRAN listing", "to": "engine.js", "kind": "restatement"}, {"from": "strings", "to": "film shots", "kind": "contemporary transfer"}]
tex["tests"] = [t["test_id"] for t in xt]
tex["new_capacities"] = ["Read every choice with its random value.", "Remove the .999999999 factor and see the failure.", "Fix the random function.", "Order film shots with the same rule."]
tex["lost_capacities"] = ["The ALETOR number series.", "The console key and the operator's wait.", "The line printer."]
tex["next_questions"] = ["Z-TEXAL-01", "Z-TEXAL-02", "Z-TEXAL-03"]; tex["blockers"] = []
b = "ARCHIVE-POEX/POEX-TEXAL-1977/"
tex["links"] = {"artifact": b + "reconstruction/index.html", "tests": b + "test_results.json", "evidence": b + "evidence.jsonl", "rights": b + "rights.json", "theory": b + "theory.md", "audit": b + "audit.md", "zettel": b + "zettel.json"}

B1 = P / "POEX-LC1-PARTE1-1977"
bk = poex("POEX-LC1-PARTE1-1977", "Pedro Barbosa — A Literatura Cibernética 1, part 1 (scan)", U + "images/stories/pedrobarbosa/lc1/pb_lc1_1977_parte1.pdf", "evidence", "none (book text about the programs)",
          files_under("ARCHIVE-POEX/POEX-LC1-PARTE1-1977/"), creator="Pedro Barbosa", date="1977", media="book (scan)", note=UP + " The lab read pages 7 to 15 only.")
bk["asset_urls"] = []
bk_ev = [
  ev("LC-01", "OBSERVED", "The text says the programs ran on an NCR-Elliott 4130 computer at LACA, Faculdade de Ciências do Porto.", "originals/pb_lc1_1977_parte1.pdf", "pp. 7–15 (exact page not recorded)", "Read by eye from a scan with no text layer."),
  ev("LC-02", "OBSERVED", "The text names Eng. Azevedo Machado as the author of the programs.", "originals/pb_lc1_1977_parte1.pdf", "pp. 7–15 (exact page not recorded)", "None."),
  ev("LC-03", "OBSERVED", "The text speaks of two methods and two programs, and gives a rate of 5 200 verses per hour.", "originals/pb_lc1_1977_parte1.pdf", "pp. 7–15 (exact page not recorded)", "Which program the rate belongs to was not recorded."),
  ev("LC-04", "UNKNOWN", "Everything after page 15 of the scan.", "none", "none", "Not read in this run."),
]
jl(B1 / "evidence.jsonl", bk_ev); bk["evidence"] = [e["claim_id"] for e in bk_ev]
jdump(B1 / "rights.json", {"item": "POEX-LC1-PARTE1-1977", **RIGHTS["UNK"], "rights_source": None, "attribution": "Pedro Barbosa, A Literatura Cibernética 1 (1977)", "checked_at": RUN_DATE,
      "note": "Rights statement not read. The scan stays in originals/ and is not in the git tree. The lab holds short paraphrases only."})
bk["links"] = {"evidence": "ARCHIVE-POEX/POEX-LC1-PARTE1-1977/evidence.jsonl", "rights": "ARCHIVE-POEX/POEX-LC1-PARTE1-1977/rights.json"}; bk["blockers"] = []

# ============================================================ gates
g6 = json.loads((LAB / "g6_results.json").read_text()) if (LAB / "g6_results.json").exists() else {}
def gates(item, tests, base):
    g = dict(base); g["G5"] = gate_g5(tests); g["G6"] = g6.get(item, {}).get("status", "NOT_TESTED"); return g
perm["gates"] = gates("POEX-PERMUTA-1977", mt, {"G1": "BLOCKED", "G2": "BLOCKED", "G3": "PASS", "G4": "PASS", "G7": "PASS", "G8": "PASS"})
perm["gate_notes"] = {"G1": "Source identity known from the brief; item rights not read (host refused).", "G2": "Source file not acquired; record is reference-only.", "G3": "Every historical claim carries INFERRED or UNKNOWN.",
                      "G4": "Two engines execute; controls change execution.", "G6": g6.get("POEX-PERMUTA-1977", {}).get("note")}
tex["gates"] = gates("POEX-TEXAL-1977", xt, {"G1": "BLOCKED", "G2": "PASS", "G3": "PASS", "G4": "PASS", "G7": "PASS", "G8": "PASS"})
tex["gate_notes"] = {"G1": "Source identity read from the scan; rights statement not read.", "G2": "User upload; PDF signature, size and SHA-256 recorded.", "G6": g6.get("POEX-TEXAL-1977", {}).get("note") or "No independent reviewer task ran for this build."}
lrec["gates"] = gates(BUILT_NISV, lt, {"G1": "PASS", "G2": "PASS", "G3": "PASS", "G4": "PASS" if lrec["status"] == "built" else "NOT_TESTED", "G7": "PASS", "G8": "PASS"})
lrec["gate_notes"] = {"G1": "Licence label read from the API record.", "G2": "MP4 signature, size and SHA-256 recorded.", "G6": g6.get(BUILT_NISV, {}).get("note")}

# ============================================================ manifest, blocked, task graph
total_bytes = sum(a["bytes"] or 0 for a in acq)
manifest = {"lab": "archive-lab", "generated_at": NOW, "language": "STE-style controlled English (not certified ASD-STE100)",
            "limits": {"download_budget_mb": 500, "downloaded_mb": round(total_bytes / 1e6, 2), "max_cycles": 3, "cycles_run": 3},
            "runtime_limitations": ["Pages that import engine.js need a static HTTP server.", "originals/ directories are not in the git tree. Run tools/reacquire.sh.",
                                    "No external AI service received archival material."],
            "counts": {"candidates": len(records), "by_archive": {a: sum(r["archive_id"] == a for r in records) for a in ("ARCHIVE-POEX", "ARCHIVE-NISV")},
                       "files_acquired": sum(a["acquisition_status"].startswith("acquired") for a in acq), "requests_failed": sum(a["acquisition_status"] == "failed" for a in acq),
                       "built": sum(r["status"] == "built" for r in records)},
            "records": records}
jdump(LAB / "manifest.json", manifest)
jdump(LAB / "blocked.json", blocked)
T = lambda i, agent, title, deps, status, out: {"id": i, "agent": agent, "title": title, "depends_on": deps, "status": status, "outputs": out}
jdump(LAB / "task_graph.json", {"generated_at": NOW, "tasks": [
  T("T01", "A01", "Forage ARCHIVE-NISV: resolve 9 seeds + 1 extra through the PeerTube API", [], "done", ["ARCHIVE-NISV/candidates.jsonl", "ARCHIVE-NISV/_catalog/"]),
  T("T02", "A01", "Forage ARCHIVE-POEX: probe listed URLs", [], "done-with-blocker", ["blocked.json#B-POEX-01"]),
  T("T03", "A02", "Rights and acquisition, NISV: 3 films, 10 preview images", ["T01"], "done", ["acquisition_log.jsonl"]),
  T("T04", "A02", "Rights and acquisition, POEX: ELC3 edition files", ["T02"], "done", ["ARCHIVE-POEX/POEX-BARBOSA-CYBERLIT/rights.json"]),
  T("T05", "A03", "Contact sheets and timecoded observations for 3 films", ["T03"], "done", ["ARCHIVE-NISV/*/extracted/", "ARCHIVE-NISV/*/evidence.jsonl"]),
  T("T06", "A03", "Read Poemario.js and the XML matrices", ["T04"], "done", ["ARCHIVE-POEX/POEX-BARBOSA-CYBERLIT/evidence.jsonl"]),
  T("T07", "A03", "Inspect PERMUTA pages 157–159 and 162", ["T02"], "blocked", ["blocked.json#B-POEX-01"]),
  T("T08", "A04", "Theory and behaviour specification, PERMUTA study", ["T06"], "done", ["ARCHIVE-POEX/POEX-PERMUTA-1977/theory.md"]),
  T("T09", "A04", "Theory and behaviour specification, lifeboat", ["T05"], "done", [f"ARCHIVE-NISV/{BUILT_NISV}/theory.md"]),
  T("T10", "A05", "Rules and translation matrix, both builds", ["T08", "T09"], "done", ["*/rules.json", "*/translation_matrix.json"]),
  T("T11", "A06", "Build M01: two engines, page, tests", ["T10"], "done", ["ARCHIVE-POEX/POEX-PERMUTA-1977/reconstruction/"]),
  T("T12", "A06", "Build M02: hydrostatic engine, page, tests", ["T10"], "done" if lrec["status"] == "built" else "pending", [f"ARCHIVE-NISV/{BUILT_NISV}/reconstruction/"]),
  T("T13", "A07", "Audit: run tests, browser check on phone and desktop sizes, independent reviewer task", ["T11", "T12"], "done" if g6 else "pending", ["*/audit.md", "g6_results.json"]),
  T("T14", "A00", "Visual index, manifest, blocked list", ["T13"], "done", ["index.html", "manifest.json", "blocked.json"]),
  T("T15", "A00", "M03 The Museum of Dead Programs: TEXAL restatement from the user-supplied scan", ["T06"], "done", ["ARCHIVE-POEX/POEX-TEXAL-1977/reconstruction/"]),
  T("T18", "A03", "Cineosis method on 10 NISV films: scene cuts, thumbs, CLIP subject, scale, sign affinity", ["T03"], "done", ["cineosis/shots.json", "tools/cineosis_ingest.py", "tools/clip_shots.mjs"]),
  T("T19", "A06", "Cross-habitat instrument: TEXAL and PERMUTA as shot operators, Cineosis EDL export", ["T15", "T18"], "done", ["cineosis/index.html", "cineosis/operator.js", "cineosis/test_results.json"]),
  T("T20", "A07", "Independent reviewer task (G6) for the TEXAL build and the shot operator", ["T19"], "not-started", []),
  T("T16", "A00", "M04 The Memory of Water", ["T03"], "not-started", ["blocked.json#B-M04-01"]),
  T("T17", "A01", "Secondary archives, reference forage", [], "not-started", ["blocked.json#B-SEC-01"])]})

# ============================================================ index.html
E = html.escape
def card(r):
    thumb = f'<img loading="lazy" src="{E(r["thumbnail"])}" alt="Archive preview image: {E(r["title"])}">' if r.get("thumbnail") and (LAB / r["thumbnail"]).exists() else '<div class="nothumb">No permitted local image. Use the source link.</div>'
    lk = r.get("links", {})
    links = [f'<a href="{E(r["record_url"])}">Source record ↗</a>']
    for k, lab in (("artifact", "Open the instrument"), ("evidence", "Evidence"), ("tests", "Test results"), ("theory", "Theory"), ("audit", "Audit"), ("zettel", "Zettels"), ("contact_sheet", "Contact sheet"), ("rights", "Rights")):
        if lk.get(k): links.append(f'<a href="{E(lk[k])}"{" class=\"art\"" if k == "artifact" else ""}>{lab}</a>')
    gates_html = ""
    if r.get("gates"):
        gates_html = '<p class="gates">' + " ".join(f'<span class="pill {v}">{k} {v}</span>' for k, v in r["gates"].items()) + "</p>"
    year = (r.get("date") or "")[:4]
    lic = r["rights"]["license"] or "rights not read"
    rk = "open" if (r["rights"]["license"] or "").startswith(("Free", "CC BY-SA", "Creative Commons Attribution-ShareAlike", "GNU")) else ("restricted" if r["rights"]["license"] else "unknown")
    return (f'<article class="card item" data-archive="{r["archive_id"]}" data-year="{year}" data-media="{E(r["media_type"])}" data-status="{r["status"]}" data-rights="{rk}" data-mech="{E(r["mechanism"])}">'
            f'{thumb}<p class="tag">{r["archive_id"]} · {year or "n.d."} · {E(r["media_type"])}</p><h3 class="t">{E(r["title"])}</h3>'
            f'<p class="small">Mechanism: {E(r["mechanism"])}</p><p class="small">Rights: {E(lic)}</p>'
            f'<p><span class="pill {"PASS" if r["status"] == "built" else ("BLOCKED" if r["status"] == "blocked" else "MEASURED")}">{r["status"]}</span></p>{gates_html}'
            f'{"<p class=small>" + E(r["note"]) + "</p>" if r.get("note") else ""}<p class="links">{" · ".join(links)}</p></article>')
order = {"built": 0, "evidence": 1, "candidate": 2, "blocked": 3}
cards = "\n".join(card(r) for r in sorted(records, key=lambda r: (order[r["status"]], r["archive_id"], r.get("date") or "")))
cnt = manifest["counts"]
n_shots = len(json.loads((LAB / "cineosis" / "shots.json").read_text())["shots"])
index = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>archive-lab — operative archaeology index</title><link rel="stylesheet" href="lab.css">
<style>.item img{{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border:1px solid var(--ink);margin-bottom:8px;background:#000}}
.nothumb{{display:flex;align-items:center;justify-content:center;text-align:center;aspect-ratio:4/3;border:1px dashed var(--dim);color:var(--dim);font:13px var(--mono);padding:10px;margin-bottom:8px}}
.t{{font:700 18px/1.25 system-ui,sans-serif;letter-spacing:0;text-transform:none;color:var(--ink);margin:4px 0}}.links{{margin-top:8px;font-size:15px;line-height:2}}.links a.art{{font-weight:700;color:var(--c)}}
.gates{{margin-top:6px;line-height:1.9}}.filters{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px}}.filters select{{width:100%}}[hidden]{{display:none!important}}</style></head><body>
<a class="home" href="../index.html">← In Other Worlds</a><main class="wrap">
<p class="kick">ARCHAIVE lab · cycle 3 · {RUN_DATE}</p><h1>ARCHAIVE lab</h1>
<p class="lede">This index lists {cnt["candidates"]} candidate records from two archives. {cnt["built"]} have a working instrument with tests. Each image below is a preview image published by the archive with its record. No image is synthetic.</p>
<ul class="state"><li>candidates {cnt["candidates"]}</li><li>files acquired {cnt["files_acquired"]}</li><li>requests refused {cnt["requests_failed"]}</li><li>instruments built {cnt["built"]}</li><li>downloaded {manifest["limits"]["downloaded_mb"]} MB of 500</li></ul>
<p class="note warn"><b>Blocked:</b> po-ex.net refused every request. The 1977 PERMUTA listing was not inspected. The TEXAL listing came from the user by upload. See <a href="blocked.json">blocked.json</a>.</p>
<h2>Start here</h2><div class="grid">
<a class="card" href="films.html" style="text-decoration:none"><p class="tag">Watch</p><h3 class="t">The ten films</h3><p class="small">Ten Polygoon items, 1927–1970, with every shot the lab cut. Plays from the Sound &amp; Vision server.</p></a>
<a class="card" href="cineosis/index.html" style="text-decoration:none"><p class="tag">Cut</p><h3 class="t">TEXAL cuts film</h3><p class="small">A 1976 text program and three SCION clauses order {n_shots} shots and export a Cineosis edit list.</p></a>
<a class="card" href="scion/index.html" style="text-decoration:none"><p class="tag">Assign</p><h3 class="t">SCION board</h3><p class="small">443 instructions, eight stations, and the material that the archive must make next.</p></a>
</div>
<h2>Across the archives</h2><div class="card"><p class="tag">ARCHIVE-POEX × ARCHIVE-NISV × Cineosis Lab · contemporary experiment</p><h3 class="t">TEXAL cuts film</h3><p class="small">The 1976 choice rule orders {n_shots} CLIP-labelled shots from 10 Polygoon films and exports a Cineosis EDL.</p><p class="links"><a class="art" href="cineosis/index.html">Open the instrument</a> · <a href="cineosis/shots.json">shots.json</a> · <a href="cineosis/test_results.json">Test results</a> · <a href="cineosis/README.md">Method</a></p></div>
<h2>Browse</h2><div class="filters">
<label>Archive<select id="f-archive"><option value="">All</option><option>ARCHIVE-POEX</option><option>ARCHIVE-NISV</option></select></label>
<label>Decade<select id="f-year"><option value="">All</option>{"".join(f"<option value={d}>{d}0s</option>" for d in sorted({(r.get("date") or "")[:3] for r in records if r.get("date")}))}</select></label>
<label>Media type<select id="f-media"><option value="">All</option>{"".join(f"<option>{E(m)}</option>" for m in sorted({r["media_type"] for r in records}))}</select></label>
<label>Mechanism<select id="f-mech"><option value="">All</option>{"".join(f"<option>{E(m)}</option>" for m in sorted({r["mechanism"] for r in records}))}</select></label>
<label>Rights<select id="f-rights"><option value="">All</option><option value="open">Open or free licence</option><option value="restricted">Restricted (NC-ND)</option><option value="unknown">Not read</option></select></label>
<label>Status<select id="f-status"><option value="">All</option><option>built</option><option>evidence</option><option>candidate</option><option>blocked</option></select></label></div>
<p class="small" id="count" style="margin-top:8px"></p>
<div class="grid" id="cards" style="margin-top:12px">{cards}</div>
<h2>Run files</h2><p class="links"><a href="README.md">README</a> · <a href="manifest.json">manifest.json</a> · <a href="task_graph.json">task_graph.json</a> · <a href="run_log.jsonl">run_log.jsonl</a> · <a href="acquisition_log.jsonl">acquisition_log.jsonl</a> · <a href="blocked.json">blocked.json</a> · <a href="audit.md">audit.md</a> · <a href="references/source_notes.md">source notes</a></p>
<p class="small" style="margin-top:14px">Attribution, Sound &amp; Vision items: {E(NISV_ATTR)}. Licence per item as shown. Text of this index: STE-style controlled English, not certified ASD-STE100.</p>
</main><script>
const ids=["archive","year","media","mech","rights","status"],sel=Object.fromEntries(ids.map(i=>[i,document.getElementById("f-"+i)]));
function apply(){{let n=0;document.querySelectorAll(".item").forEach(c=>{{const d=c.dataset;const ok=(!sel.archive.value||d.archive===sel.archive.value)&&(!sel.year.value||d.year.startsWith(sel.year.value))&&(!sel.media.value||d.media===sel.media.value)&&(!sel.mech.value||d.mech===sel.mech.value)&&(!sel.rights.value||d.rights===sel.rights.value)&&(!sel.status.value||d.status===sel.status.value);c.hidden=!ok;if(ok)n++;}});document.getElementById("count").textContent=n+" of {cnt["candidates"]} records shown";}}
ids.forEach(i=>sel[i].addEventListener("change",apply));apply();
</script></body></html>
"""
(LAB / "index.html").write_text(index, encoding="utf-8")
print("records", len(records), "| built", cnt["built"], "| lifeboat status", lrec["status"], "| gates", perm["gates"], lrec["gates"])
