# Source notes (A01)

Language: STE-style controlled English. Not certified ASD-STE100. Date of the run: 2026-12-09.

## ARCHIVE-NISV — Netherlands Institute for Sound and Vision
- The PeerTube API answers without a key. `GET https://peertube.beeldengeluid.nl/api/v1/videos?count=2` gave `total: 7727`.
- The live schema differs from the example in the brief in one point: `licence` is an object with `id` and `label`.
- The search endpoint is `/api/v1/search/videos?search=TERM`. Titles are in Dutch. English seed titles give no result.
- A video record gives direct MP4 links in `files[].fileDownloadUrl`. Most early items have one 288p file.
- Licence labels seen: "Free of known copyright restrictions", "Attribution - Share Alike", "Attribution - Non Commercial - No Derivatives". PeerTube gives no licence version.
- The Open Images page of item 54180 gives the version: CC BY-SA 3.0.
- www.openbeelden.nl search and browse pages need cookies. The run did not use them. The OAI-PMH endpoint `https://www.openbeelden.nl/feeds/oai/?verb=Identify` answers.
- All nine seeds resolve. See `ARCHIVE-NISV/candidates.jsonl`. Two seeds have two near-identical records (Michelin 1932, stroomlijnfiets 1934, zeilpropellor 1935). The run took the first.
- The 1954 seed title in the brief says "freewheeling". The catalog word is "vrijwielen". The catalog describes a wind-up spring, not a freewheel hub.

## ARCHIVE-POEX — PO.EX
- po-ex.net and www.po-ex.net answer HTTP 403 with the body "403 - Forbidden | Access to this page is forbidden." Four requests, four refusals.
- The run did not change the client identity and did not use another route to the same files.
- The Electronic Literature Collection, Volume 3, hosts an edition of Barbosa's *Cyberliterature*. It answers normally.
- That edition holds 14 XML text matrices and the engine Poemario.js. Licence of the edition: CC BY-NC-ND 4.0. Licence of Poemario.js: GNU GPL v3 or later.
- The 2014 engine samples phrases at random. It holds no permutation routine. See `ARCHIVE-POEX/POEX-BARBOSA-CYBERLIT/evidence.jsonl`.

## ARCHIVE-SECONDARY
Not attempted in this cycle.
