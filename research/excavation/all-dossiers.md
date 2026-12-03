# S001 — Video-to-Game

## Public

**Coordinates:** Lovis Odin; GitHub; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Sampled gameplay footage is used as the design document for a browser game.

**Source leads (not all inspected):** [https://github.com/lovisdotio/video-to-game](https://github.com/lovisdotio/video-to-game)

**CHECKED — source account (pass 1):** The README advertises 31 browser-playable games, each reconstructed from a 10–15-second generated clip. [https://github.com/lovisdotio/video-to-game/blob/main/README.md](https://github.com/lovisdotio/video-to-game/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** SKILL.md, study_video.py, fal_asset.py, gallery/game README, playtest scripts

**CHECKED — source account (pass 1):** `study_video.py` prepares frames, contact sheets, palettes and cuts; `fal_asset.py` logs generation; `record_play.mjs` captures keyboard-driven execution. `best_window.py` selects portions of a recording. A single HTML file and Three.js constitute each published game. [https://github.com/lovisdotio/video-to-game/blob/main/README.md](https://github.com/lovisdotio/video-to-game/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare asset-call totals, omitted audio, and selected best seconds against all takes; recover human corrections.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The README reports 1,013 fal calls, while its three category totals (594 images, 194 models, 290 audio items) add to 1,078. These may count different units; no reconciliation is supplied in the inspected passage. The selected recording is not the complete playtest. [https://github.com/lovisdotio/video-to-game/blob/main/README.md](https://github.com/lovisdotio/video-to-game/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Three.js, fal services, model accounts, browser, GPU/API costs.

**CHECKED — source account (pass 1):** Reported total expenditure is USD 202, about USD 6/game. Python 3.9+, FFmpeg, Node 18+, Playwright and a fal key are prerequisites. [https://github.com/lovisdotio/video-to-game/blob/main/README.md](https://github.com/lovisdotio/video-to-game/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Prompt list, commit history, source films and the 31 playable builds.

**CHECKED — source account (pass 1):** The gallery retains prompts, controls, source and cost records. The README credits MiniMax H3 Max, Seedance 2.5 and Claude Opus 5.5; the claims have not been independently reproduced. [https://github.com/lovisdotio/video-to-game/blob/main/README.md](https://github.com/lovisdotio/video-to-game/blob/main/README.md)


---

# S002 — Ralph Baer's TV Game Unit #1

## Public

**Coordinates:** Sanders Associates; New Hampshire; 1966–67.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A prototype coupled user controls to a television signal.

**Source leads (not all inspected):** [https://americanhistory.si.edu/collections/object-groups/the-father-of-the-video-game-the-ralph-baer-prototypes-and-electronic-games](https://americanhistory.si.edu/collections/object-groups/the-father-of-the-video-game-the-ralph-baer-prototypes-and-electronic-games)

**CHECKED — source account (pass 2):** Smithsonian record nmah_1301993 identifies the apparatus as a vacuum tube spot generator, credited to Ralph Baer. [https://www.si.edu/object/nmah_1301993](https://www.si.edu/object/nmah_1301993)

## Operational

**NOT RETRIEVED — operational record targets:** Unit #1 hardware, lab notebook, wiring diagrams, demonstration photographs

**CHECKED — source account (pass 2):** The generator and a separate alignment generator produce a manually controlled television dot; technician Bob Tremblay assisted Baer. [https://www.si.edu/object/nmah_1301993](https://www.si.edu/object/nmah_1301993)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Which circuits were original, restored, or later described? Locate disagreements over inventorship and terminology.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The title says 1967 but the date-made field says 1966. Court exhibit labels survive on the device from patent disputes; patent claims and original laboratory dates remain to be compared. [https://www.si.edu/object/nmah_1301993](https://www.si.edu/object/nmah_1301993)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Defense contractor laboratory, television standards, component access.

**CHECKED — source account (pass 2):** Aluminum and glass; 10.795 × 15.24 × 12.7 cm. Vacuum tubes were chosen despite available transistors. Not currently on view. [https://www.si.edu/object/nmah_1301993](https://www.si.edu/object/nmah_1301993)

## Historical

**NOT RETRIEVED — chronological record targets:** Baer prototypes, Brown Box development and licensing record.

**CHECKED — source account (pass 2):** Smithsonian account locates the experiments at Sanders Associates in 1966–67. [https://www.si.edu/object/nmah_1301993](https://www.si.edu/object/nmah_1301993)


---

# S003 — AnyGameRenderer

## Public

**Coordinates:** AlayaLab; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Plain proxy recordings and textual captions condition synthesized gameplay appearances.

**Source leads (not all inspected):** [https://github.com/AlayaLab/AnyGameRenderer](https://github.com/AlayaLab/AnyGameRenderer)

**CHECKED — source account (pass 1):** The project claims entity-consistent, frame-aligned generative rendering from primitive gameplay video and textual conditioning. [https://github.com/AlayaLab/AnyGameRenderer](https://github.com/AlayaLab/AnyGameRenderer)

## Operational

**NOT RETRIEVED — operational record targets:** Caption skill, make_caption.py, infer.py, primitive.mp4, generated MP4, benchmark cases

**CHECKED — source account (pass 1):** `make_caption.py` converts a scene specification into a caption; a JSONL job points to the proxy MP4 and caption; `infer.py` generates the output, including audio. The documented clip format uses 24 fps and 1344×768 output. [https://github.com/AlayaLab/AnyGameRenderer](https://github.com/AlayaLab/AnyGameRenderer)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate entity omissions, invented entities, timing failures, seed sensitivity and compute requirements.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The reported 59-case, 753-entity evaluation improves temporal match from 50.9% to 62.9% and positional match from 57.1% to 61.9%, yet hallucination remains 46.0%. Longer clips can exceed the training length. No independent replay or human playtest was conducted here. [https://github.com/AlayaLab/AnyGameRenderer](https://github.com/AlayaLab/AnyGameRenderer)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** CUDA hardware, MiniMax-H3 weights, LoRA, training data and licensing.

**CHECKED — source account (pass 1):** The README lists an 80 GB GPU, 128 GB CPU RAM, 123 GB base weights plus 2.4 GB LoRA, and approximately 17 minutes for 124 frames on H100-class hardware. [https://github.com/AlayaLab/AnyGameRenderer](https://github.com/AlayaLab/AnyGameRenderer)

## Historical

**NOT RETRIEVED — chronological record targets:** Paper, release commits, zero-shot baseline and training example provenance.

**CHECKED — source account (pass 1):** The citation identifies arXiv:2610.31466; the repository documents a fixed MiniMax-H3-related dependency and a caption skill. Preserve the checkpoint and caption with each future test. [https://github.com/AlayaLab/AnyGameRenderer](https://github.com/AlayaLab/AnyGameRenderer)


---

# S004 — Sketchpad

## Public

**Coordinates:** Ivan Sutherland; MIT Lincoln Laboratory; 1963.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Graphical constraints and instances can be manipulated using a light pen.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** NTIS record AD404549 lists I. E. Sutherland's 100-page 1963 doctoral thesis. [https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD404549.xhtml](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD404549.xhtml)

## Operational

**NOT RETRIEVED — operational record targets:** TX-2 demonstration, thesis, constraint solver and master-instance drawings

**CHECKED — source account (pass 2):** The abstract describes drawing directly on a display, with input, output and computation programs interpreting the drawing; repetitive and accurate drawings can be changed. [https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD404549.xhtml](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD404549.xhtml)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Separate demonstrated constraints from subsequent accounts of direct manipulation; locate operator intervention.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The abstract identifies linkage motion as a useful case; it does not establish performance for every proposed domain. The complete thesis and original executable remain unexamined here. [https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD404549.xhtml](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD404549.xhtml)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** TX-2, CRT display, light pen, laboratory access.

**CHECKED — source account (pass 2):** Lincoln Laboratory, MIT, Lexington; digital computer and graphical display. [https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD404549.xhtml](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD404549.xhtml)

## Historical

**NOT RETRIEVED — chronological record targets:** 1963 dissertation and surviving demonstration footage.

**CHECKED — source account (pass 2):** Catalog issue 196401; thesis publication 1963. [https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD404549.xhtml](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD404549.xhtml)


---

# S005 — Kinoautomat: Man and His House

## Public

**Coordinates:** Czechoslovak Pavilion; Expo 67; Montreal.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Audiences selected between two prerecorded alternatives under live moderation.

**Source leads (not all inspected):** [https://nfa.cz/en/25815-kino-automat-man-and-his-house](https://nfa.cz/en/25815-kino-automat-man-and-his-house)

**CHECKED — source account (pass 1):** The Czech National Film Archive identifies the 1967 Czechoslovak production, directors Radúz Činčera, Ján Roháč and Vladimír Svitáček, and actor/moderator Miroslav Horníček. [https://nfa.cz/en/25815-kino-automat-man-and-his-house](https://nfa.cz/en/25815-kino-automat-man-and-his-house)

## Operational

**NOT RETRIEVED — operational record targets:** Seat buttons, voting display, two branches, moderator's script, projection equipment

**CHECKED — source account (pass 1):** At designated points, two previously filmed choices were offered. Horníček moderated the audience’s selections. [https://nfa.cz/en/25815-kino-automat-man-and-his-house](https://nfa.cz/en/25815-kino-automat-man-and-his-house)

**CHECKED — source account (pass 1):** The cinema-specific record identifies seat-connected buttons and a display surrounding the main screen to communicate voting results. Equipment designers: Bohumil Míka and Zdeněk Malina; stage architect: Josef Svoboda. [https://nfa.cz/en/25815-kino-automat-man-and-his-house/for-cinemas](https://nfa.cz/en/25815-kino-automat-man-and-his-house/for-cinemas)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Identify vote counts, branch convergence, catalog duration discrepancies and 1972 censorship.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The archive calls the comedy hour-long in its summary but lists 108 minutes in film metadata. The 1972 censorship decision is described without a specific stated ideological reason. Do not reconcile these details without additional records. [https://nfa.cz/en/25815-kino-automat-man-and-his-house](https://nfa.cz/en/25815-kino-automat-man-and-his-house)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Pavilion auditorium, Expo commissioning, Světozor conversion and screening conditions.

**CHECKED — source account (pass 1):** The 1968 Prague screening required rebuilding the Světozor cinema; the catalog describes the reconstruction as costly. [https://nfa.cz/en/25815-kino-automat-man-and-his-house](https://nfa.cz/en/25815-kino-automat-man-and-his-house)

## Historical

**NOT RETRIEVED — chronological record targets:** Expo presentation, Prague 1968 exhibition, prohibition and later reconstruction.

**CHECKED — source account (pass 1):** Montreal Expo 67 precedes Prague 1968 and the 1972 ban. The national archive supplies the credits and title history. [https://nfa.cz/en/25815-kino-automat-man-and-his-house](https://nfa.cz/en/25815-kino-automat-man-and-his-house)


---

# S006 — MeshAxiom

## Public

**Coordinates:** AlayaLab; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Visual references are converted into explicit editable meshes.

**Source leads (not all inspected):** [https://github.com/AlayaLab/MeshAxiom](https://github.com/AlayaLab/MeshAxiom)

**CHECKED — source account (pass 2):** Project page describes MeshAxiom-Base generating explicit compact meshes from an image and requested face budget. [https://alaya-lab.github.io/MeshAxiom/](https://alaya-lab.github.io/MeshAxiom/)

## Operational

**NOT RETRIEVED — operational record targets:** Mesh generation examples, face-budget settings, scene programs, material assignments

**CHECKED — source account (pass 2):** Asset records link meshes to modules and scene programs; geometry and material views represent the same scene state. [https://alaya-lab.github.io/MeshAxiom/](https://alaya-lab.github.io/MeshAxiom/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare requested versus actual topology, silhouette and unseen surfaces; recover failed exports.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Showcase uses selected meshes, bounded repairs, external materials and authored rigs/motion. H3 appearance is a separate example. The page says workflow tools will follow, so showcase is not proof of a fully released end-to-end pipeline. [https://alaya-lab.github.io/MeshAxiom/](https://alaya-lab.github.io/MeshAxiom/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU requirements, mesh formats, licenses, downstream editor dependencies.

**CHECKED — source account (pass 2):** Model weights available via Hugging Face per project page; tool release and actual compute not independently verified. [https://alaya-lab.github.io/MeshAxiom/](https://alaya-lab.github.io/MeshAxiom/)

## Historical

**NOT RETRIEVED — chronological record targets:** Model release, demonstration assets and baseline comparisons.

**CHECKED — source account (pass 2):** Space Saga showcase includes a sequence of named scenes; retain the source, generated mesh and authored layout separately. [https://alaya-lab.github.io/MeshAxiom/](https://alaya-lab.github.io/MeshAxiom/)


---

# S007 — Lorna

## Public

**Coordinates:** Lynn Hershman Leeson; 1979–84.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Domestic video narrative is traversed through remote-control choices.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Whitney accession 2019.291, edition 3/5 plus one artist proof, identifies Lorna as a 1979–1984 installation. [https://whitney.org/collection/works/57679](https://whitney.org/collection/works/57679)

**CHECKED — source account (pass 2):** ADA labels the work 1979–1982, while its descriptive text supplies 1979–1983. [https://www.archive-digitalart.eu/database/general/work/lorna.html](https://www.archive-digitalart.eu/database/general/work/lorna.html)

## Operational

**NOT RETRIEVED — operational record targets:** LaserDisc, remote, branching menu, installation diagram and scripts

**CHECKED — source account (pass 2):** The installation combines video, sound, modified remote control, television and a furnished domestic setting; storyboards are framed within the installation. [https://whitney.org/collection/works/57679](https://whitney.org/collection/works/57679)

**CHECKED — source account (pass 2):** Hardware list: TV, laserdisc player, speakers, remote, table and chair. [https://www.archive-digitalart.eu/database/general/work/lorna.html](https://www.archive-digitalart.eu/database/general/work/lorna.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate inaccessible branches, differences between installations and participant testimony.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The catalog describes the interactive laserdisc as shown on DVD. The migrated medium must be distinguished from original playback. Compare the branch structure and latency across versions. [https://whitney.org/collection/works/57679](https://whitney.org/collection/works/57679)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The artist's 1981 notes distinguish nonresponsive video from the possibility of dialogue in interactive works. Dating differs from the Whitney's 1979–84. [https://www.archive-digitalart.eu/database/general/work/lorna.html](https://www.archive-digitalart.eu/database/general/work/lorna.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Domestic television conventions, gallery apparatus, LaserDisc availability.

**CHECKED — source account (pass 2):** The listed objects include a plastic goldfish in a fishbowl, clothing, magazines and two tables. Dimensions variable; not on view. [https://whitney.org/collection/works/57679](https://whitney.org/collection/works/57679)

**CHECKED — source account (pass 2):** ADA digital record; original installation hardware not examined. [https://www.archive-digitalart.eu/database/general/work/lorna.html](https://www.archive-digitalart.eu/database/general/work/lorna.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Artist archive, exhibition history and preservation record.

**CHECKED — source account (pass 2):** Whitney records the 2018–19 Programmed exhibition; the collection identifier is 2019.291. [https://whitney.org/collection/works/57679](https://whitney.org/collection/works/57679)

**CHECKED — source account (pass 2):** Preserve all three date ranges rather than normalize the register prematurely. [https://www.archive-digitalart.eu/database/general/work/lorna.html](https://www.archive-digitalart.eu/database/general/work/lorna.html)


---

# S008 — Spacewar!

## Public

**Coordinates:** MIT PDP-1 laboratory; 1962.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A computer program produces variable interactive contests.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** CHM records conception by Steve Russell, Martin Graetz and Wayne Wiitanen in 1961. [https://www.computerhistory.org/pdp-1/spacewar/](https://www.computerhistory.org/pdp-1/spacewar/)

**CHECKED — source account (pass 2):** CHM documents restoration of a 1963 DEC PDP-1. [https://www.computerhistory.org/pdp-1/restoration/](https://www.computerhistory.org/pdp-1/restoration/)

## Operational

**NOT RETRIEVED — operational record targets:** PDP-1 source listings, controls, display, starfield and software variants

**CHECKED — source account (pass 2):** Two players control spaceships; a star field, gravity, user inputs and display output are computed. CHM reports >100,000 calculations and >20,000 displayed points per second. [https://www.computerhistory.org/pdp-1/spacewar/](https://www.computerhistory.org/pdp-1/spacewar/)

**CHECKED — source account (pass 2):** Power supplies were repaired first; paper tape reader/punch, display, light pen and typewriter required further work. [https://www.computerhistory.org/pdp-1/restoration/](https://www.computerhistory.org/pdp-1/restoration/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Separate original program from later additions; locate credited contributors and resource disputes.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The grandly named Hingham Institute Space Warfare Study Group was Russell's residence. The game also became a commercial computer demonstration; recover source variants and distinguish game from marketing. [https://www.computerhistory.org/pdp-1/spacewar/](https://www.computerhistory.org/pdp-1/spacewar/)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The conservation principle was reversibility; restored execution is not an unmodified original artifact. [https://www.computerhistory.org/pdp-1/restoration/](https://www.computerhistory.org/pdp-1/restoration/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Time-shared laboratory access, CRT technology and PDP-1 hardware.

**CHECKED — source account (pass 2):** Jack Dennis provided access to a PDP-1 from BBN; Type 30 display and adapted input devices. [https://www.computerhistory.org/pdp-1/spacewar/](https://www.computerhistory.org/pdp-1/spacewar/)

**CHECKED — source account (pass 2):** Volunteer labor, museum storage and maintenance. [https://www.computerhistory.org/pdp-1/restoration/](https://www.computerhistory.org/pdp-1/restoration/)

## Historical

**NOT RETRIEVED — chronological record targets:** Early demonstrations, program circulation and emulator versions.

**CHECKED — source account (pass 2):** Peter Samson, Dan Edwards and Graetz made major additions in spring 1962. [https://www.computerhistory.org/pdp-1/spacewar/](https://www.computerhistory.org/pdp-1/spacewar/)

**CHECKED — source account (pass 2):** The machine powered on May 19, 2004; Spacewar was run March 1, 2005. [https://www.computerhistory.org/pdp-1/restoration/](https://www.computerhistory.org/pdp-1/restoration/)


---

# S009 — Poemfields

## Public

**Coordinates:** Stan VanDerBeek and Ken Knowlton; Bell Labs; 1966–71.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Words become animated graphic material through programmed and optical operations.

**Source leads (not all inspected):** [https://computerhistory.org/exhibits/technology-art/](https://computerhistory.org/exhibits/technology-art/)

**CHECKED — source account (pass 1):** The Computer History Museum records the Bell Labs collaboration beginning in spring 1966; Poemfield No. 2 has a 6:36 original and music by Paul Motian. [https://computerhistory.org/exhibits/technology-art/](https://computerhistory.org/exhibits/technology-art/)

## Operational

**NOT RETRIEVED — operational record targets:** BEFLIX cards/listings, IBM 7090, SC-4020 output, 16mm prints, optical color passes

**CHECKED — source account (pass 1):** BEFLIX on an IBM 7090 produced imagery via an SC-4020 microfilm plotter. Optical processing later added color and motion. [https://computerhistory.org/exhibits/technology-art/](https://computerhistory.org/exhibits/technology-art/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate differences between programmed black-and-white footage and finished colored prints; recover music contributors.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The batch process withheld full visual feedback until completion. The account does not provide the complete program cards or optical edit log. [https://computerhistory.org/exhibits/technology-art/](https://computerhistory.org/exhibits/technology-art/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Bell Labs computing allocations, optical printer, film stock, MIT residency.

**CHECKED — source account (pass 1):** Bell Labs facilities and a later MIT Center for Advanced Visual Studies residency are part of the documented production situation. [https://computerhistory.org/exhibits/technology-art/](https://computerhistory.org/exhibits/technology-art/)

## Historical

**NOT RETRIEVED — chronological record targets:** Poemfield Nos. 2 and 7, exhibition catalogues and artist archive.

**CHECKED — source account (pass 1):** Poemfield No. 7 (1967–68) credits music by John Cage; the film contains an antiwar text ending. [https://computerhistory.org/exhibits/technology-art/](https://computerhistory.org/exhibits/technology-art/)


---

# S010 — Aspen Movie Map

## Public

**Coordinates:** MIT Architecture Machine Group; Aspen, Colorado; 1978–80.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Street footage is indexed against a navigable spatial arrangement.

**Source leads (not all inspected):** [https://www-prod.media.mit.edu/articles/aspen-movie-map/](https://www-prod.media.mit.edu/articles/aspen-movie-map/)

**CHECKED — source account (pass 2):** David Young's 2010 MIT account describes a navigable tour of Aspen. [https://www.media.mit.edu/articles/aspen-movie-map/](https://www.media.mit.edu/articles/aspen-movie-map/)

## Operational

**NOT RETRIEVED — operational record targets:** LaserDisc sequences, map index, interface, route capture and seasonal footage

**CHECKED — source account (pass 2):** Laserdisc playback was changed from linear access to user-directed random access; users could navigate streets, enter selected buildings and switch seasons. [https://www.media.mit.edu/articles/aspen-movie-map/](https://www.media.mit.edu/articles/aspen-movie-map/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate streets excluded, discontinuities at turns and labor involved in filming.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The account is retrospective, and the phrase selected buildings marks the boundary of the traversable world. Full route and shot index not retrieved. [https://www.media.mit.edu/articles/aspen-movie-map/](https://www.media.mit.edu/articles/aspen-movie-map/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Vehicle-mounted cameras, discs, street access and laboratory funding.

**CHECKED — source account (pass 2):** MIT Architecture Machine Group under Andrew Lippman; modified laserdisc equipment. [https://www.media.mit.edu/articles/aspen-movie-map/](https://www.media.mit.edu/articles/aspen-movie-map/)

## Historical

**NOT RETRIEVED — chronological record targets:** Project reports, filmed demo, seasonal updates and reuse.

**CHECKED — source account (pass 2):** Young names Michael Naimark, Peter Clay and Bob Mohl; a prior MIT hallway movie-map prototype used a camera on a cart. [https://www.media.mit.edu/articles/aspen-movie-map/](https://www.media.mit.edu/articles/aspen-movie-map/)


---

# S011 — AARON

## Public

**Coordinates:** Harold Cohen; Stanford Artificial Intelligence Laboratory; 1973–75.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A rule-based program produces drawings from an evolving knowledge base.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Whitney's 2024 exhibition traces early AARON to Cohen's UC San Diego work in the late 1960s and Stanford AI Lab 1973–75. [https://whitney.org/exhibitions/harold-cohen-aaron/art](https://whitney.org/exhibitions/harold-cohen-aaron/art)

**CHECKED — source account (pass 2):** Whitney audio-guide transcript includes archivist Tom Machnik and curator Christiane Paul. [https://whitney.org/guides/107?language=en&open=true&stop=14415](https://whitney.org/guides/107?language=en&open=true&stop=14415)

## Operational

**NOT RETRIEVED — operational record targets:** Early code, drawings, plotter output, manual coloring records

**CHECKED — source account (pass 2):** Formal drawing rules, random events and internal composition feedback organize line and shape; long-term memory contains encoded object knowledge. [https://whitney.org/exhibitions/harold-cohen-aaron/art](https://whitney.org/exhibitions/harold-cohen-aaron/art)

**CHECKED — source account (pass 2):** Machnik recalls Cohen using punched cards and a typewriter interface without a screen. [https://whitney.org/guides/107?language=en&open=true&stop=14415](https://whitney.org/guides/107?language=en&open=true&stop=14415)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Separate program-generated marks from later human color choices; recover rule revisions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The 2024 plotters are modern reconstructions, not original machines. Early code was reconstructed from notebooks in Python; source and reconstructed implementation must be compared. [https://whitney.org/exhibitions/harold-cohen-aaron/art](https://whitney.org/exhibitions/harold-cohen-aaron/art)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Machnik describes restricted access: Cohen worked late at night to obtain university computing time. The testimony is retrospective. [https://whitney.org/guides/107?language=en&open=true&stop=14415](https://whitney.org/guides/107?language=en&open=true&stop=14415)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Stanford computing and drawing hardware, exhibition commissioning.

**CHECKED — source account (pass 2):** Object 2023.151: Amsterdam Suite, colored pencil on lithograph, 55.9 × 73 cm. Bantam Tools made exhibition plotters. [https://whitney.org/exhibitions/harold-cohen-aaron/art](https://whitney.org/exhibitions/harold-cohen-aaron/art)

**CHECKED — source account (pass 2):** University machine access, physical cards and later plotters. [https://whitney.org/guides/107?language=en&open=true&stop=14415](https://whitney.org/guides/107?language=en&open=true&stop=14415)

## Historical

**NOT RETRIEVED — chronological record targets:** Cohen's writings, successive program versions and museum objects.

**CHECKED — source account (pass 2):** Early drawings were exhibited in 1972 at LACMA; later software phases include figuration and flora. [https://whitney.org/exhibitions/harold-cohen-aaron/art](https://whitney.org/exhibitions/harold-cohen-aaron/art)

**CHECKED — source account (pass 2):** The transcript distinguishes early software and later figurative production. [https://whitney.org/guides/107?language=en&open=true&stop=14415](https://whitney.org/guides/107?language=en&open=true&stop=14415)


---

# S012 — Cybernetic Serendipity

## Public

**Coordinates:** Jasia Reichardt; ICA London; 1968.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Computer art, music, poetry and cybernetic machines share an exhibition.

**Source leads (not all inspected):** [https://www.colloquyofmobiles.com/history](https://www.colloquyofmobiles.com/history)

**CHECKED — source account (pass 1):** The reconstruction project identifies Jasia Reichardt as curator of the 1968 ICA exhibition. [https://www.colloquyofmobiles.com/history](https://www.colloquyofmobiles.com/history)

## Operational

**NOT RETRIEVED — operational record targets:** 1968 catalogue, installation plans, exhibitor correspondence, visitor accounts

**CHECKED — source account (pass 1):** Its historical description lists generated graphics, animation, music and poetry; interactive devices; and demonstrations of computing. [https://www.colloquyofmobiles.com/history](https://www.colloquyofmobiles.com/history)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare selected works with proposed/rejected works; identify restorations and institutional framing.

## Environmental

**NOT RETRIEVED — material and institutional record targets:** ICA galleries, equipment sponsorship, maintenance and tour logistics.

## Historical

**NOT RETRIEVED — chronological record targets:** London exhibition and subsequent US exhibition records.

**CHECKED — source account (pass 1):** Parts of the exhibition subsequently toured to Washington, D.C., and San Francisco. [https://www.colloquyofmobiles.com/history](https://www.colloquyofmobiles.com/history)


---

# S013 — The Colloquy of Mobiles

## Public

**Coordinates:** Gordon Pask and Yolanda Sonnabend; London; 1968.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Suspended figures interact through light and sound and admit spectator interference.

**Source leads (not all inspected):** [https://www.colloquyofmobiles.com/history](https://www.colloquyofmobiles.com/history)

**CHECKED — source account (pass 1):** The historical account identifies the 1968 installation as an interactive system of moving sculptural figures using light and sound. [https://www.colloquyofmobiles.com/history](https://www.colloquyofmobiles.com/history)

## Operational

**NOT RETRIEVED — operational record targets:** Original schematics, mobile geometry, control circuits, interaction recordings, 2018 reconstruction

**CHECKED — source account (pass 1):** The public could enter the interaction space. The account does not provide complete original control circuitry. [https://www.colloquyofmobiles.com/history](https://www.colloquyofmobiles.com/history)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Identify undocumented control choices and differences between reconstruction and original.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The reconstructed apparatus must not be used as evidence of every 1968 implementation choice without comparison to original records. [https://www.colloquyofmobiles.com/](https://www.colloquyofmobiles.com/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** ICA ceiling, gallery light, sound, motors, visitor flashlights.

## Historical

**NOT RETRIEVED — chronological record targets:** 1968 exhibition, Detroit reconstruction and ZKM accession.

**CHECKED — source account (pass 1):** The reconstruction project dates its own development to 2018, records a 2020 Centre Pompidou presentation and a ZKM permanent collection placement from 2021. [https://www.colloquyofmobiles.com/](https://www.colloquyofmobiles.com/)


---

# S014 — Hummingbird

## Public

**Coordinates:** Charles Csuri and James Shaffer; Ohio State University; 1967.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** A digitized drawing is geometrically transformed into animation.

**Source leads (not all inspected):** [https://computerhistory.org/exhibits/technology-art/](https://computerhistory.org/exhibits/technology-art/)

**CHECKED — source account (pass 1):** The museum records Hummingbird (1967) as a silent film, original length 10:05; its online exhibit shows an excerpt. [https://computerhistory.org/exhibits/technology-art/](https://computerhistory.org/exhibits/technology-art/)

## Operational

**NOT RETRIEVED — operational record targets:** FORTRAN program, IBM 7094, CalComp 835 microfilm output and film

**CHECKED — source account (pass 1):** Csuri used FORTRAN, the IBM 7094 and a CalComp 835 microfilm plotter to transform a digitized hand drawing. [https://computerhistory.org/exhibits/technology-art/](https://computerhistory.org/exhibits/technology-art/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate drawing-to-coordinate conversion and attribution of programming labor.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The online excerpt and full original are not interchangeable evidence; original source listings and complete credits remain to be located. [https://computerhistory.org/exhibits/technology-art/](https://computerhistory.org/exhibits/technology-art/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Ohio State mainframe time, plotter and film development.

## Historical

**NOT RETRIEVED — chronological record targets:** 1967 film, later exhibitions and surviving transfers.


---

# S015 — Musicolour

## Public

**Coordinates:** Gordon Pask; Britain; 1953 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A musical performance drives a visual system whose responsiveness can change.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Secondary historical record dates Musicolour 1953–57 and names Gordon Pask and Robin McKinnon-Wood. [https://www.historyofinformation.com/detail.php?entryid=2377](https://www.historyofinformation.com/detail.php?entryid=2377)

## Operational

**NOT RETRIEVED — operational record targets:** Circuit diagrams, sensor channels, lamp apparatus and performance notes

**CHECKED — source account (pass 2):** A portable analog apparatus drives lights from a musician's performance; its behavior adapts rather than applying a fixed mapping. [https://www.historyofinformation.com/detail.php?entryid=2377](https://www.historyofinformation.com/detail.php?entryid=2377)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate evidence for adaptation rather than retrospective accounts of it; identify performer responses.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The page says Pask's 1968 essay was not printed in the exhibition catalogue; it identifies the 1971 publication, pp.76–99. Original wiring and musician accounts not retrieved. [https://www.historyofinformation.com/detail.php?entryid=2377](https://www.historyofinformation.com/detail.php?entryid=2377)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Venues, electronics, sound pickup and electrical maintenance.

**CHECKED — source account (pass 2):** A touring theater rig; flyer for Boltons Theatre Club, South Kensington, January 1954. [https://www.historyofinformation.com/detail.php?entryid=2377](https://www.historyofinformation.com/detail.php?entryid=2377)

## Historical

**NOT RETRIEVED — chronological record targets:** Early Musicolour versions and Pask's published accounts.

**CHECKED — source account (pass 2):** Bibliographic trail to A Comment, a Case History and a Plan, 1968, and Reichardt's Cybernetics: Art and Ideas, 1971. [https://www.historyofinformation.com/detail.php?entryid=2377](https://www.historyofinformation.com/detail.php?entryid=2377)


---

# S016 — Generative Art I

## Public

**Coordinates:** Frieder Nake; Toronto; 1968–69.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A graphics program becomes a site for procedural image production.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Nake recalls creating Generative Art I in Toronto in 1968–69 in an interview with Bettina Munk. [https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/](https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/)

## Operational

**NOT RETRIEVED — operational record targets:** Program listings, plotter sheets, exhibition documents

**CHECKED — source account (pass 2):** He calls it a comprehensive program, but the interview does not reproduce its complete listing. [https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/](https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate the relation between the specific program and Nake's later critique of computer art.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** His own retrospective account links the program to doubts and three later critical texts; he withdrew from art until around 1984 while continuing computer science and political work. [https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/](https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** University computing facilities, paper output, art market and access.

**CHECKED — source account (pass 2):** Toronto and Vancouver; research in mathematical computer graphics and New Left activity. [https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/](https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/)

## Historical

**NOT RETRIEVED — chronological record targets:** Program dates, exhibition record, 1971 essay on computer art.

**CHECKED — source account (pass 2):** The texts are dated Statement (1970), There should be no computer art (1971), Technocratic Dadaists (1972). [https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/](https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/)


---

# S017 — Water Yam

## Public

**Coordinates:** George Brecht and George Maciunas; Fluxus Editions; 1963.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** A box of event scores permits different material realizations.

**Source leads (not all inspected):** [https://www.getty.edu/publications/scores/object-index/348/](https://www.getty.edu/publications/scores/object-index/348/)

**CHECKED — source account (pass 1):** Getty Research Institute identifies the 1963 box as Jean Brown Papers 890164, box 127, with 91 scores in this deluxe copy. [https://www.getty.edu/publications/scores/object-index/348/](https://www.getty.edu/publications/scores/object-index/348/)

## Operational

**NOT RETRIEVED — operational record targets:** Getty copy 890164 box 127, 91 cards, box label, correspondence

**CHECKED — source account (pass 1):** Brecht and Maciunas assembled loose cards of different dimensions and colors in a labeled wooden container. [https://www.getty.edu/publications/scores/object-index/348/](https://www.getty.edu/publications/scores/object-index/348/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Copies vary in card count and containers; locate unrealized subscription plan.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** Getty documents variability in number of cards and container material across copies, as well as correspondence considering a subscription edition. Do not normalize those differences into one standard object. [https://www.getty.edu/publications/scores/object-index/348/](https://www.getty.edu/publications/scores/object-index/348/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Card stock, hand assembly, distribution and ownership.

## Historical

**NOT RETRIEVED — chronological record targets:** 1963 edition, surviving copies and Getty catalog.


---

# S018 — Digital Water Yam

## Public

**Coordinates:** Getty Research Institute; 2025.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** The cards become searchable and randomly regroupable in a digital edition.

**Source leads (not all inspected):** [https://www.getty.edu/publications/scores/object-index/349/](https://www.getty.edu/publications/scores/object-index/349/)

**CHECKED — source account (pass 1):** The 2025 Scores Project digital feature makes the 91 cards of the deluxe copy browsable. [https://www.getty.edu/publications/scores/object-index/349/](https://www.getty.edu/publications/scores/object-index/349/)

## Operational

**NOT RETRIEVED — operational record targets:** Keyword index, two-sided card images, curated groupings and interface

**CHECKED — source account (pass 1):** The interface supports random groupings, curated keyword sets, selected annotations and both sides of relevant cards. [https://www.getty.edu/publications/scores/object-index/349/](https://www.getty.edu/publications/scores/object-index/349/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare the online set with the physical deluxe copy; identify editorial keyword additions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** Keywords and commentary are editorial additions rather than markings necessarily present on the 1963 objects. The edition covers a specific copy, not every surviving Water Yam. [https://www.getty.edu/publications/scores/object-index/349/](https://www.getty.edu/publications/scores/object-index/349/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Digitization, rights, browser interface and metadata maintenance.

## Historical

**NOT RETRIEVED — chronological record targets:** 2025 Scores Project and 1963 source object.


---

# S019 — UPIC

## Public

**Coordinates:** Iannis Xenakis; CEMAMu; Paris; 1977.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Drawn lines can control synthesized sound.

**Source leads (not all inspected):** [https://www.iannis-xenakis.org/en/dictionary-upic/](https://www.iannis-xenakis.org/en/dictionary-upic/)

**CHECKED — source account (pass 2):** Agostino Di Scipio's 2023 entry expands UPIC as Unité Polyagogique Informatique du CEMAMu. [https://www.iannis-xenakis.org/en/dictionary-upic/](https://www.iannis-xenakis.org/en/dictionary-upic/)

## Operational

**NOT RETRIEVED — operational record targets:** Digitizer, graphic score pages, oscillator mapping and sound output

**CHECKED — source account (pass 2):** A CAD-like tablet, software interface, dedicated processor and digital-to-analogue converter translate drawings into sound. [https://www.iannis-xenakis.org/en/dictionary-upic/](https://www.iannis-xenakis.org/en/dictionary-upic/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate scaling, timbre mapping and performer choices that a drawing alone does not specify.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The entry contests a claim of absolute novelty, naming Grainger, Kendall and von Reichenbach's earlier graphic methods. [https://www.iannis-xenakis.org/en/dictionary-upic/](https://www.iannis-xenakis.org/en/dictionary-upic/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** CEMAMu electronics, drawing surface, speakers and maintenance.

**CHECKED — source account (pass 2):** CEMAMu, electronic drawing surface and dedicated synthesis hardware. [https://www.iannis-xenakis.org/en/dictionary-upic/](https://www.iannis-xenakis.org/en/dictionary-upic/)

## Historical

**NOT RETRIEVED — chronological record targets:** Early UPIC versions, manuals and musical works.

**CHECKED — source account (pass 2):** Development began in the mid-1970s; the account compares it with Xenakis's earlier stochastic synthesis. [https://www.iannis-xenakis.org/en/dictionary-upic/](https://www.iannis-xenakis.org/en/dictionary-upic/)


---

# S020 — Synchromy

## Public

**Coordinates:** Norman McLaren; NFB Montreal; 1971.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Related sound cards are photographed onto image and optical soundtrack.

**Source leads (not all inspected):** [https://collection.nfb.ca/film/synchromy](https://collection.nfb.ca/film/synchromy)

**CHECKED — source account (pass 1):** The NFB record lists Norman McLaren as director, producer, visual artist and composer, 1971; duration 7 minutes 27 seconds. [https://collection.nfb.ca/film/synchromy](https://collection.nfb.ca/film/synchromy)

## Operational

**NOT RETRIEVED — operational record targets:** Sound cards, film strip, optical printing and soundtrack

**CHECKED — source account (pass 1):** Sound-card patterns were photographed onto image and optical sound tracks. The NFB describes this as an experiment in synchronization. [https://collection.nfb.ca/film/synchromy](https://collection.nfb.ca/film/synchromy)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Separate direct graphic synchronization from optical effects and rerecording credits.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** Ron Moore is credited for optical effects; the page also lists rerecording. The source does not specify how every individual sound card was processed. [https://collection.nfb.ca/film/synchromy](https://collection.nfb.ca/film/synchromy)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** NFB film lab, projection speed and optical playback.

**CHECKED — source account (pass 1):** The process depended on film and optical sound reproduction; access to physical cards and lab records is not established here. [https://collection.nfb.ca/film/synchromy](https://collection.nfb.ca/film/synchromy)

## Historical

**NOT RETRIEVED — chronological record targets:** 1971 film, NFB catalog, awards and transfer records.

**CHECKED — source account (pass 1):** The catalog lists the French version Synchromie and festival awards. Preserve print/transfer identity when comparing synchronization. [https://collection.nfb.ca/film/synchromy](https://collection.nfb.ca/film/synchromy)


---

# S021 — Derivadas de uma Imagem

## Public

**Coordinates:** Waldemar Cordeiro and Giorgio Moscati; São Paulo; 1969.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Photographic imagery is encoded, processed and printed through characters.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Museum Data Service record E.202-2018 catalogs a 1971 print after the 1969 original. [https://museumdata.uk/object-search/object/?pid=dde1a170-8fe0-39f7-9ab1-9f21a2489a06](https://museumdata.uk/object-search/object/?pid=dde1a170-8fe0-39f7-9ab1-9f21a2489a06)

**CHECKED — source account (pass 2):** Museo Reina Sofía records Transformação em Grau 1, 1969, edition 31/300, DO04009. [https://www.museoreinasofia.es/colecciones/obra/derivadas-de-uma-imagem-transformacao-em-grau-1-derivadas-de-una-imagen/](https://www.museoreinasofia.es/colecciones/obra/derivadas-de-uma-imagem-transformacao-em-grau-1-derivadas-de-una-imagen/)

## Operational

**NOT RETRIEVED — operational record targets:** Source photograph, sampling/derivative algorithm, printout

**CHECKED — source account (pass 2):** A romantic couple is rendered through symbols that create tonal variation; lithograph after computer-generated impact print. [https://museumdata.uk/object-search/object/?pid=dde1a170-8fe0-39f7-9ab1-9f21a2489a06](https://museumdata.uk/object-search/object/?pid=dde1a170-8fe0-39f7-9ab1-9f21a2489a06)

**CHECKED — source account (pass 2):** Offset printing on card. [https://www.museoreinasofia.es/colecciones/obra/derivadas-de-uma-imagem-transformacao-em-grau-1-derivadas-de-una-imagen/](https://www.museoreinasofia.es/colecciones/obra/derivadas-de-uma-imagem-transformacao-em-grau-1-derivadas-de-una-imagen/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate losses during sampling and distinctions between photographic source and typographic result.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Pencil inscription identifies Cordeiro and Moscati and offset 1971; production note distinguishes original computation from a later printed object. Original image and code remain unexamined. [https://museumdata.uk/object-search/object/?pid=dde1a170-8fe0-39f7-9ab1-9f21a2489a06](https://museumdata.uk/object-search/object/?pid=dde1a170-8fe0-39f7-9ab1-9f21a2489a06)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Catalog attribution and edition refer to this particular print; relationship to other degrees and the 1971 inscription remains open. [https://www.museoreinasofia.es/colecciones/obra/derivadas-de-uma-imagem-transformacao-em-grau-1-derivadas-de-una-imagen/](https://www.museoreinasofia.es/colecciones/obra/derivadas-de-uma-imagem-transformacao-em-grau-1-derivadas-de-una-imagen/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** University mainframe, printer, access and exhibition context.

**CHECKED — source account (pass 2):** Paper and ink; record names the 360/44 mainframe (catalog spells IBM as IMB). [https://museumdata.uk/object-search/object/?pid=dde1a170-8fe0-39f7-9ab1-9f21a2489a06](https://museumdata.uk/object-search/object/?pid=dde1a170-8fe0-39f7-9ab1-9f21a2489a06)

**CHECKED — source account (pass 2):** Image 36.3 × 24.6 cm; support 61.3 × 44.6 cm. [https://www.museoreinasofia.es/colecciones/obra/derivadas-de-uma-imagem-transformacao-em-grau-1-derivadas-de-una-imagen/](https://www.museoreinasofia.es/colecciones/obra/derivadas-de-uma-imagem-transformacao-em-grau-1-derivadas-de-una-imagen/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1969 series, artist writings and Brazilian museum collections.

**CHECKED — source account (pass 2):** Reproduction 2018LG5967; the 1971 object must not be dated as the 1969 original. [https://museumdata.uk/object-search/object/?pid=dde1a170-8fe0-39f7-9ab1-9f21a2489a06](https://museumdata.uk/object-search/object/?pid=dde1a170-8fe0-39f7-9ab1-9f21a2489a06)

**CHECKED — source account (pass 2):** Long-term deposit in 2022; catalog date 1969 retained alongside other object's 1971 date. [https://www.museoreinasofia.es/colecciones/obra/derivadas-de-uma-imagem-transformacao-em-grau-1-derivadas-de-una-imagen/](https://www.museoreinasofia.es/colecciones/obra/derivadas-de-uma-imagem-transformacao-em-grau-1-derivadas-de-una-imagen/)


---

# S022 — Return to Square (a)

## Public

**Coordinates:** Computer Technique Group; IBM Scientific Data Centre Tokyo; 1968.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A geometric transformation produces a printed computational image.

**Source leads (not all inspected):** [https://collection.sciencemuseumgroup.org.uk/objects/co8656240/return-to-square-a-by-the-computer-technique-group](https://collection.sciencemuseumgroup.org.uk/objects/co8656240/return-to-square-a-by-the-computer-technique-group)

**CHECKED — source account (pass 2):** Science Museum catalog describes Return to Square (a), a 1968 lithograph made in Japan and published in London. [https://collection.sciencemuseumgroup.org.uk/objects/co8656240/return-to-square-a-by-the-computer-technique-group](https://collection.sciencemuseumgroup.org.uk/objects/co8656240/return-to-square-a-by-the-computer-technique-group)

## Operational

**NOT RETRIEVED — operational record targets:** Program, print, sequence of transformations, museum object

**CHECKED — source account (pass 2):** Masao Komura conceived the work; Kunio Yamanaka programmed the IBM Scientific Data Centre plotter drawing. Concentric outlines transform a square into a profile. [https://collection.sciencemuseumgroup.org.uk/objects/co8656240/return-to-square-a-by-the-computer-technique-group](https://collection.sciencemuseumgroup.org.uk/objects/co8656240/return-to-square-a-by-the-computer-technique-group)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover intermediate stages and IBM staff contributions; distinguish edition dates.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The accession is a lithographic reproduction rather than the original plotter output. Program and transformation timings not retrieved. [https://collection.sciencemuseumgroup.org.uk/objects/co8656240/return-to-square-a-by-the-computer-technique-group](https://collection.sciencemuseumgroup.org.uk/objects/co8656240/return-to-square-a-by-the-computer-technique-group)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** IBM facilities, plotter/printer and exhibition infrastructure.

**CHECKED — source account (pass 2):** Motif Editions published a seven-print portfolio for visitors at the ICA and subsequent US tour. [https://collection.sciencemuseumgroup.org.uk/objects/co8656240/return-to-square-a-by-the-computer-technique-group](https://collection.sciencemuseumgroup.org.uk/objects/co8656240/return-to-square-a-by-the-computer-technique-group)

## Historical

**NOT RETRIEVED — chronological record targets:** CTG records and Science Museum accession.

**CHECKED — source account (pass 2):** Catalog quotes the 1968 Cybernetic Serendipity publication, p.75; it distinguishes related version (b). [https://collection.sciencemuseumgroup.org.uk/objects/co8656240/return-to-square-a-by-the-computer-technique-group](https://collection.sciencemuseumgroup.org.uk/objects/co8656240/return-to-square-a-by-the-computer-technique-group)


---

# S023 — Computer Movie No. 2

## Public

**Coordinates:** Computer Technique Group; Japan; 1969.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Programmed graphics are photographed and assembled as film.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** EAI lists CTG's 1969 film, eight minutes, black-and-white with sound. [https://www.eai.org/titles/computer-movie-no-2](https://www.eai.org/titles/computer-movie-no-2)

## Operational

**NOT RETRIEVED — operational record targets:** Computer output, frame capture apparatus, editing and print

**CHECKED — source account (pass 2):** Graphics programmed on an IBM computer were filmed from the screen using 16 mm and assembled into animation. [https://www.eai.org/titles/computer-movie-no-2](https://www.eai.org/titles/computer-movie-no-2)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate differences between programmed duration and edited film duration.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** EAI's current format is 16 mm film on video. Original screen timings, film negative and editing decisions not retrieved. [https://www.eai.org/titles/computer-movie-no-2](https://www.eai.org/titles/computer-movie-no-2)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Computing centre access, film camera and lab.

**CHECKED — source account (pass 2):** Japan IBM cooperation enabled access to large computer and plotter. [https://www.eai.org/titles/computer-movie-no-2](https://www.eai.org/titles/computer-movie-no-2)

## Historical

**NOT RETRIEVED — chronological record targets:** CTG exhibitions, surviving print and catalog records.

**CHECKED — source account (pass 2):** CTG formed December 1966, exhibited at ICA in 1968, disbanded November 1969; work later included in Vital Signals (2010). [https://www.eai.org/titles/computer-movie-no-2](https://www.eai.org/titles/computer-movie-no-2)


---

# S024 — M3x3

## Public

**Coordinates:** Analívia Cordeiro; Brazil; 1973.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Computer-assisted choreography is performed by human bodies and recorded.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Artist describes computer-dance investigations from 1973 to 1976. [https://www.analivia.com.br/computer-dance-3/](https://www.analivia.com.br/computer-dance-3/)

**CHECKED — source account (pass 2):** Museum record DO02629: M3X3, 1973, edition 2/8 plus two artist proofs. [https://www.museoreinasofia.es/en/collections/artwork/m3x3/](https://www.museoreinasofia.es/en/collections/artwork/m3x3/)

## Operational

**NOT RETRIEVED — operational record targets:** Movement notation, algorithm, rehearsal records, camera plan, video

**CHECKED — source account (pass 2):** FORTRAN IV generates instructions coordinating dancers and video team; M3X3 uses a 3×3 matrix and high-contrast images. [https://www.analivia.com.br/computer-dance-3/](https://www.analivia.com.br/computer-dance-3/)

**CHECKED — source account (pass 2):** Video, monochrome, sound; duration 9:54. Catalog describes notation and composition software Nota-Anna in the artist's practice. [https://www.museoreinasofia.es/en/collections/artwork/m3x3/](https://www.museoreinasofia.es/en/collections/artwork/m3x3/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate performer interpretation, missed movements and distinctions between score and recording.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Artist explicitly rejects the account of human dancers as animated puppets; interpretation combines predetermined and indeterminate elements. Rehearsal and original program remain unexamined. [https://www.analivia.com.br/computer-dance-3/](https://www.analivia.com.br/computer-dance-3/)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Do not attribute every later notation feature to the 1973 program without original documentation; Hammer Museum catalogs a private-collection copy at 9:50 (https://hammer.ucla.edu/radical-women/art/art/m-3x3). [https://www.museoreinasofia.es/en/collections/artwork/m3x3/](https://www.museoreinasofia.es/en/collections/artwork/m3x3/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Studio floor grid, camera, dancers and computing access.

**CHECKED — source account (pass 2):** Artist recalls VHS recorders unavailable in Brazil at the time. [https://www.analivia.com.br/computer-dance-3/](https://www.analivia.com.br/computer-dance-3/)

**CHECKED — source account (pass 2):** Long-term loan from foundation, entered 2016 following donation by Susana Leirner and Ricardo Steinbruch. [https://www.museoreinasofia.es/en/collections/artwork/m3x3/](https://www.museoreinasofia.es/en/collections/artwork/m3x3/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1973 production and later reconstructions.

**CHECKED — source account (pass 2):** Retrospective artist page identifies the work as an early Brazilian video-art experiment. [https://www.analivia.com.br/computer-dance-3/](https://www.analivia.com.br/computer-dance-3/)

**CHECKED — source account (pass 2):** Preserve the differing duration and edition records. [https://www.museoreinasofia.es/en/collections/artwork/m3x3/](https://www.museoreinasofia.es/en/collections/artwork/m3x3/)


---

# S025 — VIDEOPLACE

## Public

**Coordinates:** Myron Krueger; Wisconsin research period; 1974–75 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A participant's captured silhouette interacts with virtual forms.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** DAM documents development from 1974 into the late 1990s. [https://dam.org/museum/artists_ui/artists/krueger-myron/](https://dam.org/museum/artists_ui/artists/krueger-myron/)

## Operational

**NOT RETRIEVED — operational record targets:** Camera, silhouette segmentation, interactive routines and installation recordings

**CHECKED — source account (pass 2):** Two rooms project participants' silhouettes and allow interaction with virtual objects and remote participant images. [https://dam.org/museum/artists_ui/artists/krueger-myron/](https://dam.org/museum/artists_ui/artists/krueger-myron/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover latency, lighting conditions, false recognition and differences across variants.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Krueger judged earlier Glowflow only partly successful because visitors could not identify the cause of responses. Distinguish that retrospective diagnosis from measured interaction. [https://dam.org/museum/artists_ui/artists/krueger-myron/](https://dam.org/museum/artists_ui/artists/krueger-myron/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Projection room, cameras, computer and participant bodies.

**CHECKED — source account (pass 2):** Wisconsin research; two-room installation, sensing and projection; no headsets or gloves required in the described configuration. [https://dam.org/museum/artists_ui/artists/krueger-myron/](https://dam.org/museum/artists_ui/artists/krueger-myron/)

## Historical

**NOT RETRIEVED — chronological record targets:** Early installations and Artificial Reality documentation.

**CHECKED — source account (pass 2):** Glowflow 1969, Metaplay 1970 with artist-mediated drawings, Psychic Space 1971, Videoplace development 1974 onward. [https://dam.org/museum/artists_ui/artists/krueger-myron/](https://dam.org/museum/artists_ui/artists/krueger-myron/)


---

# S026 — Drip Music (Drip Event)

## Public

**Coordinates:** George Brecht; New York; 1959–62.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A written score can be realized in several physical arrangements.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Getty commentary identifies Drip Music, 1959–62, issued in Water Yam (1963). [https://www.getty.edu/publications/scores/06/commentary/](https://www.getty.edu/publications/scores/06/commentary/)

## Operational

**NOT RETRIEVED — operational record targets:** Score variants, performance photographs, vessels and event programs

**CHECKED — source account (pass 2):** Performance variants include Brecht's modest floor-level action at Rutgers in spring 1963 and a later dripping faucet sculpture. [https://www.getty.edu/publications/scores/06/commentary/](https://www.getty.edu/publications/scores/06/commentary/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate who determined timing, liquid and apparatus; compare score editions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Commentary contrasts Brecht's permissive realizations with Cage's preferences for particular performers; actual restrictions on performance need separate evidence. Artist examples are not the only authorized realization. [https://www.getty.edu/publications/scores/06/commentary/](https://www.getty.edu/publications/scores/06/commentary/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Performance venues, water, containers and performer availability.

**CHECKED — source account (pass 2):** Fluxus scores, performance spaces and domestic/garden objects. [https://www.getty.edu/publications/scores/06/commentary/](https://www.getty.edu/publications/scores/06/commentary/)

## Historical

**NOT RETRIEVED — chronological record targets:** Fluxus performances, Water Yam inclusion and later restagings.

**CHECKED — source account (pass 2):** Getty notes a simplified second score and later reconsiderations; preserve score variants and dates separately. [https://www.getty.edu/publications/scores/06/commentary/](https://www.getty.edu/publications/scores/06/commentary/)


---

# S027 — The Elastic Charles

## Public

**Coordinates:** Glorianna Davenport; MIT Media Lab; 1988–89.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** River documentary clips become linkable and editable hypermedia.

**Source leads (not all inspected):** [https://docubase.mit.edu/project/elastic-charles/](https://docubase.mit.edu/project/elastic-charles/)

**CHECKED — source account (pass 1):** MIT Docubase dates the project to 1989 and attributes it to Glorianna Davenport with a named Workshop in Elastic Movie Time team. [https://docubase.mit.edu/project/elastic-charles/](https://docubase.mit.edu/project/elastic-charles/)

## Operational

**NOT RETRIEVED — operational record targets:** HyperCard/Laserdisk materials, clip links, interface, workshop accounts

**CHECKED — source account (pass 1):** Users could link river clips, append text and graphics, and edit or add video. Hans Peter Brondmo is credited as designer. HyperCard, CD-ROM and LaserDisc appear in the technology record. [https://docubase.mit.edu/project/elastic-charles/](https://docubase.mit.edu/project/elastic-charles/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate distinctions between viewer edits and database authorship; recover missing software/media links.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The catalog distinguishes collaborative student development from the director attribution. It does not provide the complete original user-created link history. [https://docubase.mit.edu/project/elastic-charles/](https://docubase.mit.edu/project/elastic-charles/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** MIT workshop, Charles River locations, CD-ROM/Laserdisk equipment.

**CHECKED — source account (pass 1):** Produced at the MIT Media Lab Interactive Cinema Group; Boston’s Charles River supplies the documentary location. [https://docubase.mit.edu/project/elastic-charles/](https://docubase.mit.edu/project/elastic-charles/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1988 workshop, 1989 project and original Hypermedia Journal article.

**CHECKED — source account (pass 1):** The workshop began in 1988. The entry references the 1989 Creating and Viewing the Elastic Charles hypermedia journal account. [https://docubase.mit.edu/project/elastic-charles/](https://docubase.mit.edu/project/elastic-charles/)


---

# S028 — The Legible City

## Public

**Coordinates:** Jeffrey Shaw and Dirk Groeneveld; 1988–91.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Bicycling through streets formed from words creates variable reading sequences.

**Source leads (not all inspected):** [https://zkm.de/en/artworks/the-legible-city](https://zkm.de/en/artworks/the-legible-city)

**CHECKED — source account (pass 1):** ZKM identifies Jeffrey Shaw and Dirk Groeneveld, year 1988, with versions developed through 1991. [https://zkm.de/en/artworks/the-legible-city](https://zkm.de/en/artworks/the-legible-city)

## Operational

**NOT RETRIEVED — operational record targets:** Bicycle interface, maps, SGI/PC software, projection, text datasets

**CHECKED — source account (pass 1):** The mounted bicycle controls speed/direction; handlebars select among three cities; a small display supplies map orientation. The streets are composed of text whose dimensions/color refer to architecture. [https://zkm.de/en/artworks/the-legible-city](https://zkm.de/en/artworks/the-legible-city)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Identify differences between original hardware and later port; locate unreadable routes and text-selection choices.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The collection entry lists both SGI IRIX and PC Linux configurations, so software/hardware identity must be documented per version. Programming and hardware credits include Gideon May, Lothar Schmitt and Huib Nelissen. [https://zkm.de/en/artworks/the-legible-city](https://zkm.de/en/artworks/the-legible-city)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Gallery scale, pedalling, projector and orientation display.

**CHECKED — source account (pass 1):** The installation combines bicycle electronics, computer, TFT orientation monitor, projector and concave screen. [https://zkm.de/en/artworks/the-legible-city](https://zkm.de/en/artworks/the-legible-city)

## Historical

**NOT RETRIEVED — chronological record targets:** Manhattan, Amsterdam, Karlsruhe versions and ZKM accession.

**CHECKED — source account (pass 1):** The city versions cover Manhattan, Amsterdam and Karlsruhe. The ZKM record identifies its edition as Original (SGI / PC). [https://zkm.de/en/artworks/the-legible-city](https://zkm.de/en/artworks/the-legible-city)


---

# S029 — Very Nervous System

## Public

**Coordinates:** David Rokeby; Venice Biennale; 1986.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Bodily movement captured by cameras drives sound.

**Source leads (not all inspected):** [https://www.davidrokeby.com/vns.html](https://www.davidrokeby.com/vns.html)

**CHECKED — source account (pass 2):** SISEA archive records a 1986–90 work by David Rokeby, presented at Groningen's de Oosterpoort. [https://www.isea-symposium-archives.org/art-events/very-nervous-system-by-david-rokeby/](https://www.isea-symposium-archives.org/art-events/very-nervous-system-by-david-rokeby/)

**CHECKED — source account (pass 2):** Rokeby's first-person account appeared in Musicworks 46, spring 1990. [https://www.davidrokeby.com/harm.html](https://www.davidrokeby.com/harm.html)

## Operational

**NOT RETRIEVED — operational record targets:** Camera maps, motion processing, sound mapping and installation recordings

**CHECKED — source account (pass 2):** Artist statement specifies three low-resolution cameras arranged at triangle vertices, custom processor and software measuring bodily motion location, extent, intensity and continuity. [https://www.isea-symposium-archives.org/art-events/very-nervous-system-by-david-rokeby/](https://www.isea-symposium-archives.org/art-events/very-nervous-system-by-david-rokeby/)

**CHECKED — source account (pass 2):** One sound could be encountered by moving as if carrying a 40-pound weight. [https://www.davidrokeby.com/harm.html](https://www.davidrokeby.com/harm.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Separate perceived responsiveness from measured latency; recover performer and spectator accounts.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Archive medium and statement specify sensing, not recording participants' private mental states. Calibration and full code remain unretrieved. [https://www.isea-symposium-archives.org/art-events/very-nervous-system-by-david-rokeby/](https://www.isea-symposium-archives.org/art-events/very-nervous-system-by-david-rokeby/)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Artist distinguishes the relationship between sound and movement from either product alone; installation-level mappings are still unspecified. [https://www.davidrokeby.com/harm.html](https://www.davidrokeby.com/harm.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Lighting, acoustics, movement area and camera technology.

**CHECKED — source account (pass 2):** Cameras, processor, computer, synthesizers and sound system. [https://www.isea-symposium-archives.org/art-events/very-nervous-system-by-david-rokeby/](https://www.isea-symposium-archives.org/art-events/very-nervous-system-by-david-rokeby/)

**CHECKED — source account (pass 2):** Publication documents a series of installations, not a single fixed configuration. [https://www.davidrokeby.com/harm.html](https://www.davidrokeby.com/harm.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Early versions and artist technical notes.

**CHECKED — source account (pass 2):** Photograph is credited G. J. Talens; the displayed video label spans 1982–91, a wider range than the creation-year field. [https://www.isea-symposium-archives.org/art-events/very-nervous-system-by-david-rokeby/](https://www.isea-symposium-archives.org/art-events/very-nervous-system-by-david-rokeby/)

**CHECKED — source account (pass 2):** Retain 1990 account separately from SISEA installation record. [https://www.davidrokeby.com/harm.html](https://www.davidrokeby.com/harm.html)


---

# S030 — Oulipo meeting of December 11, 1981

## Public

**Coordinates:** Archives de l'Oulipo; 1981.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A meeting record locates algorithmic literature within Oulipo activity.

**Source leads (not all inspected):** [https://archives-oulipo.fr/document/t10010245-1981-12-cr](https://archives-oulipo.fr/document/t10010245-1981-12-cr)

**CHECKED — source account (pass 2):** Primary transcript, meeting 11 December 1981, pages 2–3; cote DM-5 (22), ARK btv1b10010245m. [https://archives-oulipo.fr/document/t10010245-1981-12-cr](https://archives-oulipo.fr/document/t10010245-1981-12-cr)

## Operational

**NOT RETRIEVED — operational record targets:** Meeting minutes t10010245, agenda, attachments and participant names

**CHECKED — source account (pass 2):** Attendance transcript lists Lescure, Roubaud, Braffort, Fournel and Métail; notes link Giordano Bruno, Mathews's algorithm, numerical prose and Calvino's Petite cosmogonie. [https://archives-oulipo.fr/document/t10010245-1981-12-cr](https://archives-oulipo.fr/document/t10010245-1981-12-cr)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate disagreement, absent participants, proposed projects and subsequent decisions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The minutes say five things remain to find for Calvino; attendance metadata omits Braffort although the transcript names him. The scan and full meeting attachments remain to compare. [https://archives-oulipo.fr/document/t10010245-1981-12-cr](https://archives-oulipo.fr/document/t10010245-1981-12-cr)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Meeting location, archive access and contemporary computing availability.

**CHECKED — source account (pass 2):** Meeting at Braffort's home; proposal names Paris, Avignon and Toulouse as network locations. [https://archives-oulipo.fr/document/t10010245-1981-12-cr](https://archives-oulipo.fr/document/t10010245-1981-12-cr)

## Historical

**NOT RETRIEVED — chronological record targets:** Prior/following minutes and ALAMO formation records.

**CHECKED — source account (pass 2):** The final page records creation of a computing network called Alamo alongside Larousse's computer dictionary. [https://archives-oulipo.fr/document/t10010245-1981-12-cr](https://archives-oulipo.fr/document/t10010245-1981-12-cr)


---

# S031 — ALAMO

## Public

**Coordinates:** Paul Braffort and Jacques Roubaud; France; 1981.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Mathematical and computer-assisted literature is organized as a distinct workshop.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** December 1981 Oulipo minutes record a network project called Alamo. [https://archives-oulipo.fr/document/t10010245-1981-12-cr](https://archives-oulipo.fr/document/t10010245-1981-12-cr)

**CHECKED — source account (pass 2):** Le Monde, March 25, 1985, describes ALAMO as bringing together writers and computer specialists. [https://www.lemonde.fr/archives/article/1985/03/25/queneau-l-explorateur_2743441_1819218.html](https://www.lemonde.fr/archives/article/1985/03/25/queneau-l-explorateur_2743441_1819218.html)

## Operational

**NOT RETRIEVED — operational record targets:** Founding documents, bibliographies, program listings and literary outputs

**CHECKED — source account (pass 2):** The three named cities are Paris, Avignon and Toulouse. [https://archives-oulipo.fr/document/t10010245-1981-12-cr](https://archives-oulipo.fr/document/t10010245-1981-12-cr)

**CHECKED — source account (pass 2):** Named members include Simone Balazard, Jean-Pierre Balpe, Marcel Bénabou, Mario Borrillo, Michel Bottin, Paul Braffort, Paul Fournel, Pierre Lusson and Jacques Roubaud. [https://www.lemonde.fr/archives/article/1985/03/25/queneau-l-explorateur_2743441_1819218.html](https://www.lemonde.fr/archives/article/1985/03/25/queneau-l-explorateur_2743441_1819218.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover divergent accounts of automation and authorship; locate abandoned programs.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The minutes record a proposal, not its subsequent operational deployment or exact constitution date. [https://archives-oulipo.fr/document/t10010245-1981-12-cr](https://archives-oulipo.fr/document/t10010245-1981-12-cr)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The article says founded in 1982, while the 1981 meeting minutes record the network proposal; stages may differ. Formation date requires reconciliation. [https://www.lemonde.fr/archives/article/1985/03/25/queneau-l-explorateur_2743441_1819218.html](https://www.lemonde.fr/archives/article/1985/03/25/queneau-l-explorateur_2743441_1819218.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** French computing institutions, workshops and publication channels.

**CHECKED — source account (pass 2):** Meeting transcript is preserved with cote DM-5 (22). [https://archives-oulipo.fr/document/t10010245-1981-12-cr](https://archives-oulipo.fr/document/t10010245-1981-12-cr)

**CHECKED — source account (pass 2):** The article names support from the culture ministry, Musée de la Villette and Centre Georges-Pompidou, enabling programs beyond microcomputer constraints. [https://www.lemonde.fr/archives/article/1985/03/25/queneau-l-explorateur_2743441_1819218.html](https://www.lemonde.fr/archives/article/1985/03/25/queneau-l-explorateur_2743441_1819218.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Oulipo affiliations, ALAMO meetings and later projects.

**CHECKED — source account (pass 2):** Founding correspondence, network software and institutional contracts not retrieved. [https://archives-oulipo.fr/document/t10010245-1981-12-cr](https://archives-oulipo.fr/document/t10010245-1981-12-cr)

**CHECKED — source account (pass 2):** A 1985 public account rather than a founding record. [https://www.lemonde.fr/archives/article/1985/03/25/queneau-l-explorateur_2743441_1819218.html](https://www.lemonde.fr/archives/article/1985/03/25/queneau-l-explorateur_2743441_1819218.html)


---

# S032 — AlayaRenderer

## Public

**Coordinates:** AlayaLab; April 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** RGB video becomes estimated G-buffers, which can condition new RGB video.

**Source leads (not all inspected):** [https://github.com/AlayaLab/AlayaRenderer](https://github.com/AlayaLab/AlayaRenderer)

**CHECKED — source account (pass 1):** The repository reports paper release April 3, 2026 and game-editing demo April 4. [https://github.com/AlayaLab/AlayaRenderer](https://github.com/AlayaLab/AlayaRenderer)

## Operational

**NOT RETRIEVED — operational record targets:** inverse_renderer submodule, game_editing, dataset metadata, model weights, comparison videos

**CHECKED — source account (pass 1):** Inverse model: a fine-tuned Cosmos-Transfer1-DiffusionRenderer predicts albedo, normal, depth, roughness and metallic passes. Forward model: Wan2.1 1.3B conditioned on G-buffers and text. [https://github.com/AlayaLab/AlayaRenderer](https://github.com/AlayaLab/AlayaRenderer)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare inverse estimates against native G-buffers; inspect domain transfer and reference-free VLM judging.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** Reported real-scene evaluation is reference-free VLM assessment, not ground-truth material recovery. RGB-derived maps should be distinguished from engine-exported maps. Separate environments are recommended because of version conflicts. [https://github.com/AlayaLab/AlayaRenderer](https://github.com/AlayaLab/AlayaRenderer)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Two source games, 720p/30fps dataset, GPU environments and licenses.

**CHECKED — source account (pass 1):** The authors report over four million 720p/30 fps synchronized frames and about 40 hours of gameplay from Cyberpunk 2077 and Black Myth: Wukong; six channels include RGB. [https://github.com/AlayaLab/AlayaRenderer](https://github.com/AlayaLab/AlayaRenderer)

## Historical

**NOT RETRIEVED — chronological record targets:** April 3 paper, April 4 online demo, subsequent commits.

**CHECKED — source account (pass 1):** Repository contains `inverse_renderer/` and `game_editing/` with distinct weights and upstream frameworks. Training-data and checkpoint terms require separate inspection. [https://github.com/AlayaLab/AlayaRenderer](https://github.com/AlayaLab/AlayaRenderer)


---

# S033 — Claude of Duty

## Public

**Coordinates:** Matt Shumer; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** A lead prompt organizes many coding agents into a browser-game production run.

**Source leads (not all inspected):** [https://github.com/mshumer/Claude-of-Duty](https://github.com/mshumer/Claude-of-Duty) · [https://somethingbig.ai/gauntlet-loop](https://somethingbig.ai/gauntlet-loop)

**CHECKED — source account (pass 1):** The repository describes a Three.js r180/WebGL2 browser shooter and reports approximately 55,000 lines across 11 subsystems. [https://github.com/mshumer/Claude-of-Duty](https://github.com/mshumer/Claude-of-Duty)

**CHECKED — source account (pass 1):** Matt Shumer dates his method article July 27, 2026. [https://somethingbig.ai/gauntlet-loop](https://somethingbig.ai/gauntlet-loop)

## Operational

**NOT RETRIEVED — operational record targets:** prompt.md, ARCHITECTURE.md, src, tools, package-lock.json, game captures

**CHECKED — source account (pass 1):** The published tree includes `prompt.md`, `ARCHITECTURE.md`, `src`, `tools`, and `package-lock.json`. It reports procedural generation of meshes, textures, animation and audio at loading time. [https://github.com/mshumer/Claude-of-Duty](https://github.com/mshumer/Claude-of-Duty)

**CHECKED — source account (pass 1):** A lead agent decomposes problems; separate critics inspect actual artifacts against a reference using fresh context. Builders repair identified gaps. [https://somethingbig.ai/gauntlet-loop](https://somethingbig.ai/gauntlet-loop)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare AAA-quality headline with author's account of stopping before matching the reference; locate absent agent logs.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The repository snapshot shows two commits. It does not thereby preserve the many individual agent iterations asserted in publicity. [https://github.com/mshumer/Claude-of-Duty](https://github.com/mshumer/Claude-of-Duty)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** Shumer explicitly says the project did not surpass Call of Duty and that he stopped the improving run. This qualifies the repository headline asserting comparable quality. Full critic prompts, contexts and resource totals remain unverified here. [https://somethingbig.ai/gauntlet-loop](https://somethingbig.ai/gauntlet-loop)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Claude Code, Three.js r180, WebGL2, inference budget and local runtime.

**CHECKED — source account (pass 1):** The stated sole runtime dependency is Three.js; the source is an executable artifact, but not a complete training or inference accounting. [https://github.com/mshumer/Claude-of-Duty](https://github.com/mshumer/Claude-of-Duty)

## Historical

**NOT RETRIEVED — chronological record targets:** Repository's two-commit snapshot, July 27 method account, derivative projects.

**CHECKED — source account (pass 1):** The article documents a reusable method and identifies examples from independent adopters; these are claims by the method’s author, not independent benchmark results. [https://somethingbig.ai/gauntlet-loop](https://somethingbig.ai/gauntlet-loop)


---

# S034 — Gauntlet Loop agent skill

## Public

**Coordinates:** duolahypercho/gauntlet-loop; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A production procedure is packaged as a reusable agent instruction.

**Source leads (not all inspected):** [https://github.com/duolahypercho/gauntlet-loop](https://github.com/duolahypercho/gauntlet-loop)

**CHECKED — source account (pass 2):** README calls it a GAME skill derived from Matt Shumer's prompt. [https://github.com/duolahypercho/gauntlet-loop/blob/main/README.md](https://github.com/duolahypercho/gauntlet-loop/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Skill definition, installation instructions, example run, version history

**CHECKED — source account (pass 2):** Three paragraphs are filled and invoked via Claude Code slash commands or Codex skill commands; installation links the same skill into both systems. [https://github.com/duolahypercho/gauntlet-loop/blob/main/README.md](https://github.com/duolahypercho/gauntlet-loop/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate changes to the original method and evidence of actual independent review.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** It explicitly disclaims a harness, state machine or helper scripts. A text instruction is not evidence of an independently enforced evaluation regime. [https://github.com/duolahypercho/gauntlet-loop/blob/main/README.md](https://github.com/duolahypercho/gauntlet-loop/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Agent harness, context isolation, tool access and resource limits.

**CHECKED — source account (pass 2):** Requires compatible Claude Code or Codex installation; actual agent cost and run logs not inspected. [https://github.com/duolahypercho/gauntlet-loop/blob/main/README.md](https://github.com/duolahypercho/gauntlet-loop/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Original Gauntlet article, fork/release dates and skill revisions.

**CHECKED — source account (pass 2):** Credits the 152-word Claude-of-Duty prompt. Git blob SHA b8c825acddab1c2fa27b79426eae13606eeb2a34 identifies the fetched README (blob, not commit). [https://github.com/duolahypercho/gauntlet-loop/blob/main/README.md](https://github.com/duolahypercho/gauntlet-loop/blob/main/README.md)


---

# S035 — RoboNuggets Gauntlet Loop

## Public

**Coordinates:** Yizrael/robonuggets-gauntlet-loop; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Fresh-context critic and builder roles are made reusable.

**Source leads (not all inspected):** [https://github.com/Yizrael/robonuggets-gauntlet-loop](https://github.com/Yizrael/robonuggets-gauntlet-loop)

**CHECKED — source account (pass 2):** README describes a skill that converts an arbitrary goal into a short prompt. [https://github.com/Yizrael/robonuggets-gauntlet-loop/blob/main/README.md](https://github.com/Yizrael/robonuggets-gauntlet-loop/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Skill files, critique schema, examples and stopping logic

**CHECKED — source account (pass 2):** Agent offers two or three named quality references; user selects one; generated prompt is pasted into a fresh context to organize builder/critic pairs. [https://github.com/Yizrael/robonuggets-gauntlet-loop/blob/main/README.md](https://github.com/Yizrael/robonuggets-gauntlet-loop/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Inspect whether claims of independence are supported by actual context separation and artifacts.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The originating skill stops after producing the prompt; it does not itself execute the promised downstream loop. Claims of blind evaluation require separate logs. [https://github.com/Yizrael/robonuggets-gauntlet-loop/blob/main/README.md](https://github.com/Yizrael/robonuggets-gauntlet-loop/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Agent environment, model access, budget and permissions.

**CHECKED — source account (pass 2):** Claude project skill directory; separate invocation session. Costs not supplied in inspected excerpt. [https://github.com/Yizrael/robonuggets-gauntlet-loop/blob/main/README.md](https://github.com/Yizrael/robonuggets-gauntlet-loop/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Original method and adaptation commits.

**CHECKED — source account (pass 2):** Credits Matt Shumer; fetched README blob 35aec3392eaf04591ca1c7c6c2e6e35322a944ae. [https://github.com/Yizrael/robonuggets-gauntlet-loop/blob/main/README.md](https://github.com/Yizrael/robonuggets-gauntlet-loop/blob/main/README.md)


---

# S036 — VideoRAG and LongerVideos

## Public

**Coordinates:** HKUDS; 2025–26.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Long audiovisual collections are indexed for graph-based retrieval and questioning.

**Source leads (not all inspected):** [https://github.com/HKUDS/VideoRAG](https://github.com/HKUDS/VideoRAG)

**CHECKED — source account (pass 1):** The repository is labeled KDD 2026 and links arXiv:2502.01549. [https://github.com/HKUDS/VideoRAG](https://github.com/HKUDS/VideoRAG)

## Operational

**NOT RETRIEVED — operational record targets:** VideoRAG-algorithm, Vimo-desktop, index records, benchmark and answer traces

**CHECKED — source account (pass 1):** `VideoRAG-algorithm` and `Vimo-desktop` are separated. Graph indexing, hierarchical visual encoding and retrieval select relevant material for answers. [https://github.com/HKUDS/VideoRAG](https://github.com/HKUDS/VideoRAG)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare cross-video retrieval claims with source timestamps and missed relevant clips.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The README reports evaluation on 160+ videos and 134+ hours; it does not establish that every answer is supported by an identifiable source interval. Desktop app availability is described as forthcoming in the inspected README. [https://github.com/HKUDS/VideoRAG](https://github.com/HKUDS/VideoRAG)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** RTX 3090 claim, preprocessing, storage, API/backend and rights.

**CHECKED — source account (pass 1):** It claims operation on a single RTX 3090 (24 GB); desktop source setup includes a Python backend and Electron frontend. [https://github.com/HKUDS/VideoRAG](https://github.com/HKUDS/VideoRAG)

## Historical

**NOT RETRIEVED — chronological record targets:** 2025 preprint, KDD 2026 repo label, desktop release history.

**CHECKED — source account (pass 1):** Preserve algorithm and application revisions separately, together with benchmark and query results. [https://github.com/HKUDS/VideoRAG](https://github.com/HKUDS/VideoRAG)


---

# S037 — SAM 3 Agent notebook

## Public

**Coordinates:** Meta Superintelligence Labs; 2025–26.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** An MLLM uses segmentation tools to address objects from complex language.

**Source leads (not all inspected):** [https://github.com/facebookresearch/sam3](https://github.com/facebookresearch/sam3)

**CHECKED — source account (pass 1):** SAM 3 is described as a text/visual-prompt segmentation foundation model. [https://github.com/facebookresearch/sam3/blob/main/README.md](https://github.com/facebookresearch/sam3/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** examples/sam3_agent.ipynb, prompt/tool calls and masks

**CHECKED — source account (pass 1):** `examples/sam3_agent.ipynb` is identified as a demonstration of complex text-driven image segmentation; exact observed prompts and outputs remain to be retrieved. [https://github.com/facebookresearch/sam3/blob/main/README.md](https://github.com/facebookresearch/sam3/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Identify cases where the language model chooses the wrong region or concept; preserve tool errors.

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU, checkpoint access, image rights and notebook dependencies.

**CHECKED — source account (pass 1):** The repository specifies Python 3.12+, PyTorch 2.7+, and CUDA 12.6+. [https://github.com/facebookresearch/sam3/blob/main/README.md](https://github.com/facebookresearch/sam3/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** SAM 2 predecessor, SAM 3 release and 3.1 changes.

**CHECKED — source account (pass 1):** A March 27, 2026 update introduces SAM 3.1 shared-memory multi-object tracking. [https://github.com/facebookresearch/sam3/blob/main/README.md](https://github.com/facebookresearch/sam3/blob/main/README.md)


---

# S038 — SA-Co/VEval

## Public

**Coordinates:** Meta; 2025–26.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Video benchmark annotations pair noun phrases with instance masks and IDs.

**Source leads (not all inspected):** [https://github.com/facebookresearch/sam3](https://github.com/facebookresearch/sam3)

**CHECKED — source account (pass 1):** SA-Co/VEval annotations associate noun phrases with masks and unique object IDs; negative prompts have no matching masks. [https://github.com/facebookresearch/sam3/blob/main/README.md](https://github.com/facebookresearch/sam3/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Video annotations, negative prompts, benchmark metrics and predictions

**CHECKED — source account (pass 1):** The README provides image and video benchmark tables, with metrics such as cgF1 and pHOTA. [https://github.com/facebookresearch/sam3/blob/main/README.md](https://github.com/facebookresearch/sam3/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate ambiguous concept boundaries, identity swaps and human/model metric gaps.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** On SA-Co/VEval, the table reports 54.0 cgF1 for SAM 3 versus 69.9 for humans; a single aggregate claim of human-level segmentation would omit this gap. Annotation-level disagreements were not inspected. [https://github.com/facebookresearch/sam3/blob/main/README.md](https://github.com/facebookresearch/sam3/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Annotation workforce, dataset licenses, benchmark hardware.

## Historical

**NOT RETRIEVED — chronological record targets:** SA-Co Gold/Silver/VEval release and revisions.

**CHECKED — source account (pass 1):** SA-Co/Gold, Silver and VEval are distinct benchmark releases and should not be merged. [https://github.com/facebookresearch/sam3/blob/main/README.md](https://github.com/facebookresearch/sam3/blob/main/README.md)


---

# S039 — SAM 3D Objects

## Public

**Coordinates:** Meta; November 19, 2025.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** An image and mask condition plausible 3D shape, texture and layout.

**Source leads (not all inspected):** [https://github.com/facebookresearch/sam-3d-objects](https://github.com/facebookresearch/sam-3d-objects)

**CHECKED — source account (pass 1):** The SAM 3D Objects release record dates its checkpoints, paper and demo to November 19, 2025. [https://github.com/facebookresearch/sam-3d-objects/blob/main/README.md](https://github.com/facebookresearch/sam-3d-objects/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** demo.py, notebook masks, Gaussian output, checkpoint, 3D Artist Object Set

**CHECKED — source account (pass 1):** The example supplies image, mask and seed to an inference pipeline and saves a Gaussian splat in PLY format. Multi-object notebooks support other reconstruction arrangements. [https://github.com/facebookresearch/sam-3d-objects/blob/main/README.md](https://github.com/facebookresearch/sam-3d-objects/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Identify occluded or synthesized surfaces, failed topology, and differences between preference and physical accuracy.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The claim of robust occluded-object recovery is not a measurement of unseen physical surfaces. Human preference evaluation and geometric fidelity require different records. [https://github.com/facebookresearch/sam-3d-objects/blob/main/README.md](https://github.com/facebookresearch/sam-3d-objects/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** CUDA, gated checkpoints, SAM license and human feedback data.

**CHECKED — source account (pass 1):** Code/checkpoints carry SAM License terms. Installation and checkpoint acquisition are separate dependencies. [https://github.com/facebookresearch/sam-3d-objects/blob/main/README.md](https://github.com/facebookresearch/sam-3d-objects/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2025 initial release and June 2026 benchmark/encoder releases.

**CHECKED — source account (pass 1):** June 1–2, 2026 updates list encoder weights and a 3D Artist Object Set/leaderboard. [https://github.com/facebookresearch/sam-3d-objects/blob/main/README.md](https://github.com/facebookresearch/sam-3d-objects/blob/main/README.md)


---

# S040 — MMAudio

## Public

**Coordinates:** UIUC and Sony AI; CVPR 2025.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Video or text conditions synchronized audio synthesis.

**Source leads (not all inspected):** [https://github.com/hkchengrex/MMAudio](https://github.com/hkchengrex/MMAudio)

**CHECKED — source account (pass 1):** The repository credits six authors, UIUC and Sony organizations, and labels the paper CVPR 2025. [https://github.com/hkchengrex/MMAudio/blob/main/README.md](https://github.com/hkchengrex/MMAudio/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** demo.py, model weights, synchronization module, FLAC/MP4 pairs

**CHECKED — source account (pass 1):** `demo.py` accepts a video and/or text and writes FLAC and MP4 outputs. The documented default is eight seconds; a synchronization module aligns output with video. [https://github.com/hkchengrex/MMAudio/blob/main/README.md](https://github.com/hkchengrex/MMAudio/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Inspect unintelligible speech, unwanted music, unseen concepts and variation across hardware.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** Known limitations include speech-like unintelligibility, occasional background music and unfamiliar sound categories. The authors note environment-dependent result variations. [https://github.com/hkchengrex/MMAudio/blob/main/README.md](https://github.com/hkchengrex/MMAudio/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU memory, audio training datasets, noncommercial model license.

**CHECKED — source account (pass 1):** The README reports roughly 6 GB inference GPU memory in 16-bit mode. Code is MIT; checkpoints CC-BY-NC 4.0. Audio dataset terms vary. [https://github.com/hkchengrex/MMAudio/blob/main/README.md](https://github.com/hkchengrex/MMAudio/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Training/evaluation scripts, corrected TSVs and CVPR paper.

**CHECKED — source account (pass 1):** A March 9, 2025 changelog reports corrected TSV data. Keep model checksum, source video and actual output together. [https://github.com/hkchengrex/MMAudio/blob/main/README.md](https://github.com/hkchengrex/MMAudio/blob/main/README.md)


---

# S041 — Deep Contact

## Public

**Coordinates:** Lynn Hershman Leeson and Sarah Roberts; San Francisco; 1984–89.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Touching a represented body reorganizes a cinematic narrative.

**Source leads (not all inspected):** [https://www.lynnhershman.com/project/deep-contact/](https://www.lynnhershman.com/project/deep-contact/)

**CHECKED — source account (pass 2):** Artist account dates Deep Contact 1984–89 and credits collaboration with Sarah Roberts. [https://www.lynnhershman.com/project/deep-contact/](https://www.lynnhershman.com/project/deep-contact/)

## Operational

**NOT RETRIEVED — operational record targets:** Touchscreen, LaserDisc, branching map, interface and filmed sequences

**CHECKED — source account (pass 2):** A presence camera initiates Marion's invitation; Microtouch monitor regions trigger 57 possible segments, including television-channel episodes about reproductive technologies. [https://www.lynnhershman.com/project/deep-contact/](https://www.lynnhershman.com/project/deep-contact/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate selection restrictions, viewer accounts and restoration differences.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Different touched regions lead to different representations of the body. No complete branch map, participant testimony or source code was retrieved. [https://www.lynnhershman.com/project/deep-contact/](https://www.lynnhershman.com/project/deep-contact/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Gallery space, monitor and touch hardware, performer labor.

**CHECKED — source account (pass 2):** Interactive videodisk, surveillance camera, Microtouch monitor. [https://www.lynnhershman.com/project/deep-contact/](https://www.lynnhershman.com/project/deep-contact/)

## Historical

**NOT RETRIEVED — chronological record targets:** Original installation, artist archive and later exhibitions.

**CHECKED — source account (pass 2):** The artist archive distinguishes this work from Lorna and later installations. [https://www.lynnhershman.com/project/deep-contact/](https://www.lynnhershman.com/project/deep-contact/)


---

# S042 — The Erl King

## Public

**Coordinates:** Grahame Weinbren and Roberta Friedman; 1982–85.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A poem becomes a programmed nonlinear film apparatus.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** 2004 exhibition records The Erl King, 1982–85, by Grahame Weinbren and Roberta Friedman. [https://www.variablemedia.net/e/seeingdouble/index.html](https://www.variablemedia.net/e/seeingdouble/index.html)

**CHECKED — source account (pass 2):** Isaac Dimitrovsky's dated final report, April 1, 2004, documents the updated Erl-King. [https://www.variablemedia.net/e/seeingdouble/report.html](https://www.variablemedia.net/e/seeingdouble/report.html)

## Operational

**NOT RETRIEVED — operational record targets:** Pascal code, LaserDiscs, touchscreen, branch structure and source poem

**CHECKED — source account (pass 2):** Original SMC-70 CP/M, Pascal, custom switcher, three laserdisc players and Carroll touchscreen. RGB overlay distinguished input monitor from public viewing monitor. [https://www.variablemedia.net/e/seeingdouble/index.html](https://www.variablemedia.net/e/seeingdouble/index.html)

**CHECKED — source account (pass 2):** He was consulted in October 2003 about feasibility of maintaining a runnable version. [https://www.variablemedia.net/e/seeingdouble/report.html](https://www.variablemedia.net/e/seeingdouble/report.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate reconstruction decisions, technical dependencies and differences across presentations.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** 2004 version combines Java and Pascal on Linux and replaces touchscreen technology. Neither a passive recording nor a migrated interface alone establishes equivalent behavior. [https://www.variablemedia.net/e/seeingdouble/index.html](https://www.variablemedia.net/e/seeingdouble/index.html)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The engineer states growing difficulty keeping the original working; compare his appendix proposal and artist requirements to actual migration decisions. [https://www.variablemedia.net/e/seeingdouble/report.html](https://www.variablemedia.net/e/seeingdouble/report.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** LaserDisc switching, display hardware, storage and exhibition access.

**CHECKED — source account (pass 2):** CRT monitors, discs, proprietary custom electronics replaced in updated hardware. [https://www.variablemedia.net/e/seeingdouble/index.html](https://www.variablemedia.net/e/seeingdouble/index.html)

**CHECKED — source account (pass 2):** Original Sony CP/M machine, three discs and custom electronics. [https://www.variablemedia.net/e/seeingdouble/report.html](https://www.variablemedia.net/e/seeingdouble/report.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Original production and Guggenheim emulation/conservation records.

**CHECKED — source account (pass 2):** Exhibition lists May 8, 2004 symposium, with programmer Isaac Dimitrovsky and conservators among participants. [https://www.variablemedia.net/e/seeingdouble/index.html](https://www.variablemedia.net/e/seeingdouble/index.html)

**CHECKED — source account (pass 2):** Updated installation went on display March 18, 2004 according to report. [https://www.variablemedia.net/e/seeingdouble/report.html](https://www.variablemedia.net/e/seeingdouble/report.html)


---

# S043 — Seeing Double: Emulation in Theory and Practice

## Public

**Coordinates:** Guggenheim Museum; New York; 2004.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Original and emulated media artworks are exhibited in parallel.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Seeing Double exhibition ran March 19–May 16, 2004, at the Guggenheim; partnered with Daniel Langlois Foundation. [https://www.fondation-langlois.org/html/e/page.php?NumPage=2253](https://www.fondation-langlois.org/html/e/page.php?NumPage=2253)

## Operational

**NOT RETRIEVED — operational record targets:** Exhibition catalog, original/emulated hardware, artist interviews, comparative records

**CHECKED — source account (pass 2):** Pairs originals and re-creations, including Erl King, Color Panel, JET SET WILLY Variations and TV Crown. [https://www.fondation-langlois.org/html/e/page.php?NumPage=2253](https://www.fondation-langlois.org/html/e/page.php?NumPage=2253)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate behavior preserved versus sensory properties changed; record disagreements among artists and conservators.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The project explicitly solicits expert and public judgments about whether a reconstruction preserves a work; those survey results are not supplied by the exhibition description. [https://www.fondation-langlois.org/html/e/page.php?NumPage=2253](https://www.fondation-langlois.org/html/e/page.php?NumPage=2253)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Obsolete equipment, software rights, museum conservation budgets.

**CHECKED — source account (pass 2):** Original and replacement computers, monitors, C/Pascal/BASIC/Java software, television electronics; installations differ in hardware and strategy. [https://www.fondation-langlois.org/html/e/page.php?NumPage=2253](https://www.fondation-langlois.org/html/e/page.php?NumPage=2253)

## Historical

**NOT RETRIEVED — chronological record targets:** Variable Media Network, exhibition and subsequent preservation work.

**CHECKED — source account (pass 2):** Erl King record labels replacement 2002, whereas the programmer's 2004 report describes an October 2003 consultation; reconcile version and exhibition dates separately. [https://www.fondation-langlois.org/html/e/page.php?NumPage=2253](https://www.fondation-langlois.org/html/e/page.php?NumPage=2253)


---

# S044 — Design 3-2. Data 4, 4, 5, 5, 5

## Public

**Coordinates:** Hiroshi Kawano; Tokyo; 1964.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Computer-designed visual structure becomes a hand-painted work.

**Source leads (not all inspected):** [https://zkm.de/en/artworks/design-3-2-data-4-4-5-5-5-design-1-2-data-1-1-2-2-2](https://zkm.de/en/artworks/design-3-2-data-4-4-5-5-5-design-1-2-data-1-1-2-2-2)

**CHECKED — source account or excerpt (pass 3):** ZKM catalogs Kawano's 1964 work with two design identifiers in the title; categories are painting and computer-generated. [https://zkm.de/en/artworks/design-3-2-data-4-4-5-5-5-design-1-2-data-1-1-2-2-2](https://zkm.de/en/artworks/design-3-2-data-4-4-5-5-5-design-1-2-data-1-1-2-2-2)

## Operational

**NOT RETRIEVED — operational record targets:** OKITAC 5090A output, gouache painting and accession entry

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** The design was produced with an OKITAC 5090A using OKISIP, then realized in gouache on paper. [https://zkm.de/en/artworks/design-3-2-data-4-4-5-5-5-design-1-2-data-1-1-2-2-2](https://zkm.de/en/artworks/design-3-2-data-4-4-5-5-5-design-1-2-data-1-1-2-2-2)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish algorithmic selection from painterly execution and color discrepancies.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The photo caption includes a question about translation of the title; the actual program and intermediate printout are not retrieved. [https://zkm.de/en/artworks/design-3-2-data-4-4-5-5-5-design-1-2-data-1-1-2-2-2](https://zkm.de/en/artworks/design-3-2-data-4-4-5-5-5-design-1-2-data-1-1-2-2-2)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Computer access, paint, printout and exhibition space.

**CHECKED — source account or excerpt (pass 3):** 33.2 × 23 cm; held by ZKM; photograph credited to Franz J. Wamhof. [https://zkm.de/en/artworks/design-3-2-data-4-4-5-5-5-design-1-2-data-1-1-2-2-2](https://zkm.de/en/artworks/design-3-2-data-4-4-5-5-5-design-1-2-data-1-1-2-2-2)

## Historical

**NOT RETRIEVED — chronological record targets:** Kawano's early computer art and ZKM collection.

**CHECKED — source account or excerpt (pass 3):** Included in the 2011–12 Hiroshi Kawano exhibition at ZKM. [https://zkm.de/en/artworks/design-3-2-data-4-4-5-5-5-design-1-2-data-1-1-2-2-2](https://zkm.de/en/artworks/design-3-2-data-4-4-5-5-5-design-1-2-data-1-1-2-2-2)


---

# S045 — Kawano's Computer-Based Art meetings

## Public

**Coordinates:** University of Tokyo; January 1966 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Computational poetry, programming and aesthetics meet in a research group.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** ZKM biography records Shigeru Watanabe's January 1966 invitation to join University of Tokyo Computer-Based Art meetings. [https://zkm.de/en/hiroshi-kawano-biography](https://zkm.de/en/hiroshi-kawano-biography)

## Operational

**NOT RETRIEVED — operational record targets:** Meeting records, program examples, publications and participants

**CHECKED — source account (pass 2):** Kawano's algorithm generates tankas; 1967 article The Analysis and Generation of TANKA, Memoirs No. 6, pp.105–114. [https://zkm.de/en/hiroshi-kawano-biography](https://zkm.de/en/hiroshi-kawano-biography)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate disagreements over information aesthetics, access and division of labor.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Meeting minutes, exact Japanese algorithm and output selection still unretrieved; biography is a later institutional account. [https://zkm.de/en/hiroshi-kawano-biography](https://zkm.de/en/hiroshi-kawano-biography)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** University computing center, Japanese publication and research networks.

**CHECKED — source account (pass 2):** Kawano gained OKITAC 5090A access in spring 1964, after teaching himself programming in 1963. [https://zkm.de/en/hiroshi-kawano-biography](https://zkm.de/en/hiroshi-kawano-biography)

## Historical

**NOT RETRIEVED — chronological record targets:** Kawano's archive and meeting chronology.

**CHECKED — source account (pass 2):** ZKM received personal archive in 2010 and working library in 2012. [https://zkm.de/en/hiroshi-kawano-biography](https://zkm.de/en/hiroshi-kawano-biography)


---

# S046 — T_Visionarium II

## Public

**Coordinates:** Neil Brown, Dennis Del Favero, Jeffrey Shaw and Peter Weibel; 2008.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A video collection becomes spatially navigable and recombinable.

**Source leads (not all inspected):** [https://zkm.de/en/artworks/tvisionarium-ii](https://zkm.de/en/artworks/tvisionarium-ii)

**CHECKED — source account (pass 2):** ZKM record names Brown, Del Favero, Shaw and Weibel; 2008. [https://zkm.de/en/artworks/tvisionarium-ii](https://zkm.de/en/artworks/tvisionarium-ii)

## Operational

**NOT RETRIEVED — operational record targets:** Video database, tags, game-engine scene, immersive projection and controls

**CHECKED — source account (pass 2):** 24 hours of free-to-air Australian television were cut into over 30,000 clips; metadata include actions and emotions. 250 clips float simultaneously; related and opposing tags reorganize their positions. [https://zkm.de/en/artworks/tvisionarium-ii](https://zkm.de/en/artworks/tvisionarium-ii)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare algorithmic associations with actual visitor selections; locate clips unavailable due to rights.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The catalog's description of endless mediality sits alongside the finite broadcast corpus and selection rules. Annotation disagreements and clip licensing not retrieved. [https://zkm.de/en/artworks/tvisionarium-ii](https://zkm.de/en/artworks/tvisionarium-ii)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Immersive display, computing hardware, television footage and installation staffing.

**CHECKED — source account (pass 2):** A 12-meter-diameter theater uses seven Windows XP PCs, proprietary Virtools license, 12 projectors, 24 speakers and two subwoofers. [https://zkm.de/en/artworks/tvisionarium-ii](https://zkm.de/en/artworks/tvisionarium-ii)

## Historical

**NOT RETRIEVED — chronological record targets:** Project iterations and ZKM catalog.

**CHECKED — source account (pass 2):** Distributed video engine programming credited to Balint Seeber; ZKM separately records numerous programmers and installation contributors. [https://zkm.de/en/artworks/tvisionarium-ii](https://zkm.de/en/artworks/tvisionarium-ii)


---

# S047 — Jacquard punched-card loom demonstration

## Public

**Coordinates:** Lyon; 1801.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A patterned textile is produced through mechanically read instructions.

**Source leads (not all inspected):** [https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/](https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/)

**CHECKED — source account (pass 2):** CHM dates Jacquard's Lyon demonstration to 1801. [https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/](https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/)

## Operational

**NOT RETRIEVED — operational record targets:** Cards, loom mechanism, demonstration records and cloth samples

**CHECKED — source account (pass 2):** Linked punched cards select warp cords raised for each shuttle pass. [https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/](https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate preceding loom designs, manual interventions and displaced labor claims.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The museum claims less-skilled workers could produce complex silk patterns; actual worker accounts, costs and adoption records not retrieved. [https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/](https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Textile workshops, silk supply, card preparation and maintenance.

**CHECKED — source account (pass 2):** Silk textile manufacture, loom and punched-card chain. [https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/](https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/)

## Historical

**NOT RETRIEVED — chronological record targets:** Bouchon, Falcon, Vaucanson precedents and Jacquard patents.

**CHECKED — source account (pass 2):** CHM illustrates an 1839 woven Jacquard portrait requiring 24,000 cards. [https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/](https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/)


---

# S048 — Korsakov's information machines

## Public

**Coordinates:** Russian Police Ministry; 1832.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Punched inscriptions become mechanically searchable information.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** CHM identifies Semen Korsakov (1787–1853) and a machine-for-comparing-ideas drawing. [https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/](https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/)

## Operational

**NOT RETRIEVED — operational record targets:** 1832 pamphlet, machine drawings, card examples and academy response

**CHECKED — source account (pass 2):** The institutional timeline records punched-card information searching for the Russian Police Ministry in 1832. [https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/](https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate evidence of built instruments versus proposals and acceptance/rejection records.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The 1832 primary pamphlet and its intended classification rules were not examined; do not infer practical adoption from the invention alone. [https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/](https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Administrative needs, card fabrication, ministry and academy resources.

**CHECKED — source account (pass 2):** Russian Police Ministry is the named institutional setting. [https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/](https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/)

## Historical

**NOT RETRIEVED — chronological record targets:** Published machine designs and later historical accounts.

**CHECKED — source account (pass 2):** The timeline places Korsakov after Jacquard and before Babbage's 1837 card proposal; no causal link established here. [https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/](https://www.computerhistory.org/storageengine/punched-cards-control-jacquard-loom/)


---

# S049 — Lumière Cinématographe serial no. 8

## Public

**Coordinates:** Paris; 1895–96; Science Museum object 1991-5011.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Recording, printing and projection coexist in an apparatus.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Object 1991-5011, serial 8, manufactured by Jules Carpentier in Paris in 1895/96. [https://collection.sciencemuseumgroup.org.uk/objects/co241514/lumiere-cinematographe](https://collection.sciencemuseumgroup.org.uk/objects/co241514/lumiere-cinematographe)

## Operational

**NOT RETRIEVED — operational record targets:** Object record, mechanism, crank, gate and film stock

**CHECKED — source account (pass 2):** 35 mm apparatus combines camera, printer and projector; film runs between spool holder and receiving box. Fitted with 54 mm Krauss Zeiss Anastigmatic lens No.10209. [https://collection.sciencemuseumgroup.org.uk/objects/co241514/lumiere-cinematographe](https://collection.sciencemuseumgroup.org.uk/objects/co241514/lumiere-cinematographe)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate which functions are documented for this serial number versus the model family.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Museum says a similar Cinématographe was used at the Grand Café show, not this specific numbered object. Do not equate provenance with type-level history. [https://collection.sciencemuseumgroup.org.uk/objects/co241514/lumiere-cinematographe](https://collection.sciencemuseumgroup.org.uk/objects/co241514/lumiere-cinematographe)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Hand cranking, perforation standards, darkroom and projection lamps.

**CHECKED — source account (pass 2):** Brass, glass, metal and wood; 285 × 187 × 125 mm. [https://collection.sciencemuseumgroup.org.uk/objects/co241514/lumiere-cinematographe](https://collection.sciencemuseumgroup.org.uk/objects/co241514/lumiere-cinematographe)

## Historical

**NOT RETRIEVED — chronological record targets:** Patent, manufacture, early exhibition and museum accession.

**CHECKED — source account (pass 2):** December 28, 1895 exhibition is the related event; serial number 8 is the accessioned artifact. [https://collection.sciencemuseumgroup.org.uk/objects/co241514/lumiere-cinematographe](https://collection.sciencemuseumgroup.org.uk/objects/co241514/lumiere-cinematographe)


---

# S050 — Dickson Experimental Sound Film

## Public

**Coordinates:** Edison laboratory; West Orange; 1894–95.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A phonograph and motion-picture camera register a shared performance.

**Source leads (not all inspected):** [https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/early-edison-experiments-with-sight-and-sound/](https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/early-edison-experiments-with-sight-and-sound/)

**CHECKED — source account (pass 2):** LOC timeline records Edison and Dickson sound-film synchronization experiments 1894–95. [https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/timeline/](https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/timeline/)

## Operational

**NOT RETRIEVED — operational record targets:** Film fragment, sound cylinder, restoration synchronization documentation

**CHECKED — source account (pass 2):** The Kinetophone combined a Kinetoscope image with cylinder phonograph sound, loosely synchronized. [https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/timeline/](https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/timeline/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish original synchronization from later reconstructed synchronization; locate missing elements.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** This is a timeline for the apparatus family, not a detailed item-level report about the surviving experimental film. Locate restored print, cylinder and synchronizing procedure. [https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/timeline/](https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/timeline/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Black Maria laboratory, recording horn and cylinder handling.

**CHECKED — source account (pass 2):** Edison laboratory and manufacturing infrastructure; original records not yet compared. [https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/timeline/](https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/timeline/)

## Historical

**NOT RETRIEVED — chronological record targets:** Edison experiments, rediscovery and Library of Congress preservation.

**CHECKED — source account (pass 2):** Dickson left Edison's employ April 2, 1895. [https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/timeline/](https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/timeline/)


---

# S051 — Phantoscope demonstration

## Public

**Coordinates:** Cotton States and International Exposition; Atlanta; 1895.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A projection apparatus is demonstrated at a public exposition.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** LOC places the Jenkins/Armat Phantoscope demonstration at Atlanta's Cotton States Exposition, September 1895. [https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-motion-pictures/shift-to-projectors-and-the-vitoscope/](https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-motion-pictures/shift-to-projectors-and-the-vitoscope/)

## Operational

**NOT RETRIEVED — operational record targets:** Exposition program, projector drawings, contemporary press and patents

**CHECKED — source account (pass 2):** A motion-picture projector later became the subject of a manufacturing and film-supply arrangement with Edison. [https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-motion-pictures/shift-to-projectors-and-the-vitoscope/](https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-motion-pictures/shift-to-projectors-and-the-vitoscope/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover Jenkins/Armat attribution dispute and conflicting later histories.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Jenkins and Armat separately claimed invention; Edison agreed to manufacture on condition it was promoted under his name as Vitascope. Attribution remains a documented conflict. [https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-motion-pictures/shift-to-projectors-and-the-vitoscope/](https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-motion-pictures/shift-to-projectors-and-the-vitoscope/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Exposition venue, electricity, projection screen and film transport.

**CHECKED — source account (pass 2):** Declining Kinetoscope business and intermediary firms Raff & Gammon shaped commercial uptake. [https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-motion-pictures/shift-to-projectors-and-the-vitoscope/](https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-motion-pictures/shift-to-projectors-and-the-vitoscope/)

## Historical

**NOT RETRIEVED — chronological record targets:** Phantoscope, Vitascope development and patent records.

**CHECKED — source account (pass 2):** Preserve September 1895 demonstration and February 1896 renaming as separate events. [https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-motion-pictures/shift-to-projectors-and-the-vitoscope/](https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-motion-pictures/shift-to-projectors-and-the-vitoscope/)


---

# S052 — Genie 4

## Public

**Coordinates:** Google DeepMind; October 27, 2026 (date from prior register).  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Interactive audiovisual synthesis and language-based intervention are presented as a world model.

**Source leads (not all inspected):** [https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/)

**CHECKED — source account (pass 2):** DeepMind announcement by Raia Hadsell, Diego Rivas and Hang Qi dated 2026-10-27. [https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/)

**CHECKED — source account (pass 2):** Current product page describes text or image as initial conditioning and natural-language intervention during exploration. [https://deepmind.google/models/genie/](https://deepmind.google/models/genie/)

## Operational

**NOT RETRIEVED — operational record targets:** Announcement, model card, session captures and control interface

**CHECKED — source account (pass 2):** Native music, ambience and dialogue are synthesized alongside responsive scenes; Gemini-family components assist coherence and reasoning. [https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/)

**CHECKED — source account (pass 2):** Change weather, characters and camera, with generated audio and dialogue. [https://deepmind.google/models/genie/](https://deepmind.google/models/genie/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Verify release date and availability; inspect object permanence, episode limits and intervention fidelity.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Announcement is a vendor account and demonstration, not independent evidence of stable persistent world state. [https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Vendor explicitly documents drift in visual details/object permanence, difficult multi-agent interaction and imperfect real-world location reproduction. [https://deepmind.google/models/genie/](https://deepmind.google/models/genie/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Model access, inference services, regional availability, evaluation resources.

**CHECKED — source account (pass 2):** Initial waitlist and limited tester access; hardware and internal architecture not disclosed in the inspected record. [https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/)

**CHECKED — source account (pass 2):** Eligible Google AI Ultra subscribers, Gemini API and AI Studio listed; individual account access not assumed. [https://deepmind.google/models/genie/](https://deepmind.google/models/genie/)

## Historical

**NOT RETRIEVED — chronological record targets:** Genie 1–3 announcements, Genie 4 changes and rollout records.

**CHECKED — source account (pass 2):** Distinguish October announcement from November access expansion. [https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/)

**CHECKED — source account (pass 2):** Current product page is a later record than October announcement. [https://deepmind.google/models/genie/](https://deepmind.google/models/genie/)


---

# S053 — State World Models

## Public

**Coordinates:** Tsinghua University and GigaAI; October 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Explicit rules settle outcomes before a video renderer manifests them.

**Source leads (not all inspected):** [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

**CHECKED — source account (pass 1):** The October 2026 project describes a stateful harness executing explicit game rules before rendering with frozen MiniMax-H3. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

## Operational

**NOT RETRIEVED — operational record targets:** agentic_game runtime, JSON skins, renderer, tests and results

**CHECKED — source account (pass 1):** `agentic_game/` contains 20 JSON game skins and runtime/evaluation services. Rule execution and CPU tests are separable from video generation. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare rule-only, supplied-ending and harness conditions; examine judge dependence.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The README reports 32% versus 92% PairFollow using the same model weights. Rendering/judging may change across GPU/software environments; authors report a repeated run on their configuration, not all platforms. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** CPU rule execution, 4–8 A800 GPUs for rendering, model and data licenses.

**CHECKED — source account (pass 1):** Documented real rendering uses four or eight 80 GB A800 GPUs; CPU wiring tests use a fake renderer and heuristic judge. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

## Historical

**NOT RETRIEVED — chronological record targets:** October release, WorldState-Bench, baseline evaluations.

**CHECKED — source account (pass 1):** October release includes code and benchmark; model weights have separate licenses and downloads. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)


---

# S054 — WorldState-Bench

## Public

**Coordinates:** State World Models; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Twin cases have identical first frames/actions but different hidden values.

**Source leads (not all inspected):** [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

**CHECKED — source account (pass 1):** The benchmark has 50 twin pairs across 21 themes; twins share first frame, action and rule, but one hidden value differs. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

## Operational

**NOT RETRIEVED — operational record targets:** case_A.json, case_B.json, shared input.png, judge questions, metrics.json

**CHECKED — source account (pass 1):** `case_A.json` and `case_B.json` accompany a shared `input.png`. Expected endings and judge questions encode each branch. Qwen3.8-27B produces fixed-choice judgments. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate mismatched or ambiguous generated outcomes and disagreement between judge and human viewing.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** PairStrict is reported as 4% for the raw MiniMax-H3 baseline and 90% for the harness. The judge receives expected endings, not hidden rules; unclear judgments count as failures. This is not direct measurement of internal renderer state. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** 50 pairs, 21 themes, FLUX.2 inputs, Qwen judge and GPU rendering.

## Historical

**NOT RETRIEVED — chronological record targets:** Benchmark generation, audits, published tables and failure files.

**CHECKED — source account (pass 1):** The data generation audit can produce different frames on regeneration; preserve the packaged input set and exact run logs. [https://github.com/Zhangyr2022/StateWorldModel](https://github.com/Zhangyr2022/StateWorldModel)


---

# S055 — Animation Video to Code

## Public

**Coordinates:** woodlats/animation-video-to-code; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Recorded interface changes become executable animation components.

**Source leads (not all inspected):** [https://github.com/woodlats/animation-video-to-code](https://github.com/woodlats/animation-video-to-code)

**CHECKED — source account (pass 2):** README advertises UI recording analysis and reconstruction in Framer Motion and React Native. [https://github.com/woodlats/animation-video-to-code/blob/main/README.md](https://github.com/woodlats/animation-video-to-code/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Frame extraction, optical flow, measurement scripts, generated components

**CHECKED — source account (pass 2):** 10 fps measurement, semantic analysis and a typed AnimationReport feed templates or Claude Fable generation. Browser compiles TSX with Sucrase in a sandboxed iframe. [https://github.com/woodlats/animation-video-to-code/blob/main/README.md](https://github.com/woodlats/animation-video-to-code/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Test whether reconstructed transitions preserve interaction beyond the recorded sequence; locate drift.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The authors claim every timing constant cites a report number; generated code and runtime behavior were not independently audited. Frame sampling may miss sub-frame events. [https://github.com/woodlats/animation-video-to-code/blob/main/README.md](https://github.com/woodlats/animation-video-to-code/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Browser, video decode, model access, React Native/Framer Motion.

**CHECKED — source account (pass 2):** SSE reconnects to server jobs; React and motion/react resolved by import map. [https://github.com/woodlats/animation-video-to-code/blob/main/README.md](https://github.com/woodlats/animation-video-to-code/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** README, skill revisions, source videos and code comparisons.

**CHECKED — source account (pass 2):** README blob b9ef192baf003c4239bc89e19d5c1b4f3aa89b83; no earlier revision fetched. [https://github.com/woodlats/animation-video-to-code/blob/main/README.md](https://github.com/woodlats/animation-video-to-code/blob/main/README.md)


---

# S056 — SHRDLU

## Public

**Coordinates:** Terry Winograd; MIT; 1968–70.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Commands and descriptions operate within a simulated blocks world.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Critical Code Studies reading identifies Winograd's AI-TR-235 thesis, February 1971, and the 1968–70 implementation. [https://critical-code-studies.github.io/SHRDLU/](https://critical-code-studies.github.io/SHRDLU/)

## Operational

**NOT RETRIEVED — operational record targets:** Program, blocks-world state, dialogue transcripts and planning traces

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** MacLisp under ITS; procedural PROGRAMMAR syntax, semantic analysis and Micro-Planner deduction operate on a tabletop of colored blocks, pyramids and a box; teletype dialogue with CRT display. [https://critical-code-studies.github.io/SHRDLU/](https://critical-code-studies.github.io/SHRDLU/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate out-of-domain commands, failed referents and limits of the closed-world vocabulary.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The site reconstructs and comments on a published demonstration; original execution logs and failures outside this bounded microworld remain unverified. [https://critical-code-studies.github.io/SHRDLU/](https://critical-code-studies.github.io/SHRDLU/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** MIT AI Lab, display, Lisp runtime and computing access.

**CHECKED — source account or excerpt (pass 3):** MIT AI Lab PDP-6 and DEC Type 340 display; a limited domain vocabulary. [https://critical-code-studies.github.io/SHRDLU/](https://critical-code-studies.github.io/SHRDLU/)

## Historical

**NOT RETRIEVED — chronological record targets:** Winograd's dissertation and subsequent publications.

**CHECKED — source account or excerpt (pass 3):** The name is not an acronym; source and thesis precede the later reading.  [https://critical-code-studies.github.io/SHRDLU/](https://critical-code-studies.github.io/SHRDLU/)


---

# S057 — Mother of All Demos

## Public

**Coordinates:** Douglas Engelbart and ARC; San Francisco; December 9, 1968.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Hypertext, video communication and shared interaction are demonstrated together.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Engelbart's archive describes A Research Center for Augmenting Human Intellect at Fall Joint Computer Conference, December 9, 1968. [https://www.dougengelbart.org/content/view/209/50th/firsts/1968-demo-interactive.html/](https://www.dougengelbart.org/content/view/209/50th/firsts/1968-demo-interactive.html/)

**CHECKED — source account (pass 2):** DARPA identifies NLS funding from DARPA and Air Force. [https://www.darpa.mil/about/innovation-timeline/on-line-system](https://www.darpa.mil/about/innovation-timeline/on-line-system)

## Operational

**NOT RETRIEVED — operational record targets:** NLS demo film, mouse, chord keyset, network links and demo scripts

**CHECKED — source account (pass 2):** 90-minute live NLS presentation combines outline navigation, console operations, remote team teleconferencing and projection. [https://www.dougengelbart.org/content/view/209/50th/firsts/1968-demo-interactive.html/](https://www.dougengelbart.org/content/view/209/50th/firsts/1968-demo-interactive.html/)

**CHECKED — source account (pass 2):** Telephone lines connect terminal to SDS 940 time-sharing computer; NASA Ames loans large projection equipment, with 22-foot-high screen and video insets. [https://www.darpa.mil/about/innovation-timeline/on-line-system](https://www.darpa.mil/about/innovation-timeline/on-line-system)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover rehearsal, remote support and breakdowns omitted by retrospective shorthand.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Archive includes remastered footage and retrospective accounts; original recording, rehearsals and actual failures require separate analysis. [https://www.dougengelbart.org/content/view/209/50th/firsts/1968-demo-interactive.html/](https://www.dougengelbart.org/content/view/209/50th/firsts/1968-demo-interactive.html/)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** DARPA retrospective notes time-sharing proved impractical across a larger distributed network after ARPANET arrival in 1969. [https://www.darpa.mil/about/innovation-timeline/on-line-system](https://www.darpa.mil/about/innovation-timeline/on-line-system)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** SRI, Civic Auditorium, communications links and staff.

**CHECKED — source account (pass 2):** San Francisco Civic Auditorium, remote SRI lab about 30 miles away and custom console. [https://www.dougengelbart.org/content/view/209/50th/firsts/1968-demo-interactive.html/](https://www.dougengelbart.org/content/view/209/50th/firsts/1968-demo-interactive.html/)

**CHECKED — source account (pass 2):** Defense research funding, remote lab and large-format projection support the live performance. [https://www.darpa.mil/about/innovation-timeline/on-line-system](https://www.darpa.mil/about/innovation-timeline/on-line-system)

## Historical

**NOT RETRIEVED — chronological record targets:** 1962 Augmenting Human Intellect report and 1968 presentation.

**CHECKED — source account (pass 2):** Demo portal points to Stanford Libraries, SRI and CHM holdings. [https://www.dougengelbart.org/content/view/209/50th/firsts/1968-demo-interactive.html/](https://www.dougengelbart.org/content/view/209/50th/firsts/1968-demo-interactive.html/)

**CHECKED — source account (pass 2):** DARPA timeline records December 9, 1968 demonstration and 1969 network transition. [https://www.darpa.mil/about/innovation-timeline/on-line-system](https://www.darpa.mil/about/innovation-timeline/on-line-system)


---

# S058 — Hypertext Editing System

## Public

**Coordinates:** Ted Nelson and Andries van Dam; Brown University; 1967–68.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Text becomes a navigable and reorganizable computational structure.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Brown University's October 5, 2021 institutional retrospective on Andy van Dam records work with Ted Nelson and undergraduate students in the late 1960s. [https://www.brown.edu/news/2021-10-05/vandam](https://www.brown.edu/news/2021-10-05/vandam)

**CHECKED — source account (pass 2):** Tom Doeppner, Conduit, volume 4 number 1, spring 1995, identifies HES and FRESS within Brown's equipment history. [https://cs.brown.edu/about/museum/](https://cs.brown.edu/about/museum/)

## Operational

**NOT RETRIEVED — operational record targets:** HES manuals, screens, link data and code

**CHECKED — source account (pass 2):** HES used links and branching text for organization; HES and FRESS were subsequently used in poetry instruction. [https://www.brown.edu/news/2021-10-05/vandam](https://www.brown.edu/news/2021-10-05/vandam)

**CHECKED — source account (pass 2):** The systems ran on the university's IBM System/360 Model 67. [https://cs.brown.edu/about/museum/](https://cs.brown.edu/about/museum/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate restrictions imposed by display and differences between intended hypertext and actual use.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** This is a later institutional account; original technical reports, editing sessions and course documents remain uncollected. FRESS should not be conflated with HES. [https://www.brown.edu/news/2021-10-05/vandam](https://www.brown.edu/news/2021-10-05/vandam)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The retrospective provides a hardware setting rather than a complete software specification. [https://cs.brown.edu/about/museum/](https://cs.brown.edu/about/museum/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** IBM hardware, Brown computing facilities and research support.

**CHECKED — source account (pass 2):** Brown's room-sized mainframe was used for the poetry course, according to the account. [https://www.brown.edu/news/2021-10-05/vandam](https://www.brown.edu/news/2021-10-05/vandam)

**CHECKED — source account (pass 2):** The IBM machine remained in university use from the late 1960s to late 1970s. [https://cs.brown.edu/about/museum/](https://cs.brown.edu/about/museum/)

## Historical

**NOT RETRIEVED — chronological record targets:** HES, FRESS and Nelson's subsequent writings.

**CHECKED — source account (pass 2):** The 2021 fellowship retrospective describes the earlier project and later digital-humanities use. [https://www.brown.edu/news/2021-10-05/vandam](https://www.brown.edu/news/2021-10-05/vandam)

**CHECKED — source account (pass 2):** The museum account distinguishes later BUGS and VAX systems from the earlier hypertext infrastructure. [https://cs.brown.edu/about/museum/](https://cs.brown.edu/about/museum/)


---

# S059 — ELIZA DOCTOR script

## Public

**Coordinates:** Joseph Weizenbaum; MIT; 1966.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Pattern-based textual interaction can be interpreted as conversational understanding.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Transcription of DOCTOR script printed in January 1966 CACM, p.44. [https://findingeliza.org/doctor.html](https://findingeliza.org/doctor.html)

## Operational

**NOT RETRIEVED — operational record targets:** Original ELIZA paper, DOCTOR script, transcripts and implementation

**CHECKED — source account (pass 2):** Ranked keywords, pattern decomposition/reassembly, rules such as REMEMBER and NEWKEY, and response templates are visible in transcribed source. [https://findingeliza.org/doctor.html](https://findingeliza.org/doctor.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover user attributions of understanding and author objections; compare ports to original.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Transcribers added whitespace and commented out six lines duplicated in the publication; those editorial interventions distinguish transcription from facsimile. Do not equate the script with a recovered running executable. [https://findingeliza.org/doctor.html](https://findingeliza.org/doctor.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Time-sharing, terminals, limited memory and script authoring.

**CHECKED — source account (pass 2):** Text script and publication access; original machine, session logs and patient-like user interactions not inspected. [https://findingeliza.org/doctor.html](https://findingeliza.org/doctor.html)

## Historical

**NOT RETRIEVED — chronological record targets:** 1966 publication, later versions and Computer Power and Human Reason.

**CHECKED — source account (pass 2):** Record identifies Joseph Weizenbaum and copyright 1966 ACM. [https://findingeliza.org/doctor.html](https://findingeliza.org/doctor.html)


---

# S060 — Don Woods's Adventure extension

## Public

**Coordinates:** Stanford; June 1977.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** An existing cave simulation is expanded into a larger treasure game.

**Source leads (not all inspected):** [https://inform-fiction.ifarchive.org/manual/html/s46.html](https://inform-fiction.ifarchive.org/manual/html/s46.html)

**CHECKED — source account (pass 2):** Inform Designer's Manual §46.1 narrates Crowther's Adventure and Woods's expansion. [https://inform-fiction.ifarchive.org/manual/html/s46.html](https://inform-fiction.ifarchive.org/manual/html/s46.html)

## Operational

**NOT RETRIEVED — operational record targets:** Crowther/Woods source variants, maps, treasure rules and transcripts

**CHECKED — source account (pass 2):** Woods encountered the game while at SAIL in spring 1976, added puzzles and magical objects, and versions circulated by 1977. [https://inform-fiction.ifarchive.org/manual/html/s46.html](https://inform-fiction.ifarchive.org/manual/html/s46.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate changes to geography, puzzles, authorship and version dates.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Retrospective author distinguishes geological reconstruction from whimsical additions; exact June 1977 version and original source differ from generalized history. [https://inform-fiction.ifarchive.org/manual/html/s46.html](https://inform-fiction.ifarchive.org/manual/html/s46.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** PDP-10 facilities, network distribution and terminal access.

**CHECKED — source account (pass 2):** PDP-10 time sharing, ARPANET and DECUS distribution. [https://inform-fiction.ifarchive.org/manual/html/s46.html](https://inform-fiction.ifarchive.org/manual/html/s46.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Crowther original, Woods expansion and later ports.

**CHECKED — source account (pass 2):** Earlier game attributed to Crowther c.1975; later circulation in 1977. [https://inform-fiction.ifarchive.org/manual/html/s46.html](https://inform-fiction.ifarchive.org/manual/html/s46.html)


---

# S061 — A House of Dust poem

## Public

**Coordinates:** Alison Knowles and James Tenney; Manhattan; winter 1967/1968.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Lists of linguistic elements are combined by FORTRAN into house descriptions.

**Source leads (not all inspected):** [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)

**CHECKED — source account (pass 1):** The CalArts project account dates the computer-generated poem to 1968, not the winter 1967 coordinate used in the inherited site list. [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)

## Operational

**NOT RETRIEVED — operational record targets:** Tractor-feed scroll, word lists, program and generated quatrains

**CHECKED — source account (pass 1):** Knowles compiled four lists; Tenney used FORTRAN chance procedures to assemble quatrains. [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Resolve dating difference between accounts locating generation in 1967 and CalArts account saying 1968; preserve variants.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** Both date labels remain in the record. The original computing session, listing and dating evidence are not inspected here. [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Computer access, printout paper, Fluxus network and Knowles/Tenney collaboration.

## Historical

**NOT RETRIEVED — chronological record targets:** Original poem, Chelsea realization, CalArts relocation.


---

# S062 — Physical House of Dust

## Public

**Coordinates:** Alison Knowles; Chelsea, New York; 1968.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** A selected quatrain becomes a built structure.

**Source leads (not all inspected):** [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)

**CHECKED — source account (pass 1):** The account places the functional structure first in a Chelsea housing co-op, then at CalArts in 1969. [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)

## Operational

**NOT RETRIEVED — operational record targets:** Construction plans, photographs, selected score, relocation records

**CHECKED — source account (pass 1):** The selected score specified plastic, metropolis, natural light and varied inhabitants. At CalArts, Knowles changed the score to dust, open ground, natural light and friends/enemies. [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare plastic material score with later dust/open-ground score and actual uses.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The built structure and changed textual score are distinct records; the account does not establish a matching physical rebuild for every textual substitution. [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Housing co-op, transport, sculpture materials and building permissions.

## Historical

**NOT RETRIEVED — chronological record targets:** Chelsea structure, 1969 relocation, 1969–71 CalArts use.

**CHECKED — source account (pass 1):** The CalArts element was sited there 1969–71 and used for classes, readings and gatherings. [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)


---

# S063 — Reframing the House of Dust

## Public

**Coordinates:** CalArts; 2018.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Students select a new quatrain and construct another social sculpture.

**Source leads (not all inspected):** [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)

**CHECKED — source account (pass 1):** The project dates House of Glass construction to January 2018; students worked with faculty, curators and Knowles via Skype. [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)

## Operational

**NOT RETRIEVED — operational record targets:** 35-page scroll, House of Glass plans, calendar, performance program

**CHECKED — source account (pass 1):** A 35-page tractor-feed scroll supplied a new quatrain. The account reports four days of design and four of construction. [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare island/all-lighting description with physical site and realized events.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The selected score names an island; the realized site was CalArts. Their relation requires construction/site records rather than literal equivalence. [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** CalArts, collaborators, construction resources, community scheduling.

## Historical

**NOT RETRIEVED — chronological record targets:** 1968 poem, original structure and January/March 2018 events.

**CHECKED — source account (pass 1):** March 23 performance series and March 24 REDCAT symposium are documented. [https://reframingthehouseofdust.com/about/](https://reframingthehouseofdust.com/about/)


---

# S064 — Cent mille milliards de poèmes

## Public

**Coordinates:** Raymond Queneau; Gallimard; Paris; 1961.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Interchangeable lines establish a combinatorial book.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Fondation Martin Bodmer catalog locates Queneau's Cent mille milliards de poèmes at Gallimard, Paris, 1961. [https://lecteuraloeuvre.fondationbodmer.ch/main.php?id=7_3](https://lecteuraloeuvre.fondationbodmer.ch/main.php?id=7_3)

## Operational

**NOT RETRIEVED — operational record targets:** Ten sonnets, cut pages, meter/rhyme constraints and binding

**CHECKED — source account (pass 2):** The printed reader role is recorded as manipulation and editing. [https://lecteuraloeuvre.fondationbodmer.ch/main.php?id=7_3](https://lecteuraloeuvre.fondationbodmer.ch/main.php?id=7_3)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate semantic incoherence, reading choices and limits of the physical combinatorial device.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Record identifies the book as a machine for making poems; actual binding and every line compatibility have not been examined. [https://lecteuraloeuvre.fondationbodmer.ch/main.php?id=7_3](https://lecteuraloeuvre.fondationbodmer.ch/main.php?id=7_3)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Printing, paper, binding and reader manipulation.

**CHECKED — source account (pass 2):** A printed physical object in Fondation Martin Bodmer collection. [https://lecteuraloeuvre.fondationbodmer.ch/main.php?id=7_3](https://lecteuraloeuvre.fondationbodmer.ch/main.php?id=7_3)

## Historical

**NOT RETRIEVED — chronological record targets:** 1961 edition and later digital adaptations.

**CHECKED — source account (pass 2):** Bibliography names 1973 La Littérature potentielle and 1981 Atlas de littérature potentielle. [https://lecteuraloeuvre.fondationbodmer.ch/main.php?id=7_3](https://lecteuraloeuvre.fondationbodmer.ch/main.php?id=7_3)


---

# S065 — Cent (mille milliards de) poèmes: Une recréation raisonnée

## Public

**Coordinates:** Oulipo; Gallimard; October 2026 (prior register date).  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A later project revisits the combinatorial poem using semantic/grammatical constraints.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Gallimard catalogue lists Une recréation raisonnée, ISBN 9782073146182, publication October 8, 2026. [https://www.cercle-enseignement.com/Ouvrages/Gallimard/Blanche/Cent-mille-milliards-de-poemes](https://www.cercle-enseignement.com/Ouvrages/Gallimard/Blanche/Cent-mille-milliards-de-poemes)

## Operational

**NOT RETRIEVED — operational record targets:** Publisher listing, edition, contributor essays and rules

**CHECKED — source account (pass 2):** New poems are selected using thematic, grammatical and lexical constraints rather than purely chance selection. Annexes document methods and original base sonnets. [https://www.cercle-enseignement.com/Ouvrages/Gallimard/Blanche/Cent-mille-milliards-de-poemes](https://www.cercle-enseignement.com/Ouvrages/Gallimard/Blanche/Cent-mille-milliards-de-poemes)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Verify publication/date and exact changes to Queneau's system before treating the comparison as established.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The publisher describes poem 100 as yet unwritten; selection procedures and individual contributors' actual notes require examination. [https://www.cercle-enseignement.com/Ouvrages/Gallimard/Blanche/Cent-mille-milliards-de-poemes](https://www.cercle-enseignement.com/Ouvrages/Gallimard/Blanche/Cent-mille-milliards-de-poemes)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publishing format, rights and contributor labor.

**CHECKED — source account (pass 2):** 176 pages, 140 × 205 mm, listed price €20. [https://www.cercle-enseignement.com/Ouvrages/Gallimard/Blanche/Cent-mille-milliards-de-poemes](https://www.cercle-enseignement.com/Ouvrages/Gallimard/Blanche/Cent-mille-milliards-de-poemes)

## Historical

**NOT RETRIEVED — chronological record targets:** 1961 original, later recreations and publication history.

**CHECKED — source account (pass 2):** Retrospective project revisits 1961 book on the fiftieth anniversary of Queneau's death. [https://www.cercle-enseignement.com/Ouvrages/Gallimard/Blanche/Cent-mille-milliards-de-poemes](https://www.cercle-enseignement.com/Ouvrages/Gallimard/Blanche/Cent-mille-milliards-de-poemes)


---

# S066 — HPSCHD

## Public

**Coordinates:** John Cage and Lejaren Hiller; University of Illinois Assembly Hall; May 16, 1969.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Chance operations, computer music, live performances and projections coexist.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Sousa Archives finding aid records the HPSCHD premiere on May 16, 1969, with approximately 6,000 attendees. [https://archon.library.illinois.edu/archives/index.php?id=11834&p=collections%2Ffindingaid](https://archon.library.illinois.edu/archives/index.php?id=11834&p=collections%2Ffindingaid)

**CHECKED — source account or excerpt (pass 3):** Cage work catalog identifies EP 6804 and dedication to Antoinette Vischer. [https://www.data-johncage.org/pp/John-Cage-Work-Detail.cfm?work_ID=97](https://www.data-johncage.org/pp/John-Cage-Work-Detail.cfm?work_ID=97)

## Operational

**NOT RETRIEVED — operational record targets:** Scores, tapes, program, projection and seating plans

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Seven amplified harpsichords, 52 computer-generated sound tapes, simultaneous slides and film; audience members could move freely through the five-hour performance. [https://archon.library.illinois.edu/archives/index.php?id=11834&p=collections%2Ffindingaid](https://archon.library.illinois.edu/archives/index.php?id=11834&p=collections%2Ffindingaid)

**CHECKED — source account or excerpt (pass 3):** Twenty-minute solos for 1–7 amplified harpsichords and tapes for 1–51 mono machines can be combined, interrupted or omitted; concert length is agreed upon. [https://www.data-johncage.org/pp/John-Cage-Work-Detail.cfm?work_ID=97](https://www.data-johncage.org/pp/John-Cage-Work-Detail.cfm?work_ID=97)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate discrepancies between formal procedure and what particular attendees heard/saw.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The surviving collection is 52 recordings, not a complete record of each visitor's experience; compare with the composer's instrumentation specification. [https://archon.library.illinois.edu/archives/index.php?id=11834&p=collections%2Ffindingaid](https://archon.library.illinois.edu/archives/index.php?id=11834&p=collections%2Ffindingaid)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The catalog's 51-machine specification and the archive's 52 surviving tapes count different things; exact premiere channel configuration remains open. [https://www.data-johncage.org/pp/John-Cage-Work-Detail.cfm?work_ID=97](https://www.data-johncage.org/pp/John-Cage-Work-Detail.cfm?work_ID=97)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Assembly Hall acoustics, computers, performers and projectors.

**CHECKED — source account or excerpt (pass 3):** Quarter-inch reel-to-reel tapes in the University of Illinois archives; Experimental Music Studios. [https://archon.library.illinois.edu/archives/index.php?id=11834&p=collections%2Ffindingaid](https://archon.library.illinois.edu/archives/index.php?id=11834&p=collections%2Ffindingaid)

**CHECKED — source account or excerpt (pass 3):** 2–58 loudspeaker channels, with assistance from Jack Cuomo and Laetitia Snow. [https://www.data-johncage.org/pp/John-Cage-Work-Detail.cfm?work_ID=97](https://www.data-johncage.org/pp/John-Cage-Work-Detail.cfm?work_ID=97)

## Historical

**NOT RETRIEVED — chronological record targets:** Composition process, 1969 premiere and later editions.

**CHECKED — source account or excerpt (pass 3):** Hiller invited Cage during the 1967 centennial; composition took place 1967–69. [https://archon.library.illinois.edu/archives/index.php?id=11834&p=collections%2Ffindingaid](https://archon.library.illinois.edu/archives/index.php?id=11834&p=collections%2Ffindingaid)

**CHECKED — source account or excerpt (pass 3):** 1967–69 composition; premiere in Champaign-Urbana on May 16, 1969. [https://www.data-johncage.org/pp/John-Cage-Work-Detail.cfm?work_ID=97](https://www.data-johncage.org/pp/John-Cage-Work-Detail.cfm?work_ID=97)


---

# S067 — Busoni Chart for HPSCHD

## Public

**Coordinates:** John Cage; 1969; MoMA object 1389.2005.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** An intermediate chart survives from the computational musical production.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** MoMA object 1389.2005, Busoni Chart for HPSCHD (with Lejaren Hiller), 1969. [https://www.moma.org/collection/works/95645](https://www.moma.org/collection/works/95645)

## Operational

**NOT RETRIEVED — operational record targets:** Chart, markings, related score pages and accession record

**CHECKED — source account (pass 2):** A physical chart on transparentized musical composition paper is retained, not simply the resulting concert. [https://www.moma.org/collection/works/95645](https://www.moma.org/collection/works/95645)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Determine how chart markings relate to operations actually performed; do not infer missing sequence.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Museum catalog identifies material but does not specify all of the chart's mappings or how it controlled the performance; score and computer printouts remain to retrieve. [https://www.moma.org/collection/works/95645](https://www.moma.org/collection/works/95645)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Paper, notation practice, composing environment and museum custody.

**CHECKED — source account (pass 2):** Colored ink and colored pencil, 45.7 × 30.5 cm; not on view. [https://www.moma.org/collection/works/95645](https://www.moma.org/collection/works/95645)

## Historical

**NOT RETRIEVED — chronological record targets:** HPSCHD preparation, 1969 premiere and accession.

**CHECKED — source account (pass 2):** Exhibited in Thinking Machines, November 2017–April 2018; machine-assisted installation-photo identification was later replaced by staff identification. [https://www.moma.org/collection/works/95645](https://www.moma.org/collection/works/95645)


---

# S068 — Sallie Gardner at a Gallop

## Public

**Coordinates:** Eadweard Muybridge; Palo Alto; June 19, 1878.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Successive photographic exposures isolate positions in locomotion.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Library of Congress control number 97502309; title records Sallie Gardner, Stanford ownership, Palo Alto, June 19, 1878 and a 1:40 gait. [https://www.loc.gov/item/97502309/](https://www.loc.gov/item/97502309/)

## Operational

**NOT RETRIEVED — operational record targets:** LOC LOT 3081, frame sequence, apparatus accounts and captions

**CHECKED — source account (pass 2):** Catalog identifies a twelve-frame motion photograph; frame descriptions are recorded on the verso. [https://www.loc.gov/item/97502309/](https://www.loc.gov/item/97502309/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare exposure timing and captioned chronology; recover staging and omitted frames.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** A print containing twelve frames is distinct from the two-frame foot diagram, S069. Copy 1 and copy 2 have separate archival histories; original timing apparatus not inspected. [https://www.loc.gov/item/97502309/](https://www.loc.gov/item/97502309/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Track, horse, camera array and daylight.

**CHECKED — source account (pass 2):** Albumen card print, LOT 3081; digital surrogate ppmsca 06607; Morse's Gallery, 417 Montgomery Street, San Francisco. No known publication restrictions per catalog. [https://www.loc.gov/item/97502309/](https://www.loc.gov/item/97502309/)

## Historical

**NOT RETRIEVED — chronological record targets:** Stanford commission, photographic plates and later publication.

**CHECKED — source account (pass 2):** Copyright Office copy 2, 2437K2; shown in Helios at the Corcoran, April–July 2010. [https://www.loc.gov/item/97502309/](https://www.loc.gov/item/97502309/)


---

# S069 — Muybridge foot-movement diagram

## Public

**Coordinates:** Eadweard Muybridge; 1878; LOC 2007678037.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Photographed positions become a diagram of locomotion.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** LOC control number 2007678037 identifies a two-frame diagram of foot movements associated with the June 19, 1878 Sallie Gardner study. [https://www.loc.gov/item/2007678037/](https://www.loc.gov/item/2007678037/)

## Operational

**NOT RETRIEVED — operational record targets:** Diagram, associated photographs and catalog metadata

**CHECKED — source account (pass 2):** The diagram is cataloged separately from the twelve-frame card and has separate front and back digital surrogates. [https://www.loc.gov/item/2007678037/](https://www.loc.gov/item/2007678037/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Identify the interpretive steps between visible hooves and inferred support phases.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Catalog title is not an independent validation of the diagram's anatomical claims. The diagram and photographic series must remain separately identified. [https://www.loc.gov/item/2007678037/](https://www.loc.gov/item/2007678037/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Drawing tools, printing, camera records and scientific presentation.

**CHECKED — source account (pass 2):** Albumen print, 22 × 14 cm, LOT 3081; ppmsca 23778 and 23779. No known publication restrictions per catalog. [https://www.loc.gov/item/2007678037/](https://www.loc.gov/item/2007678037/)

## Historical

**NOT RETRIEVED — chronological record targets:** Gallop photographs, diagram publication and later motion studies.

**CHECKED — source account (pass 2):** The 1878 print was included in the 2010 Corcoran exhibition; the MARC record has later catalog updates. [https://www.loc.gov/item/2007678037/](https://www.loc.gov/item/2007678037/)


---

# S070 — PhysDreamer

## Public

**Coordinates:** Zhang et al.; 2024.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Video-model motion informs physical properties of interactive 3D objects.

**Source leads (not all inspected):** [https://github.com/a1600012888/PhysDreamer](https://github.com/a1600012888/PhysDreamer)

**CHECKED — source account (pass 1):** The 2024 project is credited to Zhang et al. under the title Physics-Based Interaction with 3D Objects via Video Generation. [https://github.com/a1600012888/PhysDreamer/blob/main/README.md](https://github.com/a1600012888/PhysDreamer/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** inference/configs/carnation.py, velocity/material fields, MPM simulation, scenes

**CHECKED — source account (pass 1):** The README references Gaussian rasterization, warp-mpm and NCLaw. It directs users to released scene, velocity and material fields, including the carnations example and `inference/configs/carnation.py`. [https://github.com/a1600012888/PhysDreamer/blob/main/README.md](https://github.com/a1600012888/PhysDreamer/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare model-estimated properties with real measurements and new force tests.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** Released optimized fields are candidates for simulated responses; they are not measurements of the material properties of the original flower. The supplied README does not establish performance on the House’s cloth bodies. [https://github.com/a1600012888/PhysDreamer/blob/main/README.md](https://github.com/a1600012888/PhysDreamer/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Gaussian rasterizer, warp-mpm, pretrained data and GPU.

**CHECKED — source account (pass 1):** Python environment, compiled rasterizer, pretrained models and external scene data are prerequisites. [https://github.com/a1600012888/PhysDreamer/blob/main/README.md](https://github.com/a1600012888/PhysDreamer/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2024 paper, repository and released scenes.

**CHECKED — source account (pass 1):** The repository links the 2024 preprint and Hugging Face data release. [https://github.com/a1600012888/PhysDreamer/blob/main/README.md](https://github.com/a1600012888/PhysDreamer/blob/main/README.md)


---

# S071 — GameNGen

## Public

**Coordinates:** Google Research and collaborators; August 2024.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Gameplay traces train an action-conditioned neural simulation of Doom.

**Source leads (not all inspected):** [https://gamengen.github.io/](https://gamengen.github.io/)

**CHECKED — source account (pass 2):** Project page credits Dani Valevski, Yaniv Leviathan, Moab Arar and Shlomi Fruchter. [https://gamengen.github.io/](https://gamengen.github.io/)

## Operational

**NOT RETRIEVED — operational record targets:** Training sequences, action labels, generated frames, evaluation trajectories

**CHECKED — source account (pass 2):** RL agent collects action-observation trajectories; Stable Diffusion v1.4 learns next frames conditioned on past observations/actions, with Gaussian context corruption and decoder fine-tuning. [https://gamengen.github.io/](https://gamengen.github.io/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Test object persistence, state drift and divergence from native engine on identical actions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Authors report PSNR 29.4 and near-chance human discrimination of short clips; they explicitly identify autoregressive drift and HUD artifacts. Short-clip ratings do not establish long-run rule equivalence. [https://gamengen.github.io/](https://gamengen.github.io/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Training compute, Doom assets, accelerator inference and display latency.

**CHECKED — source account (pass 2):** Reported >20 FPS on one TPU; data collected by trained RL agent rather than large-scale human play. [https://gamengen.github.io/](https://gamengen.github.io/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2024 paper, demonstrations, related neural simulations.

**CHECKED — source account (pass 2):** Retain training collection and generator as distinct phases of 2024 research. [https://gamengen.github.io/](https://gamengen.github.io/)


---

# S072 — SceneScript

## Public

**Coordinates:** Meta Reality Labs; 2024.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Spatial observations become structured architectural commands.

**Source leads (not all inspected):** [https://github.com/facebookresearch/scenescript](https://github.com/facebookresearch/scenescript)

**CHECKED — source account (pass 2):** README provides inference and visualization code for SceneScript. [https://github.com/facebookresearch/scenescript/blob/main/README.md](https://github.com/facebookresearch/scenescript/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Point clouds, predicted commands, room/door/window representation and evaluation

**CHECKED — source account (pass 2):** Two models use semi-dense Aria point clouds to predict wall, door, window layouts and gravity-aligned labeled boxes. [https://github.com/facebookresearch/scenescript/blob/main/README.md](https://github.com/facebookresearch/scenescript/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate ambiguous occlusions, metric scale and errors between layout grammar and reconstructed room.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The second model is trained on a proprietary dataset; as of 2024-09-17 ASE box annotations were not publicly released per README. [https://github.com/facebookresearch/scenescript/blob/main/README.md](https://github.com/facebookresearch/scenescript/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Scanner data, synthetic training scenes and computational environment.

**CHECKED — source account (pass 2):** Conda environment and CUDA required by torchsparse v2.1; compiling may take up to 30 minutes. [https://github.com/facebookresearch/scenescript/blob/main/README.md](https://github.com/facebookresearch/scenescript/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Paper, model release and benchmark versions.

**CHECKED — source account (pass 2):** Fetched README blob e0ec8102813b3fd7d83697ebfc6aa14d42f64a4c. [https://github.com/facebookresearch/scenescript/blob/main/README.md](https://github.com/facebookresearch/scenescript/blob/main/README.md)


---

# S073 — Video2Game

## Public

**Coordinates:** CVPR; 2024.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Recorded scenes become reconstructed geometry and interactive browser environments.

**Source leads (not all inspected):** [https://video2game.github.io/](https://video2game.github.io/)

**CHECKED — source account (pass 2):** Project credits Xia, Lin, Ma and Wang; reconstructs interactive real scenes from video. [https://video2game.github.io/](https://video2game.github.io/)

## Operational

**NOT RETRIEVED — operational record targets:** Video inputs, reconstruction pipeline, meshes, physics scene and browser demo

**CHECKED — source account (pass 2):** NeRF captures appearance, mesh distills representation for performance, physics module models interaction; browser demos include navigation, coin collection and driving. [https://video2game.github.io/](https://video2game.github.io/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Separate geometry reconstruction fidelity from interaction/collision behavior; compare unseen views.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Inserted interactive objects and precomputed animations are additional construction, not necessarily properties recovered from source video. [https://video2game.github.io/](https://video2game.github.io/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Capture cameras, GPU reconstruction and browser physics/rendering.

**CHECKED — source account (pass 2):** UIUC, Shanghai Jiao Tong and Cornell; browser demo and KITTI-360 scenes. [https://video2game.github.io/](https://video2game.github.io/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2024 paper, dataset and source/demo release.

**CHECKED — source account (pass 2):** Different research project from lovisdotio/video-to-game; 2024 project page and paper linked. [https://video2game.github.io/](https://video2game.github.io/)


---

# S074 — Infinigen

## Public

**Coordinates:** Princeton Vision and Learning Lab; 2023 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Procedural descriptions generate editable 3D environments.

**Source leads (not all inspected):** [https://github.com/princeton-vl/infinigen](https://github.com/princeton-vl/infinigen)

**CHECKED — source account (pass 2):** README distinguishes Infinigen V2, articulated, indoor and natural-world branches. [https://github.com/princeton-vl/infinigen/blob/main/README.md](https://github.com/princeton-vl/infinigen/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Blender generators, seeds, assets, scene configurations and generated ground truth

**CHECKED — source account (pass 2):** Separate documented export-to-simulator and Hello-Room/Hello-World paths support differing asset categories. [https://github.com/princeton-vl/infinigen/blob/main/README.md](https://github.com/princeton-vl/infinigen/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate invalid combinations, repetitive variation and artistic selection hidden behind random seeds.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Do not treat all branches as one capability. Export and procedural quality not independently verified. [https://github.com/princeton-vl/infinigen/blob/main/README.md](https://github.com/princeton-vl/infinigen/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Blender, compute, rendering, storage and asset licenses.

**CHECKED — source account (pass 2):** Hosted documentation, simulator-specific instructions and branch-specific dependencies. [https://github.com/princeton-vl/infinigen/blob/main/README.md](https://github.com/princeton-vl/infinigen/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 release, Infinigen Indoors and later versions.

**CHECKED — source account (pass 2):** README cites Infinite Photorealistic Worlds Using Procedural Generation (CVPR 2023); fetched blob 9941bda4035ac47de11aef6a4cd139b11736693b. [https://github.com/princeton-vl/infinigen/blob/main/README.md](https://github.com/princeton-vl/infinigen/blob/main/README.md)


---

# S075 — AlayaWorld

## Public

**Coordinates:** AlayaLab; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Interactive long-horizon video generation acts as a world-simulation substrate.

**Source leads (not all inspected):** [https://github.com/AlayaLab/AlayaWorld](https://github.com/AlayaLab/AlayaWorld)

**CHECKED — source account (pass 2):** README describes an interactive autoregressive world model with camera control and prompt switching. [https://github.com/AlayaLab/AlayaWorld/blob/main/README.md](https://github.com/AlayaLab/AlayaWorld/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** README, checkpoint, camera controls, prompt change logs and recordings

**CHECKED — source account (pass 2):** Browser reactor demo streams generation, accepts keyboard camera motion and allows mid-rollout prompt changes. [https://github.com/AlayaLab/AlayaWorld/blob/main/README.md](https://github.com/AlayaLab/AlayaWorld/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Verify released capabilities, drift across long runs and responsiveness to altered actions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Authors call the training data release partial; claimed long-horizon consistency must be separated from tested persistence. [https://github.com/AlayaLab/AlayaWorld/blob/main/README.md](https://github.com/AlayaLab/AlayaWorld/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU/weights, streaming stack, hardware constraints and access.

**CHECKED — source account (pass 2):** AR and DMD v1.1 weights and inference/training code listed; actual compute and replay not tested. [https://github.com/AlayaLab/AlayaWorld/blob/main/README.md](https://github.com/AlayaLab/AlayaWorld/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Release and benchmark version history.

**CHECKED — source account (pass 2):** README dates project/report July 8, weights July 16, v1.1 code August 17, browser demo August 20, Stage1 weights September 26, 2026. Blob 957c694eaaea5327443d20d604aba4bfd0c324a6. [https://github.com/AlayaLab/AlayaWorld/blob/main/README.md](https://github.com/AlayaLab/AlayaWorld/blob/main/README.md)


---

# S076 — AlayaRenderer-Flash

## Public

**Coordinates:** AlayaLab; October 2026 (prior register date).  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A faster generative rendering variant targets interactive execution.

**Source leads (not all inspected):** [https://github.com/AlayaLab/AlayaRenderer-Flash](https://github.com/AlayaLab/AlayaRenderer-Flash)

**CHECKED — source account (pass 2):** README describes real-time rendering of albedo, depth, metalness, normals and roughness into styled RGB. [https://github.com/AlayaLab/AlayaRenderer-Flash/blob/main/README.md](https://github.com/AlayaLab/AlayaRenderer-Flash/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Release notes, latency benchmark, weights and example clips

**CHECKED — source account (pass 2):** Four-step distillation from a 50-step teacher, compressed history and lightweight encoder/decoder; SuperTuxKart keyboard control and style switching. [https://github.com/AlayaLab/AlayaRenderer-Flash/blob/main/README.md](https://github.com/AlayaLab/AlayaRenderer-Flash/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Verify release/date and distinguish latency claims from stable interaction; inspect fidelity losses.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Claims indefinite streaming and 30 FPS game loop; reported speed is hardware-specific and not proof of indefinite perceptual consistency. [https://github.com/AlayaLab/AlayaRenderer-Flash/blob/main/README.md](https://github.com/AlayaLab/AlayaRenderer-Flash/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU class, resolution, step count and conditioning requirements.

**CHECKED — source account (pass 2):** Reported 31 FPS on one H200; released SuperTuxKart model and inference code. [https://github.com/AlayaLab/AlayaRenderer-Flash/blob/main/README.md](https://github.com/AlayaLab/AlayaRenderer-Flash/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** AlayaRenderer predecessors and Flash release history.

**CHECKED — source account (pass 2):** Fetched README blob 0d90d4c52a0ed940bab12c0e469f7dd71fe96f29. [https://github.com/AlayaLab/AlayaRenderer-Flash/blob/main/README.md](https://github.com/AlayaLab/AlayaRenderer-Flash/blob/main/README.md)


---

# S077 — The Writer

## Public

**Coordinates:** Pierre Jaquet-Droz and collaborators; Neuchâtel; ca. 1770–74.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Mechanical configuration produces handwriting through an automaton.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Neuchâtel Museum identifies Writer, Draughtsman and Musician as three automata made at La Chaux-de-Fonds from 1768–1774 by Pierre and Henri-Louis Jaquet-Droz and Jean-Frédéric Leschot. [https://www.mahn.ch/en/expositions/automates-jaquet-droz](https://www.mahn.ch/en/expositions/automates-jaquet-droz)

## Operational

**NOT RETRIEVED — operational record targets:** Cam mechanisms, configurable letter sequence, pen and demonstration records

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Museum ordinarily demonstrates mechanical performances; separate videos document mechanisms, but these have not been viewed in this pass. [https://www.mahn.ch/en/expositions/automates-jaquet-droz](https://www.mahn.ch/en/expositions/automates-jaquet-droz)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate maintenance, human preparation and limits of inscription length.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Current museum notice says Writer is out of order owing to a defective part and technical problem; display is not equivalent to functioning execution. [https://www.mahn.ch/en/expositions/automates-jaquet-droz](https://www.mahn.ch/en/expositions/automates-jaquet-droz)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Clockmaking workshop, materials, ink and museum operation.

**CHECKED — source account or excerpt (pass 3):** Repair requires multiple specialists; museum retains the other two working demonstrations. [https://www.mahn.ch/en/expositions/automates-jaquet-droz](https://www.mahn.ch/en/expositions/automates-jaquet-droz)

## Historical

**NOT RETRIEVED — chronological record targets:** Construction, exhibitions, restorations and present museum custody.

**CHECKED — source account or excerpt (pass 3):** After tours across Europe, the trio was given to Neuchâtel on May 1, 1909. [https://www.mahn.ch/en/expositions/automates-jaquet-droz](https://www.mahn.ch/en/expositions/automates-jaquet-droz)


---

# S078 — Ars brevis

## Public

**Coordinates:** Ramon Llull; 1308.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Combinatorial figures organize possible relations among concepts.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** 2023 scholarly article examines Llull's Trinitarian ontology and distinguishes Ars brevis (1308) from Ars generalis ultima (1305). [https://www.mdpi.com/2077-1444/14/7/909](https://www.mdpi.com/2077-1444/14/7/909)

## Operational

**NOT RETRIEVED — operational record targets:** Manuscript/edition, rotating figures, alphabet and rules

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Four figures use letter-coded predicates, questions, subjects, virtues and vices; rules govern combinations. Figure A places nine letters B–K around A. [https://www.mdpi.com/2077-1444/14/7/909](https://www.mdpi.com/2077-1444/14/7/909)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover constraints on valid combinations and distinctions between diagram and actual practice.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The combinatorial procedure is directed toward truth in a theological system; original manuscript and historical user annotations have not been inspected. [https://www.mdpi.com/2077-1444/14/7/909](https://www.mdpi.com/2077-1444/14/7/909)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Manuscript production, copying, theological and institutional context.

**CHECKED — source account or excerpt (pass 3):** Geometric figures and letter-coded categories; material manuscript witnesses remain retrieval targets. [https://www.mdpi.com/2077-1444/14/7/909](https://www.mdpi.com/2077-1444/14/7/909)

## Historical

**NOT RETRIEVED — chronological record targets:** Earlier Arts, 1308 text and later printed editions.

**CHECKED — source account or excerpt (pass 3):** Article traces earlier figures to Tabula generalis (1293–94) and the 1305 work. [https://www.mdpi.com/2077-1444/14/7/909](https://www.mdpi.com/2077-1444/14/7/909)


---

# S079 — Ada Lovelace's Note G

## Public

**Coordinates:** Translation of Luigi Menabrea; 1843.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A proposed calculating engine is described through tabular operations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** York University transcription of the 1843 translated memoir with Lovelace's notes preserves Note G's Bernoulli example. [https://psychclassics.yorku.ca/Lovelace/lovelace.htm](https://psychclassics.yorku.ca/Lovelace/lovelace.htm)

## Operational

**NOT RETRIEVED — operational record targets:** Note G table, Menabrea text, Babbage correspondence and machine drawings

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** The diagram/table tracks engine columns through operations for B7 given B1, B3 and B5, with earlier numbers calculated successively. [https://psychclassics.yorku.ca/Lovelace/lovelace.htm](https://psychclassics.yorku.ca/Lovelace/lovelace.htm)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate competing claims about authorship and the difference between written procedure and executed program.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The table specifies what the engine could calculate, not an observed run. Compare original typesetting, errata and correspondence; no machine execution retrieved. [https://psychclassics.yorku.ca/Lovelace/lovelace.htm](https://psychclassics.yorku.ca/Lovelace/lovelace.htm)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Proposed Analytical Engine, publication and mathematical collaboration.

**CHECKED — source account or excerpt (pass 3):** Variable columns and operation/variable cards are the described apparatus. [https://psychclassics.yorku.ca/Lovelace/lovelace.htm](https://psychclassics.yorku.ca/Lovelace/lovelace.htm)

## Historical

**NOT RETRIEVED — chronological record targets:** 1843 translation, prior engine plans and later reconstructions.

**CHECKED — source account or excerpt (pass 3):** 1843 memoir; later digitized transcription is distinct from its print witness. [https://psychclassics.yorku.ca/Lovelace/lovelace.htm](https://psychclassics.yorku.ca/Lovelace/lovelace.htm)


---

# S080 — Mechanical Turk

## Public

**Coordinates:** Wolfgang von Kempelen; Vienna; 1770.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** An apparently autonomous chess automaton is presented to audiences.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** CHM catalogs Joseph Racknitz's 1789 engraving, accession L062302012, credit Library Company of Philadelphia. [https://www.computerhistory.org/chess/stl-431e1a07e7e40/](https://www.computerhistory.org/chess/stl-431e1a07e7e40/)

**CHECKED — source account or excerpt (pass 3):** CHM preserves an 1834 one-page Philadelphia Masonic Hall playbill, accession L062303075. [https://www.computerhistory.org/chess/doc-431e1a4da5f92/](https://www.computerhistory.org/chess/doc-431e1a4da5f92/)

## Operational

**NOT RETRIEVED — operational record targets:** Cabinet descriptions, contemporary accounts, internal mechanism evidence and exhibition bills

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** The museum account identifies a hidden human chess player as the source of the apparent machine's playing ability. [https://www.computerhistory.org/chess/stl-431e1a07e7e40/](https://www.computerhistory.org/chess/stl-431e1a07e7e40/)

**CHECKED — source account or excerpt (pass 3):** Maelzel marketed demonstrations as touring attractions; the record is advertising rather than observation of the mechanism. [https://www.computerhistory.org/chess/doc-431e1a4da5f92/](https://www.computerhistory.org/chess/doc-431e1a4da5f92/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare public claims of automation with evidence of concealed human operators.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Engraving is not an authenticated internal engineering drawing; historical spectators' competing explanations remain to be retrieved. [https://www.computerhistory.org/chess/stl-431e1a07e7e40/](https://www.computerhistory.org/chess/stl-431e1a07e7e40/)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The exhibit record dates Maelzel's acquisition approximately 1807 and US arrival 1826; compare newspaper and travel records. [https://www.computerhistory.org/chess/doc-431e1a4da5f92/](https://www.computerhistory.org/chess/doc-431e1a4da5f92/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Court patronage, touring logistics, cabinet and human expertise.

**CHECKED — source account or excerpt (pass 3):** Printed visual record survives; the actual apparatus and operator's working conditions are separate evidence targets. [https://www.computerhistory.org/chess/stl-431e1a07e7e40/](https://www.computerhistory.org/chess/stl-431e1a07e7e40/)

**CHECKED — source account or excerpt (pass 3):** Library Company of Philadelphia owns the playbill. [https://www.computerhistory.org/chess/doc-431e1a4da5f92/](https://www.computerhistory.org/chess/doc-431e1a4da5f92/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1770 debut, later owners, disclosures and destruction.

**CHECKED — source account or excerpt (pass 3):** Museum dates Kempelen's automaton to 1770. [https://www.computerhistory.org/chess/stl-431e1a07e7e40/](https://www.computerhistory.org/chess/stl-431e1a07e7e40/)

**CHECKED — source account or excerpt (pass 3):** The machine toured Europe and America following acquisition from Kempelen's son. [https://www.computerhistory.org/chess/doc-431e1a4da5f92/](https://www.computerhistory.org/chess/doc-431e1a4da5f92/)


---

# S081 — Chronophotographic gun

## Public

**Coordinates:** Étienne-Jules Marey; Paris; 1882.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Sequential photographic observations are captured in a compact instrument.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Modern reference account dates the photographic gun to 1882 and identifies Marey's article in La Nature no. 464. [https://www.canonreferences.com/alandala/marey-chronophotography](https://www.canonreferences.com/alandala/marey-chronophotography)

## Operational

**NOT RETRIEVED — operational record targets:** Surviving instrument, plate layout, mechanism description and photographs

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** A rotating glass plate takes 12 images per second; reported exposure 1/720 second. [https://www.canonreferences.com/alandala/marey-chronophotography](https://www.canonreferences.com/alandala/marey-chronophotography)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate exposure constraints, image blur and differences from later reconstructions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The reference locates construction in Naples in early 1882, rather than the inherited Paris coordinate. Original article and museum artifact should be compared; this is a secondary account. [https://www.canonreferences.com/alandala/marey-chronophotography](https://www.canonreferences.com/alandala/marey-chronophotography)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Optics, photographic chemistry, daylight and workshop manufacture.

**CHECKED — source account or excerpt (pass 3):** Circular or octagonal glass plate and shutter; engraving locates the plate box. [https://www.canonreferences.com/alandala/marey-chronophotography](https://www.canonreferences.com/alandala/marey-chronophotography)

## Historical

**NOT RETRIEVED — chronological record targets:** 1882 introduction and subsequent chronophotography.

**CHECKED — source account or excerpt (pass 3):** Account dates Academy announcement March 13 and La Nature article April 22, 1882; paper film 1888 and celluloid 1889. [https://www.canonreferences.com/alandala/marey-chronophotography](https://www.canonreferences.com/alandala/marey-chronophotography)


---

# S082 — Physiological Station

## Public

**Coordinates:** Étienne-Jules Marey; Bois de Boulogne, Paris; 1882 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Motion is recorded and diagrammed in a specialized experimental setting.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Cinémathèque française presents a 27:31 silent selection of 70 Marey films, 1889–1904. [https://www.cinematheque.fr/henri/film/113597-films-chrono-photographiques-etienne-jules-marey-1889-1904/](https://www.cinematheque.fr/henri/film/113597-films-chrono-photographiques-etienne-jules-marey-1889-1904/)

## Operational

**NOT RETRIEVED — operational record targets:** Station plans, track, clothing markers, photographic plates and lab publications

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Station inaugurated on edge of Bois de Boulogne in 1882; disk shutter and glass plate record human/animal motion; catalog includes locomotion, gymnastics, falling animals and speech photographs. [https://www.cinematheque.fr/henri/film/113597-films-chrono-photographiques-etienne-jules-marey-1889-1904/](https://www.cinematheque.fr/henri/film/113597-films-chrono-photographiques-etienne-jules-marey-1889-1904/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover participant selection and experimental artifacts; compare controlled motion to ordinary movement.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The 70-film selection is a modern editorial construction, not the complete laboratory record or original viewing sequence. [https://www.cinematheque.fr/henri/film/113597-films-chrono-photographiques-etienne-jules-marey-1889-1904/](https://www.cinematheque.fr/henri/film/113597-films-chrono-photographiques-etienne-jules-marey-1889-1904/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Research grounds, equipment, funding and participant labor.

**CHECKED — source account or excerpt (pass 3):** Since 1995 the institution has digitized/restored/reanimated over 400 fragile nitrate films, with Cinarchives and Jean-Pierre Neyrac involved. [https://www.cinematheque.fr/henri/film/113597-films-chrono-photographiques-etienne-jules-marey-1889-1904/](https://www.cinematheque.fr/henri/film/113597-films-chrono-photographiques-etienne-jules-marey-1889-1904/)

## Historical

**NOT RETRIEVED — chronological record targets:** Station founding, later publications and museum collections.

**CHECKED — source account or excerpt (pass 3):** Laurent Mannoni selected the surviving footage for this presentation; separate acquisition/restoration histories remain open. [https://www.cinematheque.fr/henri/film/113597-films-chrono-photographiques-etienne-jules-marey-1889-1904/](https://www.cinematheque.fr/henri/film/113597-films-chrono-photographiques-etienne-jules-marey-1889-1904/)


---

# S083 — Glass Harmonica

## Public

**Coordinates:** Benjamin Franklin; London; 1761.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A rotating glass apparatus creates a repertoire of tones.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Smithsonian Lemelson Center dates Franklin's glass armonica to 1761. [https://invention.si.edu/invention-stories/benjamin-franklins-inventions](https://invention.si.edu/invention-stories/benjamin-franklins-inventions)

## Operational

**NOT RETRIEVED — operational record targets:** Instrument construction, glass bowls, pedal, scores and correspondence

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Glassblower Charles James made nested tuned bowls mounted with cork on an iron rod; a pedal rotates the assembly, allowing simultaneous notes. [https://invention.si.edu/invention-stories/benjamin-franklins-inventions](https://invention.si.edu/invention-stories/benjamin-franklins-inventions)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate tuning, maintenance, performer difficulties and claims about health or sound.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The pictured object is a 1761–62-style reproduction, not the original; comparison to Franklin's letter and original instruments remains open. [https://invention.si.edu/invention-stories/benjamin-franklins-inventions](https://invention.si.edu/invention-stories/benjamin-franklins-inventions)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Glass manufacture, workshop, concert rooms and performer technique.

**CHECKED — source account or excerpt (pass 3):** London glassmaking, thickness and diameter determine pitch without added water. [https://invention.si.edu/invention-stories/benjamin-franklins-inventions](https://invention.si.edu/invention-stories/benjamin-franklins-inventions)

## Historical

**NOT RETRIEVED — chronological record targets:** Franklin design, subsequent instruments and repertoire.

**CHECKED — source account or excerpt (pass 3):** Derived from musical glasses; reproduction is based on an original in Franklin Institute's Frankliniana collection. [https://invention.si.edu/invention-stories/benjamin-franklins-inventions](https://invention.si.edu/invention-stories/benjamin-franklins-inventions)


---

# S084 — The Ultimate Display

## Public

**Coordinates:** Ivan Sutherland; IFIP Congress; 1965.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A proposed display makes virtual objects capable of physical interaction.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Bruce Sterling's 2009 republication of Sutherland's IFIP 1965 pp. 506–508 essay includes editorial parenthetical commentary. [https://www.wired.com/2009/09/augmented-reality-the-ultimate-display-by-ivan-sutherland-1965/](https://www.wired.com/2009/09/augmented-reality-the-ultimate-display-by-ivan-sutherland-1965/)

## Operational

**NOT RETRIEVED — operational record targets:** Conference paper and conceptual examples

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Sutherland proposes computerized displays to learn unfamiliar forces and transformations; concludes with a hypothetical room where represented objects have physical consequences. [https://www.wired.com/2009/09/augmented-reality-the-ultimate-display-by-ivan-sutherland-1965/](https://www.wired.com/2009/09/augmented-reality-the-ultimate-display-by-ivan-sutherland-1965/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish speculative ultimate display from contemporary demonstrated hardware.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The room is a proposal, not evidence of implemented matter control. Sterling's later analogies must not be attributed to Sutherland. [https://www.wired.com/2009/09/augmented-reality-the-ultimate-display-by-ivan-sutherland-1965/](https://www.wired.com/2009/09/augmented-reality-the-ultimate-display-by-ivan-sutherland-1965/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** 1965 graphics systems, computing resources and input devices.

**CHECKED — source account or excerpt (pass 3):** Information Processing Techniques Office, ARPA; computer displays and kinesthetic simulation are proposed. [https://www.wired.com/2009/09/augmented-reality-the-ultimate-display-by-ivan-sutherland-1965/](https://www.wired.com/2009/09/augmented-reality-the-ultimate-display-by-ivan-sutherland-1965/)

## Historical

**NOT RETRIEVED — chronological record targets:** Sketchpad antecedents, 1965 paper and later HMD projects.

**CHECKED — source account or excerpt (pass 3):** The text cites Knowlton's computer movies and Sketchpad; the 2009 publication is a later reception witness. [https://www.wired.com/2009/09/augmented-reality-the-ultimate-display-by-ivan-sutherland-1965/](https://www.wired.com/2009/09/augmented-reality-the-ultimate-display-by-ivan-sutherland-1965/)


---

# S085 — Sword of Damocles

## Public

**Coordinates:** Ivan Sutherland and Bob Sproull; Harvard; 1968.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Head-tracked generated geometry becomes a spatial display.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Sutherland's AFIPS paper was published December 9, 1968, pp. 757–764. [https://doi.org/10.1145/1476589.1476686](https://doi.org/10.1145/1476589.1476686)

## Operational

**NOT RETRIEVED — operational record targets:** HMD apparatus, mechanical tracker, graphics and demo record

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** The display presents perspective imagery updated according to head movement; binocular stereoscopy is treated as less decisive than movement-contingent change. [https://doi.org/10.1145/1476589.1476686](https://doi.org/10.1145/1476589.1476686)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate field-of-view, registration, physical burden and hardware limitations.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The paper abstract states a perceptual design principle, not that the prototype achieved perfect real-world correspondence; full engineering tests not retrieved. [https://doi.org/10.1145/1476589.1476686](https://doi.org/10.1145/1476589.1476686)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Ceiling suspension, tracking equipment, computer and user movement.

**CHECKED — source account or excerpt (pass 3):** Retinal image, head tracking and display geometry; the abstract does not specify exact hardware dimensions. [https://doi.org/10.1145/1476589.1476686](https://doi.org/10.1145/1476589.1476686)

## Historical

**NOT RETRIEVED — chronological record targets:** 1968 paper, prototype and later reconstruction.

**CHECKED — source account or excerpt (pass 3):** Conference paper predates later Sword of Damocles naming accounts; collaborator and prototype records remain open. [https://doi.org/10.1145/1476589.1476686](https://doi.org/10.1145/1476589.1476686)


---

# S086 — Personal Dynamic Media

## Public

**Coordinates:** Alan Kay and Adele Goldberg; Xerox PARC; 1977.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A computer is proposed as a dynamic metamedium.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Kay and Goldberg, Computer 10(3), March 1977, pp. 31–41, DOI 10.1109/C-M.1977.217672. [https://ieeexplore.ieee.org/document/1646405/](https://ieeexplore.ieee.org/document/1646405/)

## Operational

**NOT RETRIEVED — operational record targets:** 1977 article, Dynabook diagrams, Smalltalk examples

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Smalltalk interim Dynabooks support programming, editable memory, text editing, drawing, animation and music. [https://ieeexplore.ieee.org/document/1646405/](https://ieeexplore.ieee.org/document/1646405/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Separate future educational vision from actually available systems and user studies.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The authors distinguish working interim machines from the notebook-sized device they envision. Universal ownership is a design aspiration, not demonstrated deployment. [https://ieeexplore.ieee.org/document/1646405/](https://ieeexplore.ieee.org/document/1646405/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** PARC hardware, research support, schools and children’s access.

**CHECKED — source account or excerpt (pass 3):** Learning Research Group, Xerox PARC; small computers with software media facilities. [https://ieeexplore.ieee.org/document/1646405/](https://ieeexplore.ieee.org/document/1646405/)

## Historical

**NOT RETRIEVED — chronological record targets:** Dynabook concept, Smalltalk work and 1977 publication.

**CHECKED — source account or excerpt (pass 3):** Publication March 31, 1977; earlier technical reports and hardware versions remain targets. [https://ieeexplore.ieee.org/document/1646405/](https://ieeexplore.ieee.org/document/1646405/)


---

# S087 — Smalltalk-72 / Learning Research Group

## Public

**Coordinates:** Xerox PARC; 1970s.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Programming and media creation coexist in an interactive environment.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Alan Kay's retrospective The early history of Smalltalk, ACM SIGPLAN Notices 28(3), 1993, pp. 69–95. [https://doi.org/10.1145/155360.155364](https://doi.org/10.1145/155360.155364)

**CHECKED — source account or excerpt (pass 3):** Computer History Museum oral history of Dan Ingalls, interviewed April 10, 2017, catalog X8167.2017; video posted 2022. [https://www.youtube.com/watch?v=EMwHeqQZgFw](https://www.youtube.com/watch?v=EMwHeqQZgFw)

## Operational

**NOT RETRIEVED — operational record targets:** Language manuals, source, Alto/Smalltalk demos and participant programs

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Retrospective connects interactive time-sharing, graphics, pointing, simulation languages, and personal object-oriented systems. [https://doi.org/10.1145/155360.155364](https://doi.org/10.1145/155360.155364)

**CHECKED — source account or excerpt (pass 3):** Museum description states Ingalls implemented Kay's one-page language design in BASIC and later on the Alto; subsequent iterations used BitBlt and bytecode interpretation. [https://www.youtube.com/watch?v=EMwHeqQZgFw](https://www.youtube.com/watch?v=EMwHeqQZgFw)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate platform and language changes; compare researcher demos with novice use.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The account is retrospective by a participant, not the 1972 implementation itself; compare with Ingalls's accounts and surviving code. [https://doi.org/10.1145/155360.155364](https://doi.org/10.1145/155360.155364)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Oral history description is retrospective; original BASIC listing and Alto code not retrieved. Later Squeak and browser restorations must be distinguished from original versions. [https://www.youtube.com/watch?v=EMwHeqQZgFw](https://www.youtube.com/watch?v=EMwHeqQZgFw)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Alto computers, display/mouse, memory and school deployments.

**CHECKED — source account or excerpt (pass 3):** ARPA research milieu and changing hardware economics described by Kay. [https://doi.org/10.1145/155360.155364](https://doi.org/10.1145/155360.155364)

**CHECKED — source account or excerpt (pass 3):** Xerox PARC Learning Research Group; Alto microcode and later browser-based Lively Kernel. [https://www.youtube.com/watch?v=EMwHeqQZgFw](https://www.youtube.com/watch?v=EMwHeqQZgFw)

## Historical

**NOT RETRIEVED — chronological record targets:** Smalltalk-72, subsequent versions and LRG documentation.

**CHECKED — source account or excerpt (pass 3):** Published March 1993; original Smalltalk-72 materials remain to be examined. [https://doi.org/10.1145/155360.155364](https://doi.org/10.1145/155360.155364)

**CHECKED — source account or excerpt (pass 3):** Museum records versions 72, 74, 76, 78 and 80; later Squeak influenced Etoys and Scratch. [https://www.youtube.com/watch?v=EMwHeqQZgFw](https://www.youtube.com/watch?v=EMwHeqQZgFw)


---

# S088 — Adventure cave maps

## Public

**Coordinates:** William Crowther; mid-1970s.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Surveyed cave relationships inform a textual computational world.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Inform Designer's Manual describes Crowther's cave exploration and computer-plotter map work. [https://inform-fiction.ifarchive.org/manual/html/s46.html](https://inform-fiction.ifarchive.org/manual/html/s46.html)

## Operational

**NOT RETRIEVED — operational record targets:** Cave survey maps, original source, locations and transcripts

**CHECKED — source account (pass 2):** Textual Adventure represents the Bedquilt cave area, with geological detail, parser and turn-based exploration. [https://inform-fiction.ifarchive.org/manual/html/s46.html](https://inform-fiction.ifarchive.org/manual/html/s46.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare actual cave topology with invented geography and later Woods additions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Retrospective account quotes Crowther explaining his desire to create fantasy for his children. Actual survey notebooks and program coordinates not yet retrieved; not all geography corresponds to real cave. [https://inform-fiction.ifarchive.org/manual/html/s46.html](https://inform-fiction.ifarchive.org/manual/html/s46.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Caving practice, maps, PDP-10 and network access.

**CHECKED — source account (pass 2):** Caving group, plotters and PDP-10 time-sharing culture. [https://inform-fiction.ifarchive.org/manual/html/s46.html](https://inform-fiction.ifarchive.org/manual/html/s46.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Cave surveys, Crowther program and recovered source versions.

**CHECKED — source account (pass 2):** The account attributes the source program to c.1975 and describes earlier cave surveys. [https://inform-fiction.ifarchive.org/manual/html/s46.html](https://inform-fiction.ifarchive.org/manual/html/s46.html)


---

# S089 — Zork

## Public

**Coordinates:** MIT Laboratory for Computer Science; 1977–79.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A textual environment supports persistent state and operations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** MIT Distinctive Collections releases 1977 Zork source from Tapes of Tech Square MC-0741, swh:1:dir:ab9e2babe84cfc909c64d66291b96bb6b9d8ca15. [https://github.com/MITDDC/zork](https://github.com/MITDDC/zork)

## Operational

**NOT RETRIEVED — operational record targets:** MDL source, object tables, parser and play transcripts

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Files extracted from tape include compiled binaries and later decrypted versions of act2.27 and dung.56; original timestamps in tree.txt. [https://github.com/MITDDC/zork](https://github.com/MITDDC/zork)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate parser limitations, alternate solutions and later commercial changes.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** zork.log was withheld to protect named players' privacy. Decrypted files are modern additions, not byte-identical historical originals. [https://github.com/MITDDC/zork](https://github.com/MITDDC/zork)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** PDP-10, network access, development and distribution.

**CHECKED — source account or excerpt (pass 3):** DDC archivist Joe Carrano; MIT No Attribution License to extent rights held by MIT. [https://github.com/MITDDC/zork](https://github.com/MITDDC/zork)

## Historical

**NOT RETRIEVED — chronological record targets:** MIT Dungeon, Infocom adaptations and source preservation.

**CHECKED — source account or excerpt (pass 3):** Repository credits Tim Anderson, Marc Blank, Bruce Daniels and Dave Lebling; Lars Brinkhoff helped extraction. [https://github.com/MITDDC/zork](https://github.com/MITDDC/zork)


---

# S090 — Afternoon, a story

## Public

**Coordinates:** Michael Joyce; Storyspace; 1987–90.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Conditional hypertext passages depend on traversal.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Electronic Literature Lab exhibition documents editions of afternoon from 1987 to 2016. [https://dtc-wsuv.org/afternoon-with-afternoon/index.html](https://dtc-wsuv.org/afternoon-with-afternoon/index.html)

**CHECKED — source account or excerpt (pass 3):** Harry Ransom Center finding aid identifies Michael Joyce papers, Series I, container 1.1, handwritten afternoon manuscript pages 1978–87. [https://norman.hrc.utexas.edu/fasearch/findingAid.cfm?eadid=00743](https://norman.hrc.utexas.edu/fasearch/findingAid.cfm?eadid=00743)

## Operational

**NOT RETRIEVED — operational record targets:** Storyspace file, links, guard conditions and edition metadata

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Early Riverrun versions use Storyspace 3.3; third edition shows 539 spaces and 950 links; later screens consolidate counts. [https://dtc-wsuv.org/afternoon-with-afternoon/index.html](https://dtc-wsuv.org/afternoon-with-afternoon/index.html)

**CHECKED — source account or excerpt (pass 3):** Container 1.2 holds German translation records (1998), 1.3 Italian (1993). [https://norman.hrc.utexas.edu/fasearch/findingAid.cfm?eadid=00743](https://norman.hrc.utexas.edu/fasearch/findingAid.cfm?eadid=00743)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare inaccessible passages, software migrations and reader accounts.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Exhibition researcher lacked access to first two editions and cannot identify the origin of the split loading screen. Later editions change links, fonts and text. [https://dtc-wsuv.org/afternoon-with-afternoon/index.html](https://dtc-wsuv.org/afternoon-with-afternoon/index.html)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The catalog inventories records; neither manuscript pages nor actual variants were viewed. [https://norman.hrc.utexas.edu/fasearch/findingAid.cfm?eadid=00743](https://norman.hrc.utexas.edu/fasearch/findingAid.cfm?eadid=00743)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Macintosh/software access, disk distribution and interface constraints.

**CHECKED — source account or excerpt (pass 3):** Macintosh 512E or above for one early edition; exhibition notes its 1986 price of $2,000; floppy, CD and USB manifestations. [https://dtc-wsuv.org/afternoon-with-afternoon/index.html](https://dtc-wsuv.org/afternoon-with-afternoon/index.html)

**CHECKED — source account or excerpt (pass 3):** Physical containers at Harry Ransom Center; request needed to inspect holdings. [https://norman.hrc.utexas.edu/fasearch/findingAid.cfm?eadid=00743](https://norman.hrc.utexas.edu/fasearch/findingAid.cfm?eadid=00743)

## Historical

**NOT RETRIEVED — chronological record targets:** Early demonstrations, 1990 publication and subsequent versions.

**CHECKED — source account or excerpt (pass 3):** 1987 first edition; 1989 third; 1990 fourth; 2016 thirteenth. Do not collapse copyright and release dates. [https://dtc-wsuv.org/afternoon-with-afternoon/index.html](https://dtc-wsuv.org/afternoon-with-afternoon/index.html)

**CHECKED — source account or excerpt (pass 3):** The manuscript range precedes electronic publication in 1987. [https://norman.hrc.utexas.edu/fasearch/findingAid.cfm?eadid=00743](https://norman.hrc.utexas.edu/fasearch/findingAid.cfm?eadid=00743)


---

# S091 — The Garden of Forking Paths

## Public

**Coordinates:** Jorge Luis Borges; Buenos Aires; 1941.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A literary narrative investigates divergent temporal histories.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Steven Boldy's Companion chapter identifies the 1941 Garden of Forking Paths collection as Part I of Fictions. [https://www.cambridge.org/core/books/abs/companion-to-jorge-luis-borges/fictions-part-i-the-garden-of-forking-paths-1941/E2DA82ED7656E1629FD8102A88679F0C](https://www.cambridge.org/core/books/abs/companion-to-jorge-luis-borges/fictions-part-i-the-garden-of-forking-paths-1941/E2DA82ED7656E1629FD8102A88679F0C)

## Operational

**NOT RETRIEVED — operational record targets:** First edition, narrative passages, translation and manuscript records

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** The chapter's accessible summary begins with Pierre Menard and its 1939 composition context; not the full story or its manuscript. [https://www.cambridge.org/core/books/abs/companion-to-jorge-luis-borges/fictions-part-i-the-garden-of-forking-paths-1941/E2DA82ED7656E1629FD8102A88679F0C](https://www.cambridge.org/core/books/abs/companion-to-jorge-luis-borges/fictions-part-i-the-garden-of-forking-paths-1941/E2DA82ED7656E1629FD8102A88679F0C)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate differences between textual alternatives and actual fixed reading sequence; compare translations.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** A collection title and its eponymous story are separate objects. This retrieved chapter metadata is not evidence of the full branching-time argument. [https://www.cambridge.org/core/books/abs/companion-to-jorge-luis-borges/fictions-part-i-the-garden-of-forking-paths-1941/E2DA82ED7656E1629FD8102A88679F0C](https://www.cambridge.org/core/books/abs/companion-to-jorge-luis-borges/fictions-part-i-the-garden-of-forking-paths-1941/E2DA82ED7656E1629FD8102A88679F0C)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publishing, language, literary reception and historical context.

**CHECKED — source account or excerpt (pass 3):** Cambridge University Press online chapter, March 7, 2023. [https://www.cambridge.org/core/books/abs/companion-to-jorge-luis-borges/fictions-part-i-the-garden-of-forking-paths-1941/E2DA82ED7656E1629FD8102A88679F0C](https://www.cambridge.org/core/books/abs/companion-to-jorge-luis-borges/fictions-part-i-the-garden-of-forking-paths-1941/E2DA82ED7656E1629FD8102A88679F0C)

## Historical

**NOT RETRIEVED — chronological record targets:** 1941 publication and later collected editions.

**CHECKED — source account or excerpt (pass 3):** Locate 1941 Spanish edition, later Ficciones editions, English translation and Ellery Queen publication separately. [https://www.cambridge.org/core/books/abs/companion-to-jorge-luis-borges/fictions-part-i-the-garden-of-forking-paths-1941/E2DA82ED7656E1629FD8102A88679F0C](https://www.cambridge.org/core/books/abs/companion-to-jorge-luis-borges/fictions-part-i-the-garden-of-forking-paths-1941/E2DA82ED7656E1629FD8102A88679F0C)


---

# S092 — The Burning of the Abominable House

## Public

**Coordinates:** Italo Calvino; 1970s.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A finite set of deeds and characters becomes a combinatorial investigation.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Ollie Palmer's dissertation cites Esther Calvino's account of the IBM request and 1973 Paris composition. [https://phd.olliepalmer.com/1_Chapters/ch2/](https://phd.olliepalmer.com/1_Chapters/ch2/)

**CHECKED — source account or excerpt (pass 3):** Online English transcription of Calvino's story. [https://www.ruanyifeng.com/calvino/2008/12/the_burning_of_the_abominable_house_en.html](https://www.ruanyifeng.com/calvino/2008/12/the_burning_of_the_abominable_house_en.html)

## Operational

**NOT RETRIEVED — operational record targets:** Published text, enumeration, translations and notes on constraints

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Calvino manually performed combinatorial operations; planned Oulipo publication instead became Italian Playboy publication. [https://phd.olliepalmer.com/1_Chapters/ch2/](https://phd.olliepalmer.com/1_Chapters/ch2/)

**CHECKED — source account or excerpt (pass 3):** Narrator revises flowchart and excludes incompatible combinations; the surviving index is used to reconstruct a missing account. [https://www.ruanyifeng.com/calvino/2008/12/the_burning_of_the_abominable_house_en.html](https://www.ruanyifeng.com/calvino/2008/12/the_burning_of_the_abominable_house_en.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Verify exact original publication, character names, prohibited assignments and numerical calculations.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Access to computation was difficult; a text about computer operations was composed by human calculation. [https://phd.olliepalmer.com/1_Chapters/ch2/](https://phd.olliepalmer.com/1_Chapters/ch2/)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Narrator distinguishes reconstructing information from putting evil in order; authorship of the surviving record remains doubtful. [https://www.ruanyifeng.com/calvino/2008/12/the_burning_of_the_abominable_house_en.html](https://www.ruanyifeng.com/calvino/2008/12/the_burning_of_the_abominable_house_en.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Literary publication, translation and computation resources.

**CHECKED — source account or excerpt (pass 3):** Paris in 1973, IBM request, limited data-processing access; cited retrospective account, original letter not retrieved. [https://phd.olliepalmer.com/1_Chapters/ch2/](https://phd.olliepalmer.com/1_Chapters/ch2/)

**CHECKED — source account or excerpt (pass 3):** Online transcription, edition and rights provenance require verification. [https://www.ruanyifeng.com/calvino/2008/12/the_burning_of_the_abominable_house_en.html](https://www.ruanyifeng.com/calvino/2008/12/the_burning_of_the_abominable_house_en.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Source editions, combinatorial criticism and adaptations.

**CHECKED — source account or excerpt (pass 3):** 1973 publication layer; dissertation recounts editor's note. [https://phd.olliepalmer.com/1_Chapters/ch2/](https://phd.olliepalmer.com/1_Chapters/ch2/)

**CHECKED — source account or excerpt (pass 3):** 1973 text in later English translation and online transcription. [https://www.ruanyifeng.com/calvino/2008/12/the_burning_of_the_abominable_house_en.html](https://www.ruanyifeng.com/calvino/2008/12/the_burning_of_the_abominable_house_en.html)


---

# S093 — Life A User's Manual

## Public

**Coordinates:** Georges Perec; Paris; 1978.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A building plan and formal traversal rules organize a novel.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Secondary book account lists Hachette, Paris, 1978, and 99 chapters for 100 rooms. [https://literatureatlas.com/strange-book/life-a-users-manual/](https://literatureatlas.com/strange-book/life-a-users-manual/)

## Operational

**NOT RETRIEVED — operational record targets:** Apartment grid, knight's tour, chapter text and constraint tables

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** A knight's tour determines the chapter sequence across a 10×10 building; 42 lists distribute contents using 21 Graeco-Latin squares. [https://literatureatlas.com/strange-book/life-a-users-manual/](https://literatureatlas.com/strange-book/life-a-users-manual/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate missing square, clinamen and deviations between tables and published chapters.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The missing chapter and Gap/Wrong lists interrupt the scheme. Article points to Perec's Four Figures and Bellos's biography; neither is retrieved here. [https://literatureatlas.com/strange-book/life-a-users-manual/](https://literatureatlas.com/strange-book/life-a-users-manual/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Writing materials, publishing and Oulipo collaboration.

**CHECKED — source account or excerpt (pass 3):** Printed novel with index, chronology and building plan; English translation by David Bellos, 1987. [https://literatureatlas.com/strange-book/life-a-users-manual/](https://literatureatlas.com/strange-book/life-a-users-manual/)

## Historical

**NOT RETRIEVED — chronological record targets:** Drafts, 1978 novel, later Cahier publication.

**CHECKED — source account or excerpt (pass 3):** Account identifies 11 rue Simon-Crubellier as fictive address, original edition 1978; preparatory documents remain separate. [https://literatureatlas.com/strange-book/life-a-users-manual/](https://literatureatlas.com/strange-book/life-a-users-manual/)


---

# S094 — Cahier des charges de La Vie mode d'emploi

## Public

**Coordinates:** Georges Perec; published 1993.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** The preparatory constraints of a literary work become inspectable.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** BnF notice FRBNF35606868, Cahier des charges, edited by Hans Hartje, Bernard Magné and Jacques Neefs, CNRS/Zulma 1993. [https://catalogue.bnf.fr/ark%3A/12148/cb35606868c](https://catalogue.bnf.fr/ark%3A/12148/cb35606868c)

**CHECKED — source account or excerpt (pass 3):** Publisher record calls it a complete edition of preparatory dossier, published October 1, 1993. [https://www.cnrseditions.fr/catalogue/arts-et-essais-litteraires/le-cahier-des-charges-de-la-vie-mode-demploi/](https://www.cnrseditions.fr/catalogue/arts-et-essais-litteraires/le-cahier-des-charges-de-la-vie-mode-demploi/)

## Operational

**NOT RETRIEVED — operational record targets:** Cahier tables, charts, chapter correspondences and editor notes

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Facsimile of manuscript with transcription facing it; bibliography pp. 301–303. [https://catalogue.bnf.fr/ark%3A/12148/cb35606868c](https://catalogue.bnf.fr/ark%3A/12148/cb35606868c)

**CHECKED — source account or excerpt (pass 3):** Color facsimile plus transcription; interpretive introduction separate from original manuscript. [https://www.cnrseditions.fr/catalogue/arts-et-essais-litteraires/le-cahier-des-charges-de-la-vie-mode-demploi/](https://www.cnrseditions.fr/catalogue/arts-et-essais-litteraires/le-cahier-des-charges-de-la-vie-mode-demploi/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate changes between notebook and final book; distinguish author marks from editorial additions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The catalog gives 303 pages and 31 cm; publisher lists 304 pages and a different format, so inspect copies rather than collapse these descriptions. [https://catalogue.bnf.fr/ark%3A/12148/cb35606868c](https://catalogue.bnf.fr/ark%3A/12148/cb35606868c)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher says 304 pages and 21 × 29 cm, BnF says 303 and 31 cm. No physical collation performed. [https://www.cnrseditions.fr/catalogue/arts-et-essais-litteraires/le-cahier-des-charges-de-la-vie-mode-demploi/](https://www.cnrseditions.fr/catalogue/arts-et-essais-litteraires/le-cahier-des-charges-de-la-vie-mode-demploi/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Manuscript archive, publication and permissions.

**CHECKED — source account or excerpt (pass 3):** ISBN 2-271-05087-1 and 2-909031-32-2; Richelieu shelf 4-FAC SIM-1043, reproduction conditional. [https://catalogue.bnf.fr/ark%3A/12148/cb35606868c](https://catalogue.bnf.fr/ark%3A/12148/cb35606868c)

**CHECKED — source account or excerpt (pass 3):** EAN 9782271050878; listed price €53.50 at retrieval. [https://www.cnrseditions.fr/catalogue/arts-et-essais-litteraires/le-cahier-des-charges-de-la-vie-mode-demploi/](https://www.cnrseditions.fr/catalogue/arts-et-essais-litteraires/le-cahier-des-charges-de-la-vie-mode-demploi/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1978 novel and 1993 critical publication.

**CHECKED — source account or excerpt (pass 3):** Printed posthumous edition in Collection Manuscrits, 1993. [https://catalogue.bnf.fr/ark%3A/12148/cb35606868c](https://catalogue.bnf.fr/ark%3A/12148/cb35606868c)

**CHECKED — source account or excerpt (pass 3):** CNRS editions and Zulma publication; manuscript and editorial apparatus have different dates. [https://www.cnrseditions.fr/catalogue/arts-et-essais-litteraires/le-cahier-des-charges-de-la-vie-mode-demploi/](https://www.cnrseditions.fr/catalogue/arts-et-essais-litteraires/le-cahier-des-charges-de-la-vie-mode-demploi/)


---

# S095 — The Castle of Crossed Destinies

## Public

**Coordinates:** Italo Calvino; 1969–73.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Tarot imagery is used as a shared vocabulary of stories.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Publisher's retrospective catalog lists 1969 Tarots, 168 pages, with texts by Calvino and Sergio Samek Ludovici. [https://www.francomariaricci.com/en/books/tarots](https://www.francomariaricci.com/en/books/tarots)

**CHECKED — source account or excerpt (pass 3):** Open British National Bibliography GB7716098 catalogs 1977 London edition, William Weaver translator. [https://www.obnb.uk/p7378387-the-castle-of-crossed-destinies](https://www.obnb.uk/p7378387-the-castle-of-crossed-destinies)

## Operational

**NOT RETRIEVED — operational record targets:** Tarot layouts, editions, illustrations and text

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Reproduced Visconti tarot cards in original scale/color accompany Calvino's text and historical essay. [https://www.francomariaricci.com/en/books/tarots](https://www.francomariaricci.com/en/books/tarots)

**CHECKED — source account or excerpt (pass 3):** Title verso records pp. 3–48 originally appeared in Franco Maria Ricci's tarot volume. [https://www.obnb.uk/p7378387-the-castle-of-crossed-destinies](https://www.obnb.uk/p7378387-the-castle-of-crossed-destinies)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare different readings of the same card; locate variants across editions and decks.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher's visual inspiration narrative does not establish how each card arrangement was composed; typescripts and later tavern section remain open. [https://www.francomariaricci.com/en/books/tarots](https://www.francomariaricci.com/en/books/tarots)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** 1976 US and 1977 UK editions differ in publication history from 1969/1973 Italian works; plate/layout comparison not performed. [https://www.obnb.uk/p7378387-the-castle-of-crossed-destinies](https://www.obnb.uk/p7378387-the-castle-of-crossed-destinies)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Card reproduction, book layout and translation.

**CHECKED — source account or excerpt (pass 3):** Illustrated book; English and French editions listed. [https://www.francomariaricci.com/en/books/tarots](https://www.francomariaricci.com/en/books/tarots)

**CHECKED — source account or excerpt (pass 3):** ISBN 0436082217, preliminary nine pages, 129 pages and eight pages of plates. [https://www.obnb.uk/p7378387-the-castle-of-crossed-destinies](https://www.obnb.uk/p7378387-the-castle-of-crossed-destinies)

## Historical

**NOT RETRIEVED — chronological record targets:** 1969 and 1973 editions, source tarot decks and manuscripts.

**CHECKED — source account or excerpt (pass 3):** Original 1969 tarot volume precedes 1973 Einaudi expansion. [https://www.francomariaricci.com/en/books/tarots](https://www.francomariaricci.com/en/books/tarots)

**CHECKED — source account or excerpt (pass 3):** Secker and Warburg 1977; Einaudi 1973; Harcourt Brace Jovanovich 1976. [https://www.obnb.uk/p7378387-the-castle-of-crossed-destinies](https://www.obnb.uk/p7378387-the-castle-of-crossed-destinies)


---

# S096 — Exercises in Style

## Public

**Coordinates:** Raymond Queneau; Paris; 1947.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** One incident is realized through numerous linguistic procedures.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** New Directions catalogs Queneau's book in Barbara Wright's translation. [https://www.ndbooks.com/book/exercises-in-style/](https://www.ndbooks.com/book/exercises-in-style/)

## Operational

**NOT RETRIEVED — operational record targets:** French edition, individual versions, titles and translations

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** A jostling incident on a crowded bus and a later suggestion about a coat button are retold 99 times in forms including sonnet, alexandrine and dialect. [https://www.ndbooks.com/book/exercises-in-style/](https://www.ndbooks.com/book/exercises-in-style/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare what remains invariant and what changes; note translation-specific substitutions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher's account of 99 realizations does not imply each translation retains the same formal constraint; compare French and English editions. [https://www.ndbooks.com/book/exercises-in-style/](https://www.ndbooks.com/book/exercises-in-style/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publisher, typesetting, language and reader expectations.

**CHECKED — source account or excerpt (pass 3):** Printed text; publisher credits translator separately. [https://www.ndbooks.com/book/exercises-in-style/](https://www.ndbooks.com/book/exercises-in-style/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1947 edition, later translations and performance adaptations.

**CHECKED — source account or excerpt (pass 3):** Original register dates French publication 1947; checked source is later English edition. [https://www.ndbooks.com/book/exercises-in-style/](https://www.ndbooks.com/book/exercises-in-style/)


---

# S097 — Builders' language-game

## Public

**Coordinates:** Ludwig Wittgenstein; Philosophical Investigations §§2–8; 1953.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A minimal vocabulary is defined in relation to coordinated activity.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Stanford Encyclopedia §3.4 identifies PI §2 as the builders' example. [https://plato.stanford.edu/entries/wittgenstein/](https://plato.stanford.edu/entries/wittgenstein/)

## Operational

**NOT RETRIEVED — operational record targets:** German text, English translation, numbered sections and draft history

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Builder and assistant coordinate with four terms: block, pillar, slab, beam; actions determine use. [https://plato.stanford.edu/entries/wittgenstein/](https://plato.stanford.edu/entries/wittgenstein/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate the restrictions of the thought experiment; compare words as commands with alternative uses.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The example grants a limited role to Augustine's naming picture while showing its insufficiency. It is a thought experiment, not ethnographic field data. [https://plato.stanford.edu/entries/wittgenstein/](https://plato.stanford.edu/entries/wittgenstein/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publication, translation, scholarly editions; no observed builders' field data.

**CHECKED — source account or excerpt (pass 3):** Two role-defined participants and stipulated objects; no empirical implementation described. [https://plato.stanford.edu/entries/wittgenstein/](https://plato.stanford.edu/entries/wittgenstein/)

## Historical

**NOT RETRIEVED — chronological record targets:** Drafts, 1953 edition and commentary.

**CHECKED — source account or excerpt (pass 3):** PI published 1953; SEP is a later secondary reference; exact edition translation remains open. [https://plato.stanford.edu/entries/wittgenstein/](https://plato.stanford.edu/entries/wittgenstein/)


---

# S098 — Language-game inventory

## Public

**Coordinates:** Wittgenstein; Philosophical Investigations §23; 1953.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A list of heterogeneous linguistic activities resists a single essential function.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** SEP §3.4 identifies PI §23 as an inventory of ordinary language-games. [https://plato.stanford.edu/entries/wittgenstein/](https://plato.stanford.edu/entries/wittgenstein/)

## Operational

**NOT RETRIEVED — operational record targets:** §23, adjacent sections, translations and manuscript versions

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Examples range across reporting, hypothesizing, storytelling, acting, singing, riddling, translating and thanking. [https://plato.stanford.edu/entries/wittgenstein/](https://plato.stanford.edu/entries/wittgenstein/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Preserve translation differences and the open-ended status of the list.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The list is deliberately open and is not a formal exhaustive classification; retrieve original paragraph and draft variants. [https://plato.stanford.edu/entries/wittgenstein/](https://plato.stanford.edu/entries/wittgenstein/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publication, translation and philosophical readership.

**CHECKED — source account or excerpt (pass 3):** Ordinary social and linguistic practices in a philosophical text rather than a software architecture. [https://plato.stanford.edu/entries/wittgenstein/](https://plato.stanford.edu/entries/wittgenstein/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1953 edition and Nachlass context.

**CHECKED — source account or excerpt (pass 3):** 1953 publication; secondary encyclopedia situates inventory in the argument on family resemblance. [https://plato.stanford.edu/entries/wittgenstein/](https://plato.stanford.edu/entries/wittgenstein/)


---

# S099 — The Open Work

## Public

**Coordinates:** Umberto Eco; Milan; 1962.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** The organization of works is considered in relation to possible interpretations and performances.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Toledo Museum of Art library describes the Harvard University Press 1989 English edition of The Open Work, translated by Annapaola Cancogni with David Robey's introduction. [https://library.toledomuseum.org/cgi-bin/koha/opac-detail.pl?biblionumber=558&shelfbrowse_itemnumber=510](https://library.toledomuseum.org/cgi-bin/koha/opac-detail.pl?biblionumber=558&shelfbrowse_itemnumber=510)

## Operational

**NOT RETRIEVED — operational record targets:** Italian edition, musical/literary examples and translations

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** The new edition includes essays on Pareyson, television, mass culture and the politics of art; original textual architecture was reedited for English readers. [https://library.toledomuseum.org/cgi-bin/koha/opac-detail.pl?biblionumber=558&shelfbrowse_itemnumber=510](https://library.toledomuseum.org/cgi-bin/koha/opac-detail.pl?biblionumber=558&shelfbrowse_itemnumber=510)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish performer variability, interpretive openness and fixed constraints.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The Joyce study included in the original was published separately as The Aesthetics of Chaosmos. Do not treat English and Italian tables of contents as identical. [https://library.toledomuseum.org/cgi-bin/koha/opac-detail.pl?biblionumber=558&shelfbrowse_itemnumber=510](https://library.toledomuseum.org/cgi-bin/koha/opac-detail.pl?biblionumber=558&shelfbrowse_itemnumber=510)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publication, musical institutions and translated editions.

**CHECKED — source account or excerpt (pass 3):** English print edition and library catalog; full essays not retrieved. [https://library.toledomuseum.org/cgi-bin/koha/opac-detail.pl?biblionumber=558&shelfbrowse_itemnumber=510](https://library.toledomuseum.org/cgi-bin/koha/opac-detail.pl?biblionumber=558&shelfbrowse_itemnumber=510)

## Historical

**NOT RETRIEVED — chronological record targets:** 1962 text, later editions and responses.

**CHECKED — source account or excerpt (pass 3):** Originally 1962 (inherited register); 1989 English edition approved by Eco per catalog. [https://library.toledomuseum.org/cgi-bin/koha/opac-detail.pl?biblionumber=558&shelfbrowse_itemnumber=510](https://library.toledomuseum.org/cgi-bin/koha/opac-detail.pl?biblionumber=558&shelfbrowse_itemnumber=510)


---

# S100 — Information aesthetics / generative aesthetics

## Public

**Coordinates:** Max Bense; 1950s–60s.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Aesthetic phenomena are approached through explicit informational and procedural relations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** ZKM bibliography identifies Aesthetische Information (1956), Programmierung des Schönen (1960), Aesthetica (1965) and Projekte generativer Ästhetik in rot 19, pp. 11–13. [https://zkm.de/en/persons/max-bense](https://zkm.de/en/persons/max-bense)

## Operational

**NOT RETRIEVED — operational record targets:** Bense publications, examples, numerical schemas and exhibition records

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** The 1965 booklet pairs generative aesthetics with computer graphics; the text itself and program listings remain retrieval targets. [https://zkm.de/en/persons/max-bense](https://zkm.de/en/persons/max-bense)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate differences between calculable properties and aesthetic evaluation; recover critical responses.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Institutional bibliography is not an evaluation of Bense's claims; seek participant counteraccounts of the exhibition. [https://zkm.de/en/persons/max-bense](https://zkm.de/en/persons/max-bense)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Stuttgart research and publishing, access to early computers.

**CHECKED — source account or excerpt (pass 3):** Baden-Baden publishers and Stuttgart booklet edited with Elisabeth Walther. [https://zkm.de/en/persons/max-bense](https://zkm.de/en/persons/max-bense)

## Historical

**NOT RETRIEVED — chronological record targets:** Successive Aesthetica volumes and generative-art milieu.

**CHECKED — source account or excerpt (pass 3):** ZKM's later Bense exhibition in 2010 and Reading rot Again in 2024 represent reception layers. [https://zkm.de/en/persons/max-bense](https://zkm.de/en/persons/max-bense)


---

# S101 — First generative graphics exhibition

## Public

**Coordinates:** Georg Nees; Technische Hochschule Stuttgart; February 1965.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Programmed graphics are publicly presented as artworks.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Digital Art Museum dates computer grafik to February 4–19, 1965 at the Stuttgart experimental gallery. [https://dam.org/museum/artists_ui/artists/nees-georg/](https://dam.org/museum/artists_ui/artists/nees-georg/)

**CHECKED — source account or excerpt (pass 3):** Nake's later interview locates the first exhibition of computer graphics with aesthetic intent on February 5, 1965. [https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/](https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/)

## Operational

**NOT RETRIEVED — operational record targets:** Exhibition announcement, catalogue, plotter drawings, Nees's program records

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Nees produced algorithmic drawings in ALGOL with a Zuse Graphomat Z64, acquired through Siemens in 1964; booklet texts by Nees and Bense. [https://dam.org/museum/artists_ui/artists/nees-georg/](https://dam.org/museum/artists_ui/artists/nees-georg/)

**CHECKED — source account or excerpt (pass 3):** Drawings generated by punched-tape-driven programs; Bense's manifesto accompanies edition rot. [https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/](https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate exact opening date, displayed works and contemporaneous critical responses.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Later Nake oral account gives February 5 as opening; establish distinction between dates of exhibition and opening from contemporaneous invitation. [https://dam.org/museum/artists_ui/artists/nees-georg/](https://dam.org/museum/artists_ui/artists/nees-georg/)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Interview's date differs by one day from DAM's artist profile; its first-exhibition claim is scope-qualified by aesthetic intent. [https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/](https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Stuttgart computing resources, university gallery and plotter access.

**CHECKED — source account or excerpt (pass 3):** Siemens engineering employment, Technische Hochschule Stuttgart, Bense's supervision. [https://dam.org/museum/artists_ui/artists/nees-georg/](https://dam.org/museum/artists_ui/artists/nees-georg/)

**CHECKED — source account or excerpt (pass 3):** Philosophy/literature teaching space on rented floors of Stuttgart's Hahn building, not university-owned building. [https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/](https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1965 exhibition and later Siemens work.

**CHECKED — source account or excerpt (pass 3):** DAM traces Nees's first programs to 1959 and doctoral study beginning 1964. [https://dam.org/museum/artists_ui/artists/nees-georg/](https://dam.org/museum/artists_ui/artists/nees-georg/)

**CHECKED — source account or excerpt (pass 3):** Retrospective interview rather than original opening invitation. [https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/](https://dam.org/museum/essays_ui/essays/frieder-nake-interview-lines-fiction/)


---

# S102 — Schotter

## Public

**Coordinates:** Georg Nees; 1968.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A grid of squares undergoes increasing deviations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Spalter Digital identifies Schotter, 1968, inventory Nees-1968-01, alternate name Wurfel-Unordnung (as cataloged Wurfel-Unordung). [https://spalterdigital.com/artworks/953](https://spalterdigital.com/artworks/953)

**CHECKED — source account or excerpt (pass 3):** CAS lists Schotter (1968–70), CAS/A/0006, held at V&A. [https://www.computer-arts-society.com/casarchive/cas/cas-collection.html](https://www.computer-arts-society.com/casarchive/cas/cas-collection.html)

## Operational

**NOT RETRIEVED — operational record targets:** Plotter print, program listing and coordinate/rotation parameters

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Ink plotter drawing on vellum, signed twice, graphite title 1. Bild; specific program not reproduced by this record. [https://spalterdigital.com/artworks/953](https://spalterdigital.com/artworks/953)

**CHECKED — source account or excerpt (pass 3):** Plotter print, 655 × 999 mm. [https://www.computer-arts-society.com/casarchive/cas/cas-collection.html](https://www.computer-arts-society.com/casarchive/cas/cas-collection.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare surviving code transcriptions with the exhibited print; locate randomization choices.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Collection copy differs in size from CAS's 655 × 999 mm plotter print dated 1968–70; do not assume identical physical objects. [https://spalterdigital.com/artworks/953](https://spalterdigital.com/artworks/953)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Different dimensions and date range from Spalter record require edition/object comparison; no physical inspection. [https://www.computer-arts-society.com/casarchive/cas/cas-collection.html](https://www.computer-arts-society.com/casarchive/cas/cas-collection.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Plotter, paper, computing environment and reproduction.

**CHECKED — source account or excerpt (pass 3):** 11.25 × 8 inches; private collection also notes V&A holding. [https://spalterdigital.com/artworks/953](https://spalterdigital.com/artworks/953)

**CHECKED — source account or excerpt (pass 3):** CAS collection at Victoria and Albert Museum. [https://www.computer-arts-society.com/casarchive/cas/cas-collection.html](https://www.computer-arts-society.com/casarchive/cas/cas-collection.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Original print, editions and later reimplementations.

**CHECKED — source account or excerpt (pass 3):** 1968 item; locate algorithm, editions and subsequent prints. [https://spalterdigital.com/artworks/953](https://spalterdigital.com/artworks/953)

**CHECKED — source account or excerpt (pass 3):** CAS established 1968; archive listing is later catalog. [https://www.computer-arts-society.com/casarchive/cas/cas-collection.html](https://www.computer-arts-society.com/casarchive/cas/cas-collection.html)


---

# S103 — Machine imaginaire

## Public

**Coordinates:** Vera Molnár; beginning 1959.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Rule-based artistic procedures are executed before access to a computer.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** DAM biography and artist's own methodological statement describe combinatorial images begun in 1959 and computer use in 1968. [https://dam.org/museum/artists_ui/artists/molnar-vera/](https://dam.org/museum/artists_ui/artists/molnar-vera/)

## Operational

**NOT RETRIEVED — operational record targets:** Artist notebooks, hand-drawn series, rules and later computer works

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Molnár first executed systematically defined series by hand, then used FORTRAN and BASIC for plotter drawings; Interruptions introduces random rotations and deletions in a line grid. [https://dam.org/museum/artists_ui/artists/molnar-vera/](https://dam.org/museum/artists_ui/artists/molnar-vera/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish remembered imaginary-machine procedures from contemporaneous records.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Molnár explicitly denies that novelty guarantees aesthetic value or that the computer independently invents art. Artist selection of only a small percentage of results is a retrieval target. [https://dam.org/museum/artists_ui/artists/molnar-vera/](https://dam.org/museum/artists_ui/artists/molnar-vera/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Studio, paper, drawing implements and later computer access.

**CHECKED — source account or excerpt (pass 3):** First computer access at Sorbonne experimental psychology lab; later Molnart software (1974–76) with François Molnar. [https://dam.org/museum/artists_ui/artists/molnar-vera/](https://dam.org/museum/artists_ui/artists/molnar-vera/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1959 experiments, computer access in the late 1960s and retrospective accounts.

**CHECKED — source account or excerpt (pass 3):** 1960 GRAV, 1967 Art et Informatique, 1968 early plotter drawings; distinct hand and machine periods. [https://dam.org/museum/artists_ui/artists/molnar-vera/](https://dam.org/museum/artists_ui/artists/molnar-vera/)


---

# S104 — Computer Graphics exhibition

## Public

**Coordinates:** Manfred Mohr; Musée d'Art Moderne de la Ville de Paris; 1971.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Algorithms and plotter drawings become a museum exhibition.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Paris Musées archive identifies MAM-ARCH-EXPO-ARC1971-MM, exhibition May 11–June 6, 1971. [https://parismuseescollections.paris.fr/fr/musee-d-art-moderne/archives/archives-de-l-exposition-manfred-mohr-une-esthetique-programmee](https://parismuseescollections.paris.fr/fr/musee-d-art-moderne/archives/archives-de-l-exposition-manfred-mohr-une-esthetique-programmee)

**CHECKED — source account or excerpt (pass 3):** Mohr's retrospective account identifies 1971 curator Pierre Gaudibert and more than twenty exhibited drawings. [https://emohr.com/ManfredMohr_50YearCelebration_TimeLine.html](https://emohr.com/ManfredMohr_50YearCelebration_TimeLine.html)

## Operational

**NOT RETRIEVED — operational record targets:** Catalogue, invitations, program listings, plotted works and installation photographs

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** One exhibition dossier and INHA inventory of two archival boxes for 1971. [https://parismuseescollections.paris.fr/fr/musee-d-art-moderne/archives/archives-de-l-exposition-manfred-mohr-une-esthetique-programmee](https://parismuseescollections.paris.fr/fr/musee-d-art-moderne/archives/archives-de-l-exposition-manfred-mohr-une-esthetique-programmee)

**CHECKED — source account or excerpt (pass 3):** Benson high-resolution flatbed plotter demonstrated selected drawings; large white visitor-response banner installed; catalogs prioritized distinct algorithms over the hundreds of drawings. [https://emohr.com/ManfredMohr_50YearCelebration_TimeLine.html](https://emohr.com/ManfredMohr_50YearCelebration_TimeLine.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate selection decisions, technical limitations and critical reception.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Consultation by appointment and reproduction conditional; archive contents not all visible from finding aid. [https://parismuseescollections.paris.fr/fr/musee-d-art-moderne/archives/archives-de-l-exposition-manfred-mohr-une-esthetique-programmee](https://parismuseescollections.paris.fr/fr/musee-d-art-moderne/archives/archives-de-l-exposition-manfred-mohr-une-esthetique-programmee)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Artist reports his first sale in 1972, after the museum exhibition. The visitor banner at ZKM is an independent countervoice target, not retrieved here. [https://emohr.com/ManfredMohr_50YearCelebration_TimeLine.html](https://emohr.com/ManfredMohr_50YearCelebration_TimeLine.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Paris computing facilities, plotter, museum and paper.

**CHECKED — source account or excerpt (pass 3):** Musée d'Art moderne de Paris public archives, ARC exhibition series. [https://parismuseescollections.paris.fr/fr/musee-d-art-moderne/archives/archives-de-l-exposition-manfred-mohr-une-esthetique-programmee](https://parismuseescollections.paris.fr/fr/musee-d-art-moderne/archives/archives-de-l-exposition-manfred-mohr-une-esthetique-programmee)

**CHECKED — source account or excerpt (pass 3):** Access to machines and a company-installed plotter; banner on loan to ZKM. [https://emohr.com/ManfredMohr_50YearCelebration_TimeLine.html](https://emohr.com/ManfredMohr_50YearCelebration_TimeLine.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Earlier geometric work, 1971 exhibition and cube-based series.

**CHECKED — source account or excerpt (pass 3):** 1971 event catalog linked; preserved archival transfer is distinct from the show. [https://parismuseescollections.paris.fr/fr/musee-d-art-moderne/archives/archives-de-l-exposition-manfred-mohr-une-esthetique-programmee](https://parismuseescollections.paris.fr/fr/musee-d-art-moderne/archives/archives-de-l-exposition-manfred-mohr-une-esthetique-programmee)

**CHECKED — source account or excerpt (pass 3):** Artist's later timeline records 1972 purchase of drawing P-48 UHF 81 by Gottfried Honegger. [https://emohr.com/ManfredMohr_50YearCelebration_TimeLine.html](https://emohr.com/ManfredMohr_50YearCelebration_TimeLine.html)


---

# S105 — 9 Evenings: Theatre and Engineering

## Public

**Coordinates:** 69th Regiment Armory; New York; October 1966.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Artists and engineers coordinate sensing, performance, projection and sound.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Getty's 2024 announcement identifies October 1966 9 Evenings as the inaugural E.A.T. project. [https://www.getty.edu/news/getty-presents-sensing-the-future-experiments-in-art-and-technology/](https://www.getty.edu/news/getty-presents-sensing-the-future-experiments-in-art-and-technology/)

## Operational

**NOT RETRIEVED — operational record targets:** Performance schedules, E.A.T. technical drawings, control equipment, recordings

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Ten artists and 30 Bell Labs engineers collaborated on theater, dance and music. Later exhibition includes reconstructed performances. [https://www.getty.edu/news/getty-presents-sensing-the-future-experiments-in-art-and-technology/](https://www.getty.edu/news/getty-presents-sensing-the-future-experiments-in-art-and-technology/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover failed cues, communication difficulties and divergent artist/engineer reports.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The 30 engineers count is a retrospective announcement, and should be compared with membership/credit lists; reconstruction is not original execution. [https://www.getty.edu/news/getty-presents-sensing-the-future-experiments-in-art-and-technology/](https://www.getty.edu/news/getty-presents-sensing-the-future-experiments-in-art-and-technology/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Armory scale, wireless technology, engineering labor and rehearsal time.

**CHECKED — source account or excerpt (pass 3):** Bell Labs access, Klüver and Rauschenberg coordination; 2024–25 Getty display. [https://www.getty.edu/news/getty-presents-sensing-the-future-experiments-in-art-and-technology/](https://www.getty.edu/news/getty-presents-sensing-the-future-experiments-in-art-and-technology/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1966 events, E.A.T. formation and documentation.

**CHECKED — source account or excerpt (pass 3):** Getty's Sensing the Future ran September 10, 2024–February 23, 2025. [https://www.getty.edu/news/getty-presents-sensing-the-future-experiments-in-art-and-technology/](https://www.getty.edu/news/getty-presents-sensing-the-future-experiments-in-art-and-technology/)


---

# S106 — Pepsi Pavilion

## Public

**Coordinates:** Experiments in Art and Technology; Expo '70; Osaka.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Fog, reflective architecture, sound and bodily exploration constitute an environment.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Getty's Postwar Japan exhibition documents Pepsi Pavilion at Expo '70 in Osaka as a responsive environment. [https://www.getty.edu/art/exhibitions/postwar_japan/index.html](https://www.getty.edu/art/exhibitions/postwar_japan/index.html)

## Operational

**NOT RETRIEVED — operational record targets:** Pavilion plans, mirror dome, fog system, audio controls and contracts

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Nakaya Fujiko's meteorological Fog Sculpture surrounds the building; Frosty Myers's Suntrak follows the sun and produces a beam. [https://www.getty.edu/art/exhibitions/postwar_japan/index.html](https://www.getty.edu/art/exhibitions/postwar_japan/index.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate tension between sponsor expectations, artist autonomy and operation/maintenance.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Exhibition description does not establish technical uptime, sponsor restrictions or visitor trajectories; original contracts and operating records remain open. [https://www.getty.edu/art/exhibitions/postwar_japan/index.html](https://www.getty.edu/art/exhibitions/postwar_japan/index.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Expo site, corporate sponsorship, construction, visitors and weather.

**CHECKED — source account or excerpt (pass 3):** Corporate pavilion, world exposition, Tokyo E.A.T. office headed by Nakaya. [https://www.getty.edu/art/exhibitions/postwar_japan/index.html](https://www.getty.edu/art/exhibitions/postwar_japan/index.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Design stages, 1970 opening, contractual changes and surviving archives.

**CHECKED — source account or excerpt (pass 3):** Expo '70 was the first Asian world exposition per Getty; contemporary project documentation is distinct from the retrospective. [https://www.getty.edu/art/exhibitions/postwar_japan/index.html](https://www.getty.edu/art/exhibitions/postwar_japan/index.html)


---

# S107 — Participation TV

## Public

**Coordinates:** Nam June Paik; Galerie Parnass, Wuppertal; 1963.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Audience input modifies electronic television images.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Deutsche Kinemathek's 2011 exhibition identifies Participation TV (1963) and Magnet TV (1965) as examples of Paik's viewer intervention. [https://www.deutsche-kinemathek.de/en/visit/exhibitions/experimental-television-1960s-and-%E2%80%9970s](https://www.deutsche-kinemathek.de/en/visit/exhibitions/experimental-television-1960s-and-%E2%80%9970s)

## Operational

**NOT RETRIEVED — operational record targets:** Exhibition installation photographs, television circuitry, input controls

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** The artist alters TV electronics so spectators participate in the image's production; precise Participation TV circuit not exposed by this catalog. [https://www.deutsche-kinemathek.de/en/visit/exhibitions/experimental-television-1960s-and-%E2%80%9970s](https://www.deutsche-kinemathek.de/en/visit/exhibitions/experimental-television-1960s-and-%E2%80%9970s)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish contemporary installations from later restored versions and retrospective titles.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The account is a retrospective interpretation of one-way television; locate Wuppertal exhibition catalog, individual set documentation and participant reports. [https://www.deutsche-kinemathek.de/en/visit/exhibitions/experimental-television-1960s-and-%E2%80%9970s](https://www.deutsche-kinemathek.de/en/visit/exhibitions/experimental-television-1960s-and-%E2%80%9970s)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Gallery, CRT receivers, microphones and electrical signal sources.

**CHECKED — source account or excerpt (pass 3):** Television receivers, gallery installations; historical German broadcasting context. [https://www.deutsche-kinemathek.de/en/visit/exhibitions/experimental-television-1960s-and-%E2%80%9970s](https://www.deutsche-kinemathek.de/en/visit/exhibitions/experimental-television-1960s-and-%E2%80%9970s)

## Historical

**NOT RETRIEVED — chronological record targets:** Exposition of Music—Electronic Television, 1963, and later versions.

**CHECKED — source account or excerpt (pass 3):** 2011 exhibit ran May 19–July 24; period catalog ties 1963 work to later participatory television. [https://www.deutsche-kinemathek.de/en/visit/exhibitions/experimental-television-1960s-and-%E2%80%9970s](https://www.deutsche-kinemathek.de/en/visit/exhibitions/experimental-television-1960s-and-%E2%80%9970s)


---

# S108 — Magnet TV

## Public

**Coordinates:** Nam June Paik; 1965.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A magnet distorts the electron-beam image on a television.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Whitney accession 86.60, Magnet TV (1965), purchased with Dieter Rosenkranz funds. [https://whitney.org/collection/works/6139](https://whitney.org/collection/works/6139)

## Operational

**NOT RETRIEVED — operational record targets:** CRT set, magnet, installation instructions and accession record

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Industrial magnet on a 17-inch monochrome set disrupts its electronic signal; moving the magnet changes the visible form. [https://whitney.org/collection/works/6139](https://whitney.org/collection/works/6139)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate safe handling restrictions, display differences and restoration substitutions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Not on view at retrieval; historical manipulation cannot be inferred from a still photograph. Conservation records should distinguish present components and originals. [https://whitney.org/collection/works/6139](https://whitney.org/collection/works/6139)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Analog receiver, magnetic field and exhibition conditions.

**CHECKED — source account or excerpt (pass 3):** Modified television and magnet; overall 98.4 × 48.9 × 62.2 cm. [https://whitney.org/collection/works/6139](https://whitney.org/collection/works/6139)

## Historical

**NOT RETRIEVED — chronological record targets:** 1965 work and subsequent museum presentations.

**CHECKED — source account or excerpt (pass 3):** Featured in Paik's first New York solo exhibition; Whitney re-cataloguing records are separate later evidence. [https://whitney.org/collection/works/6139](https://whitney.org/collection/works/6139)


---

# S109 — Global Groove

## Public

**Coordinates:** Nam June Paik and John Godfrey; WNET; 1973.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Television footage and electronic effects become a recombined audiovisual program.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** ICC HIVE identifies 1973 Global Groove (28:34), Paik and John J. Godfrey, with credits for Merrily Mossman, Russell Connor, Jud Yalkut and Robert Breer. [https://www.ntticc.or.jp/en/hive/video-art-collection/global-groove/](https://www.ntticc.or.jp/en/hive/video-art-collection/global-groove/)

**CHECKED — source account or excerpt (pass 3):** Met object 2023.20, Global Groove, single-channel digital video transferred from tape, 28:30. [https://www.metmuseum.org/art/collection/search/856929](https://www.metmuseum.org/art/collection/search/856929)

## Operational

**NOT RETRIEVED — operational record targets:** Broadcast master, source clips, edit records and effects hardware

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** WNET/Thirteen TV Lab collages commercials, performances, dancers, synthesized images and temporal manipulation. [https://www.ntticc.or.jp/en/hive/video-art-collection/global-groove/](https://www.ntticc.or.jp/en/hive/video-art-collection/global-groove/)

**CHECKED — source account or excerpt (pass 3):** Colorization, feedback, magnetic scan modulation, and editing recompose preexisting audiovisual material. [https://www.metmuseum.org/art/collection/search/856929](https://www.metmuseum.org/art/collection/search/856929)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover source permissions, editorial selections, performer credits and broadcast variants.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** ICC runtime 28:34 differs from EAI's 28:30; check media versions before treating as a single cut. Text credited to EAI 1992. [https://www.ntticc.or.jp/en/hive/video-art-collection/global-groove/](https://www.ntticc.or.jp/en/hive/video-art-collection/global-groove/)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Digital transfer is a later artifact, not original tape; democratic television aspiration contrasts with actual distribution/access conditions, not measured here. [https://www.metmuseum.org/art/collection/search/856929](https://www.metmuseum.org/art/collection/search/856929)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** WNET production facilities, video signal standards and distribution.

**CHECKED — source account or excerpt (pass 3):** Video at ICC HIVE corner; archival access and original broadcast differ. [https://www.ntticc.or.jp/en/hive/video-art-collection/global-groove/](https://www.ntticc.or.jp/en/hive/video-art-collection/global-groove/)

**CHECKED — source account or excerpt (pass 3):** Purchase 2023 with Henry Nias Foundation gift; Photographs department; Variable Media classification. [https://www.metmuseum.org/art/collection/search/856929](https://www.metmuseum.org/art/collection/search/856929)

## Historical

**NOT RETRIEVED — chronological record targets:** 1973 production and 1974 broadcast record.

**CHECKED — source account or excerpt (pass 3):** 1973 production; ICC page published April 24, 1998. [https://www.ntticc.or.jp/en/hive/video-art-collection/global-groove/](https://www.ntticc.or.jp/en/hive/video-art-collection/global-groove/)

**CHECKED — source account or excerpt (pass 3):** Collaboration with WNET head engineer John Godfrey; acquisition in 2023. [https://www.metmuseum.org/art/collection/search/856929](https://www.metmuseum.org/art/collection/search/856929)


---

# S110 — CYSP 1

## Public

**Coordinates:** Nicolas Schöffer; France; 1956.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Electronic sensing and moving sculpture are combined.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** DACS image ID 65184 catalogs Nicolas Schöffer's CYSP 1 (spatiodynamic cybernetics), dated 1956. [https://www.dacs.org.uk/artwork/cysp-1-spatiodynamic-cybernetics-1956-65184](https://www.dacs.org.uk/artwork/cysp-1-spatiodynamic-cybernetics-1956-65184)

## Operational

**NOT RETRIEVED — operational record targets:** Sculpture, sensor and motor diagrams, performance photographs

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Image metadata identifies sculpture; operational mechanism is not described in this record. [https://www.dacs.org.uk/artwork/cysp-1-spatiodynamic-cybernetics-1956-65184](https://www.dacs.org.uk/artwork/cysp-1-spatiodynamic-cybernetics-1956-65184)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate which movements were automatic and which were staged; recover maintenance and malfunction accounts.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Licensable documentation of sculpture is not a record of movement or sensor behavior. Locate original control circuit and performance reports. [https://www.dacs.org.uk/artwork/cysp-1-spatiodynamic-cybernetics-1956-65184](https://www.dacs.org.uk/artwork/cysp-1-spatiodynamic-cybernetics-1956-65184)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Mechanical fabrication, gallery/stage conditions and electronics.

**CHECKED — source account or excerpt (pass 3):** 2800 × 4249 pixel photographic file, 35.7 MB; DACS/ADAGP rights. [https://www.dacs.org.uk/artwork/cysp-1-spatiodynamic-cybernetics-1956-65184](https://www.dacs.org.uk/artwork/cysp-1-spatiodynamic-cybernetics-1956-65184)

## Historical

**NOT RETRIEVED — chronological record targets:** 1956 presentations, subsequent cybernetic sculptures and restoration.

**CHECKED — source account or excerpt (pass 3):** 1956 work; image catalog is a later derivative. Source checked at catalog level only. [https://www.dacs.org.uk/artwork/cysp-1-spatiodynamic-cybernetics-1956-65184](https://www.dacs.org.uk/artwork/cysp-1-spatiodynamic-cybernetics-1956-65184)


---

# S111 — Homeostat

## Public

**Coordinates:** W. Ross Ashby; England; 1948.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** An interconnected apparatus changes internal configurations in response to disturbance.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Ashby archive biography anchors first design to journal p. 2072 (November 1946); completion entry p. 2435 in March 1948. [https://ashby.info/biography.html](https://ashby.info/biography.html)

## Operational

**NOT RETRIEVED — operational record targets:** Circuit diagrams, four-unit machine, parameter selectors and notebooks

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Four salvaged RAF control units, valves and liquid-filled magnetic potentiometers; Denis Bannister and Graham White assisted. Turing suggested ACE simulation instead. [https://ashby.info/biography.html](https://ashby.info/biography.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare observed stability with claims of adaptation; locate failed configurations.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Journal reports wiring errors, short circuit and fuses before success. Bannister disputes kitchen-table origin and recalls construction at Barnwood House Hospital. Original unit later reportedly flooded. [https://ashby.info/biography.html](https://ashby.info/biography.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Analog components, power, experimental setting and measurement apparatus.

**CHECKED — source account or excerpt (pass 3):** Hospital research and spare-time work; heavy machine required transport assistance. [https://ashby.info/biography.html](https://ashby.info/biography.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Ashby's 1948 device, Design for a Brain and museum record.

**CHECKED — source account or excerpt (pass 3):** March 1948 completion, January 1949 Time coverage, 1961 transport to Illinois, left there in 1970. [https://ashby.info/biography.html](https://ashby.info/biography.html)


---

# S112 — Machina speculatrix

## Public

**Coordinates:** W. Grey Walter; Bristol; 1948–49.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Mobile electronic machines exhibit behavior through environmental feedback.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Bristol retrospective dates Elmer and Elsie to 1948–49 at Burden Neurological Institute. [https://www.bristol.ac.uk/news/2008/212017945378.html](https://www.bristol.ac.uk/news/2008/212017945378.html)

**CHECKED — source account or excerpt (pass 3):** Science Museum catalogs its cybernetic tortoise as made 1950–52 in Bristol, not as the 1948 original. [https://collection.sciencemuseumgroup.org.uk/objects/co531614/cybernetic-tortoise-developed-to-help-with-studies-on-brain-function](https://collection.sciencemuseumgroup.org.uk/objects/co531614/cybernetic-tortoise-developed-to-help-with-studies-on-brain-function)

## Operational

**NOT RETRIEVED — operational record targets:** Elsie/Elmer records, sensor circuits, filmed demonstrations and charging apparatus

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Light-sensitive and touch-sensitive controls interact with motor drive; shell acts as bump sensor. [https://www.bristol.ac.uk/news/2008/212017945378.html](https://www.bristol.ac.uk/news/2008/212017945378.html)

**CHECKED — source account or excerpt (pass 3):** Photoreceptor leads it toward moderate light and away from bright illumination; wired obstacle and slope avoidance. [https://collection.sciencemuseumgroup.org.uk/objects/co531614/cybernetic-tortoise-developed-to-help-with-studies-on-brain-function](https://collection.sciencemuseumgroup.org.uk/objects/co531614/cybernetic-tortoise-developed-to-help-with-studies-on-brain-function)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Separate behaviors observed from anthropomorphic interpretations; locate battery and sensor limitations.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Original Elmer/Elsie believed scrapped after 1951. Three newer tortoises exhibited at Festival of Britain and later auctioned. [https://www.bristol.ac.uk/news/2008/212017945378.html](https://www.bristol.ac.uk/news/2008/212017945378.html)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Cataloged surviving object is later than first Elmer and Elsie, so their construction must not be conflated. [https://collection.sciencemuseumgroup.org.uk/objects/co531614/cybernetic-tortoise-developed-to-help-with-studies-on-brain-function](https://collection.sciencemuseumgroup.org.uk/objects/co531614/cybernetic-tortoise-developed-to-help-with-studies-on-brain-function)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Burden Neurological Institute, light, obstacles and batteries.

**CHECKED — source account or excerpt (pass 3):** Mobile plastic shell, sensory circuits and motors; institutional neurological research context. [https://www.bristol.ac.uk/news/2008/212017945378.html](https://www.bristol.ac.uk/news/2008/212017945378.html)

**CHECKED — source account or excerpt (pass 3):** Burden Neurological Institute founded 1939; photoelectric cell. [https://collection.sciencemuseumgroup.org.uk/objects/co531614/cybernetic-tortoise-developed-to-help-with-studies-on-brain-function](https://collection.sciencemuseumgroup.org.uk/objects/co531614/cybernetic-tortoise-developed-to-help-with-studies-on-brain-function)

## Historical

**NOT RETRIEVED — chronological record targets:** Early tortoises, 1950s publications and surviving replicas.

**CHECKED — source account or excerpt (pass 3):** First two robots 1948–49; 1951 festival involved later machines. [https://www.bristol.ac.uk/news/2008/212017945378.html](https://www.bristol.ac.uk/news/2008/212017945378.html)

**CHECKED — source account or excerpt (pass 3):** 1951 Festival of Britain public exhibition; later accession record. [https://collection.sciencemuseumgroup.org.uk/objects/co531614/cybernetic-tortoise-developed-to-help-with-studies-on-brain-function](https://collection.sciencemuseumgroup.org.uk/objects/co531614/cybernetic-tortoise-developed-to-help-with-studies-on-brain-function)


---

# S113 — Learning Machines and Teaching Machines

## Public

**Coordinates:** Gordon Pask and Robin McKinnon-Wood; System Research Ltd.; Britain; 1950s–60s.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Feedback apparatuses adjust relations with learners.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** 1982 article SAKI: Twenty-five years of adaptive training into the microprocessor era dates first implementation to 1956. [https://www.sciencedirect.com/science/article/abs/pii/S0020737382800096](https://www.sciencedirect.com/science/article/abs/pii/S0020737382800096)

**CHECKED — source account or excerpt (pass 3):** Pask Archive Box IA lists Automatic Teaching Techniques and A teaching machine for radar training (April 1957), Electronic keyboard teaching machines (July 1958). [https://www.pangaro.com/Pask-Archive/Pask-Archive-listing.html](https://www.pangaro.com/Pask-Archive/Pask-Archive-listing.html)

## Operational

**NOT RETRIEVED — operational record targets:** Teaching-machine designs, studies, learning tasks and experimental reports

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Adaptive keyboard-skills trainer, later microprocessor versions. [https://www.sciencedirect.com/science/article/abs/pii/S0020737382800096](https://www.sciencedirect.com/science/article/abs/pii/S0020737382800096)

**CHECKED — source account or excerpt (pass 3):** Archive identifies specific contemporaneous technical publications and 1959–60 ONR reports with Heinz von Foerster. [https://www.pangaro.com/Pask-Archive/Pask-Archive-listing.html](https://www.pangaro.com/Pask-Archive/Pask-Archive-listing.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare reported learning gains with participants' experience and study design.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Abstract establishes successive generations, not their equivalence or measured pedagogical benefits; full paper unavailable in this pass. [https://www.sciencedirect.com/science/article/abs/pii/S0020737382800096](https://www.sciencedirect.com/science/article/abs/pii/S0020737382800096)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Listing does not supply the full content or prove training effectiveness; obtain item scans and design records. [https://www.pangaro.com/Pask-Archive/Pask-Archive-listing.html](https://www.pangaro.com/Pask-Archive/Pask-Archive-listing.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Training institutions, electronics, funding and operator labor.

**CHECKED — source account or excerpt (pass 3):** Keyboard training and microprocessor implementation. [https://www.sciencedirect.com/science/article/abs/pii/S0020737382800096](https://www.sciencedirect.com/science/article/abs/pii/S0020737382800096)

**CHECKED — source account or excerpt (pass 3):** Physical/archival boxes; ONR contract ONR-1834-21, University of Illinois. [https://www.pangaro.com/Pask-Archive/Pask-Archive-listing.html](https://www.pangaro.com/Pask-Archive/Pask-Archive-listing.html)

## Historical

**NOT RETRIEVED — chronological record targets:** System Research projects, Pask writings and Conversation Theory.

**CHECKED — source account or excerpt (pass 3):** 1956 first version; 1982 retrospective development article. [https://www.sciencedirect.com/science/article/abs/pii/S0020737382800096](https://www.sciencedirect.com/science/article/abs/pii/S0020737382800096)

**CHECKED — source account or excerpt (pass 3):** 1957–60 documents; later archival catalog. [https://www.pangaro.com/Pask-Archive/Pask-Archive-listing.html](https://www.pangaro.com/Pask-Archive/Pask-Archive-listing.html)


---

# S114 — The Architecture Machine

## Public

**Coordinates:** Nicholas Negroponte; MIT; 1970.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Architectural design is described as dialogue with an adaptive computational system.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** MIT Press archival table of contents of The Architecture Machine includes Architect-Machine Symbiosis, URBAN5 and Robot Architects. [https://mitp-arch.mitpress.mit.edu/the-architecture-machine](https://mitp-arch.mitpress.mit.edu/the-architecture-machine)

## Operational

**NOT RETRIEVED — operational record targets:** 1970 book, diagrams, prototypes and program demonstrations

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Named sections cover local moves/global goals, URBAN5 modes, consistency mechanisms, background activity and monitor; postmortem section is part of text. [https://mitp-arch.mitpress.mit.edu/the-architecture-machine](https://mitp-arch.mitpress.mit.edu/the-architecture-machine)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Separate architectural speculation from operational capabilities; recover limits acknowledged by authors.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Contents show proposed and implemented elements are discussed together; full URBAN5 postmortem and logs not checked. [https://mitp-arch.mitpress.mit.edu/the-architecture-machine](https://mitp-arch.mitpress.mit.edu/the-architecture-machine)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** MIT Architecture Machine Group, computing hardware and architectural practice.

**CHECKED — source account or excerpt (pass 3):** MIT Press archival edition; computing hardware details not recovered from contents. [https://mitp-arch.mitpress.mit.edu/the-architecture-machine](https://mitp-arch.mitpress.mit.edu/the-architecture-machine)

## Historical

**NOT RETRIEVED — chronological record targets:** 1960s experiments, 1970 publication and later projects.

**CHECKED — source account or excerpt (pass 3):** Original book published March 15, 1970 per publisher; subsequent machine experiments require separate records. [https://mitp-arch.mitpress.mit.edu/the-architecture-machine](https://mitp-arch.mitpress.mit.edu/the-architecture-machine)


---

# S115 — SEEK

## Public

**Coordinates:** MIT Architecture Machine Group; Software exhibition; Jewish Museum, New York; 1970.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A robot rearranges blocks in an enclosure containing gerbils.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** 2013 MIT course participant retrospectively describes Negroponte's 1970 SEEK as a controlled box of blocks and gerbils. [https://courses.media.mit.edu/2013fall/mass65/author/palomagr/](https://courses.media.mit.edu/2013fall/mass65/author/palomagr/)

## Operational

**NOT RETRIEVED — operational record targets:** Installation plans, block-gripper apparatus, camera/monitor records, exhibition reports

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Robotic arm repositions blocks after animal disturbances; observation is described as the feedback source. [https://courses.media.mit.edu/2013fall/mass65/author/palomagr/](https://courses.media.mit.edu/2013fall/mass65/author/palomagr/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover disruptions, animal welfare records and differences between model and actual arrangement.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Writer explicitly qualifies operation with assumption that it worked sufficiently well. This later course commentary is not an execution log; contemporary catalog and failure accounts remain targets. [https://courses.media.mit.edu/2013fall/mass65/author/palomagr/](https://courses.media.mit.edu/2013fall/mass65/author/palomagr/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Museum, robotic hardware, live animals, supervision and maintenance.

**CHECKED — source account or excerpt (pass 3):** Enclosure, small blocks, robotic arm, live animals; no actual animal welfare records retrieved. [https://courses.media.mit.edu/2013fall/mass65/author/palomagr/](https://courses.media.mit.edu/2013fall/mass65/author/palomagr/)

## Historical

**NOT RETRIEVED — chronological record targets:** Software exhibition, group publications and retrospective accounts.

**CHECKED — source account or excerpt (pass 3):** 1970 project interpreted in a 2013 science-fiction/fabrication course. [https://courses.media.mit.edu/2013fall/mass65/author/palomagr/](https://courses.media.mit.edu/2013fall/mass65/author/palomagr/)


---

# S116 — Software: Information Technology—Its New Meaning for Art

## Public

**Coordinates:** Jack Burnham; Jewish Museum; 1970.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Information systems and conceptual/artistic experiments share an exhibition.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Daniel Langlois Foundation catalogs the 71-page Software exhibition publication, Jack Burnham curator. [https://fondation-langlois.org/html/e/page.php?NumPage=541](https://fondation-langlois.org/html/e/page.php?NumPage=541)

**CHECKED — source account or excerpt (pass 3):** Getty Shunk-Kender record, box 94, event e0832, master images 16212–16228, documents opening September 16. [https://www.getty.edu/research/collections/component/10QM70](https://www.getty.edu/research/collections/component/10QM70)

## Operational

**NOT RETRIEVED — operational record targets:** Catalogue, floor plan, contracts, exhibit documentation and visitor accounts

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Participating artists include Haacke, Paik, Antin, Acconci, Kosuth and MIT Architecture Machine Group; catalog records heterogeneous systems. [https://fondation-langlois.org/html/e/page.php?NumPage=541](https://fondation-langlois.org/html/e/page.php?NumPage=541)

**CHECKED — source account or excerpt (pass 3):** Scope includes Robert Barry's Ultrasonic Wave Piece and David Antin's Conversationalist. [https://www.getty.edu/research/collections/component/10QM70](https://www.getty.edu/research/collections/component/10QM70)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate breakdowns, curatorial exclusions and contradictions between information and material requirements.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog records an itinerary to Smithsonian Dec 16, 1970–Feb 14, 1971, not independent proof all works operated there. Retrieve installation and closure records. [https://fondation-langlois.org/html/e/page.php?NumPage=541](https://fondation-langlois.org/html/e/page.php?NumPage=541)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Opening-night photographs cannot establish sustained operation; compare technical logs and sponsor correspondence. [https://www.getty.edu/research/collections/component/10QM70](https://www.getty.edu/research/collections/component/10QM70)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Museum staffing, computing suppliers, installation costs and maintenance.

**CHECKED — source account or excerpt (pass 3):** Jewish Museum, New York; later itinerary Washington, D.C. [https://fondation-langlois.org/html/e/page.php?NumPage=541](https://fondation-langlois.org/html/e/page.php?NumPage=541)

**CHECKED — source account or excerpt (pass 3):** American Motors Corporation sponsored show; photographic collection accessible by request. [https://www.getty.edu/research/collections/component/10QM70](https://www.getty.edu/research/collections/component/10QM70)

## Historical

**NOT RETRIEVED — chronological record targets:** 1970 exhibition and later histories of systems art.

**CHECKED — source account or excerpt (pass 3):** Sept 16–Nov 8, 1970; retrospective links to MoMA's 1968 Machine exhibition. [https://fondation-langlois.org/html/e/page.php?NumPage=541](https://fondation-langlois.org/html/e/page.php?NumPage=541)

**CHECKED — source account or excerpt (pass 3):** Original photographs dated 1970, later archived at Getty. [https://www.getty.edu/research/collections/component/10QM70](https://www.getty.edu/research/collections/component/10QM70)


---

# S117 — Project Xanadu

## Public

**Coordinates:** Ted Nelson; beginning 1960.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Documents are proposed as persistent, linked and recombinable objects.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Ted Nelson's project page gives his recollection of the 1960 design problem: retaining quotation's source context. [https://xanadu.com/transclusion/](https://xanadu.com/transclusion/)

**CHECKED — source account or excerpt (pass 3):** Historical chapter The Importance of Ted’s Vision places naming Xanadu at Harcourt in 1966. [https://link.springer.com/chapter/10.1007/978-3-319-16925-5_9](https://link.springer.com/chapter/10.1007/978-3-319-16925-5_9)

## Operational

**NOT RETRIEVED — operational record targets:** Early specifications, transclusion diagrams, software versions and demonstrations

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Transclusion defined as a relationship between known instances, including dynamic quotation with source connection; Transquoter offered as software. [https://xanadu.com/transclusion/](https://xanadu.com/transclusion/)

**CHECKED — source account or excerpt (pass 3):** Design iterations retain intercomparison/reuse of document elements; Literary Machines cited as later exposition. [https://link.springer.com/chapter/10.1007/978-3-319-16925-5_9](https://link.springer.com/chapter/10.1007/978-3-319-16925-5_9)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Separate promised system from released implementations; recover competing development paths.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Nelson himself says such relations have rarely been implemented; distinguishes relationship from mechanism. Test source-version integrity rather than assume. [https://xanadu.com/transclusion/](https://xanadu.com/transclusion/)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Nelson dates conception to 1960, while historian distinguishes the first published record in 1965; both chronological claims retained. [https://link.springer.com/chapter/10.1007/978-3-319-16925-5_9](https://link.springer.com/chapter/10.1007/978-3-319-16925-5_9)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Storage/network technology, funding and rights arrangements.

**CHECKED — source account or excerpt (pass 3):** Project Xanadu, Oxford Internet Institute affiliation on page; permissions discussed via transcopyright. [https://xanadu.com/transclusion/](https://xanadu.com/transclusion/)

**CHECKED — source account or excerpt (pass 3):** Global electronic publishing design and Harcourt employment. [https://link.springer.com/chapter/10.1007/978-3-319-16925-5_9](https://link.springer.com/chapter/10.1007/978-3-319-16925-5_9)

## Historical

**NOT RETRIEVED — chronological record targets:** 1960 inception, Literary Machines and later Xanadu releases.

**CHECKED — source account or excerpt (pass 3):** 1960 origin is participant retrospective; 1965 first publications and later Xanadu versions remain separate targets. [https://xanadu.com/transclusion/](https://xanadu.com/transclusion/)

**CHECKED — source account or excerpt (pass 3):** 1960 conception, 1965 published account, 1966 project name; 2011 personal communication cited by historian. [https://link.springer.com/chapter/10.1007/978-3-319-16925-5_9](https://link.springer.com/chapter/10.1007/978-3-319-16925-5_9)


---

# S118 — Memex

## Public

**Coordinates:** Vannevar Bush; As We May Think; July 1945.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** An archive is imagined as a desk apparatus for associative trails.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Vannevar Bush, As We May Think, July 1945, sections 6–8; digitized original magazine article. [https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/](https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/)

## Operational

**NOT RETRIEVED — operational record targets:** Atlantic article, illustrations and related mechanized information designs

**CHECKED — source account (pass 2):** A proposed desk apparatus uses microfilm, projection surfaces, keyboard controls and persistent associative links. An item may belong to multiple named trails. [https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/](https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish conceptual device from realized machines; compare editorial illustrations to prose.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** A projected device, not evidence of a working memex. Bush distinguishes machine association from the flexibility of human thought. [https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/](https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Microfilm, mechanical indexing, postwar research institutions.

**CHECKED — source account (pass 2):** The essay's editorial introduction situates Bush's scientific administration during wartime. [https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/](https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1945 article, precursor designs and later hypertext citations.

**CHECKED — source account (pass 2):** The 1945 text precedes HES and later hypertext implementations; the relationship requires separate historical evidence. [https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/](https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/)


---

# S119 — The Library of Babel

## Public

**Coordinates:** Jorge Luis Borges; 1941.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Combinatorial textual possibility is imagined as a spatial library.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** OUP chapter in William Goldbloom Bloch's The Unimaginable Mathematics of Borges’ Library of Babel provides the opening spatial description. [https://academic.oup.com/book/52881/chapter-abstract/421898241](https://academic.oup.com/book/52881/chapter-abstract/421898241)

## Operational

**NOT RETRIEVED — operational record targets:** Original publication, collected edition, translations and library description

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Hexagonal galleries, ventilation shaft and 20 bookshelves (five on four sides) form the stated spatial rules. [https://academic.oup.com/book/52881/chapter-abstract/421898241](https://academic.oup.com/book/52881/chapter-abstract/421898241)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare finitude/infinity claims and translation variants; distinguish fictional library from implemented enumerator.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Description leaves number of galleries indefinite or possibly infinite; physical or computational realization not demonstrated by literary passage. [https://academic.oup.com/book/52881/chapter-abstract/421898241](https://academic.oup.com/book/52881/chapter-abstract/421898241)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publishing context, typographic alphabet, translation and reading.

**CHECKED — source account or excerpt (pass 3):** Printed text as formal specification; mathematical commentary is a later book. [https://academic.oup.com/book/52881/chapter-abstract/421898241](https://academic.oup.com/book/52881/chapter-abstract/421898241)

## Historical

**NOT RETRIEVED — chronological record targets:** 1941 publication and subsequent digital adaptations.

**CHECKED — source account or excerpt (pass 3):** 2008 OUP volume; 1941 story in register; source accessed at abstract level. [https://academic.oup.com/book/52881/chapter-abstract/421898241](https://academic.oup.com/book/52881/chapter-abstract/421898241)


---

# S120 — Mnemosyne Atlas

## Public

**Coordinates:** Aby Warburg; Hamburg; 1920s.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Photographic reproductions are juxtaposed on reconfigurable panels.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Warburg Institute, Bilderatlas Mnemosyne archive description, research lead Claudia Wedepohl. [https://warburg.sas.ac.uk/library-collections/warburg-institute-archive/bilderatlas-mnemosyne](https://warburg.sas.ac.uk/library-collections/warburg-institute-archive/bilderatlas-mnemosyne)

## Operational

**NOT RETRIEVED — operational record targets:** Panel photographs, image inventory, notebooks and unfinished sequences

**CHECKED — source account (pass 2):** Reproductions, diagrams, advertisements and clippings were pinned on wooden boards covered in black Hessian. Images and arrangements repeatedly changed; photographed series preserve successive states. [https://warburg.sas.ac.uk/library-collections/warburg-institute-archive/bilderatlas-mnemosyne](https://warburg.sas.ac.uk/library-collections/warburg-institute-archive/bilderatlas-mnemosyne)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate rearrangements, missing panels and interpretive discrepancies in reconstructions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The best-known 63-panel, 971-item series was photographed after Warburg's October 26, 1929 death. It is evidence of an unfinished configuration, not a completed definitive edition. [https://warburg.sas.ac.uk/library-collections/warburg-institute-archive/bilderatlas-mnemosyne](https://warburg.sas.ac.uk/library-collections/warburg-institute-archive/bilderatlas-mnemosyne)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Kulturwissenschaftliche Bibliothek Warburg, photographic reproductions and mounting materials.

**CHECKED — source account (pass 2):** Warburg's collaborators Fritz Saxl and Gertrud Bing used the photographs in preparing an edition; a later Gombrich effort remained unfinished. [https://warburg.sas.ac.uk/library-collections/warburg-institute-archive/bilderatlas-mnemosyne](https://warburg.sas.ac.uk/library-collections/warburg-institute-archive/bilderatlas-mnemosyne)

## Historical

**NOT RETRIEVED — chronological record targets:** Successive panel configurations, 1929 death and later editions.

**CHECKED — source account (pass 2):** Work began in earnest February 1927; first photographed May 1928, second August–September 1928, final October 1929. The archive links all three versions. [https://warburg.sas.ac.uk/library-collections/warburg-institute-archive/bilderatlas-mnemosyne](https://warburg.sas.ac.uk/library-collections/warburg-institute-archive/bilderatlas-mnemosyne)


---

# S121 — Montage in the Arcades Project

## Public

**Coordinates:** Walter Benjamin; Paris; 1927–40.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Fragments and quotations form an unfinished historical research corpus.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Stanford Humanities Center essay inventories 36 convolutes of unfinished Arcades Project. [https://shc.stanford.edu/arcade/publications/dibur/archives-literary-perspectives-intersections-between-history-and-2](https://shc.stanford.edu/arcade/publications/dibur/archives-literary-perspectives-intersections-between-history-and-2)

## Operational

**NOT RETRIEVED — operational record targets:** Convolutes, notebooks, cited sources and editorial apparatus

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** A: arcades, shops and clerks; B: fashion; C: old Paris and demolitions; H: collector; notes and quotations arranged by thematic headings. [https://shc.stanford.edu/arcade/publications/dibur/archives-literary-perspectives-intersections-between-history-and-2](https://shc.stanford.edu/arcade/publications/dibur/archives-literary-perspectives-intersections-between-history-and-2)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate differences between Benjamin's arrangements and posthumous edition; preserve contradictory notes.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** No unified finished authorial text survives; order of edited publication and manuscript compilation are separate questions. [https://shc.stanford.edu/arcade/publications/dibur/archives-literary-perspectives-intersections-between-history-and-2](https://shc.stanford.edu/arcade/publications/dibur/archives-literary-perspectives-intersections-between-history-and-2)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Paris libraries, exile, manuscript transmission and publication.

**CHECKED — source account or excerpt (pass 3):** Books/documents arranged into folders; archival editions and editorial access. [https://shc.stanford.edu/arcade/publications/dibur/archives-literary-perspectives-intersections-between-history-and-2](https://shc.stanford.edu/arcade/publications/dibur/archives-literary-perspectives-intersections-between-history-and-2)

## Historical

**NOT RETRIEVED — chronological record targets:** 1927–40 research, manuscript custody and editions.

**CHECKED — source account or excerpt (pass 3):** Long-running Paris project, unfinished at Benjamin's death in 1940; later essay is interpretive witness. [https://shc.stanford.edu/arcade/publications/dibur/archives-literary-perspectives-intersections-between-history-and-2](https://shc.stanford.edu/arcade/publications/dibur/archives-literary-perspectives-intersections-between-history-and-2)


---

# S122 — Man with a Movie Camera

## Public

**Coordinates:** Dziga Vertov; Soviet Union; 1929.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** The film incorporates filming, editing and ordinary activity into its own visible construction.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** IDFA archive lists 1929 film, 68 min, producer VUFKU, cinematography Mikhail Kaufman, editing Vertov and Yelizateva Svilova (catalog spelling). [https://www.idfa.nl/en/film/19f5ac37-222e-4551-b946-f238135bc82b/man-with-a-movie-camera/](https://www.idfa.nl/en/film/19f5ac37-222e-4551-b946-f238135bc82b/man-with-a-movie-camera/)

## Operational

**NOT RETRIEVED — operational record targets:** Print, shot list, camera/editor credits and production records

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Filmed action and recording apparatus alternate; paused frame is shown in editing filmstrip; final camera bow. [https://www.idfa.nl/en/film/19f5ac37-222e-4551-b946-f238135bc82b/man-with-a-movie-camera/](https://www.idfa.nl/en/film/19f5ac37-222e-4551-b946-f238135bc82b/man-with-a-movie-camera/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate staging, editorial omissions and differences between film's claims and production practice.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog description credits multiple makers; do not ascribe all camera/edit operations to Vertov alone. Actual print/frame order not independently viewed. [https://www.idfa.nl/en/film/19f5ac37-222e-4551-b946-f238135bc82b/man-with-a-movie-camera/](https://www.idfa.nl/en/film/19f5ac37-222e-4551-b946-f238135bc82b/man-with-a-movie-camera/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Film stock, urban locations, editing apparatus and Soviet film institutions.

**CHECKED — source account or excerpt (pass 3):** Soviet urban documentary, film camera, editing apparatus; festival screenings in later decades. [https://www.idfa.nl/en/film/19f5ac37-222e-4551-b946-f238135bc82b/man-with-a-movie-camera/](https://www.idfa.nl/en/film/19f5ac37-222e-4551-b946-f238135bc82b/man-with-a-movie-camera/)

## Historical

**NOT RETRIEVED — chronological record targets:** Kino-Eye work, 1929 release and subsequent restoration.

**CHECKED — source account or excerpt (pass 3):** IDFA screenings listed 1990, 2006, 2012, 2015. [https://www.idfa.nl/en/film/19f5ac37-222e-4551-b946-f238135bc82b/man-with-a-movie-camera/](https://www.idfa.nl/en/film/19f5ac37-222e-4551-b946-f238135bc82b/man-with-a-movie-camera/)


---

# S123 — WE: Variant of a Manifesto

## Public

**Coordinates:** Dziga Vertov; Kino-Fot; 1922.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Relations and intervals between movements are articulated as cinematic organizing material.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Early Soviet Cinema repository indexes We: Variant of a Manifesto with 1922 and 1984 dates. [https://cdm15851.contentdm.oclc.org/digital/collection/p15851coll19/id/44/](https://cdm15851.contentdm.oclc.org/digital/collection/p15851coll19/id/44/)

## Operational

**NOT RETRIEVED — operational record targets:** Original manifesto, publication issue, translations and later statements

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Catalog notes two accompanying illustrations, Rodchenko abstract drawing dated 1915 and an interval diagram. [https://cdm15851.contentdm.oclc.org/digital/collection/p15851coll19/id/44/](https://cdm15851.contentdm.oclc.org/digital/collection/p15851coll19/id/44/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare terms across translations and manifesto claims with actual films.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** English translation is from Michelson/O'Brien 1984 edition, not the original Kino-fot printing; original page and graphic comparison pending. [https://cdm15851.contentdm.oclc.org/digital/collection/p15851coll19/id/44/](https://cdm15851.contentdm.oclc.org/digital/collection/p15851coll19/id/44/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Periodical publication, Soviet filmmaking resources and collective work.

**CHECKED — source account or excerpt (pass 3):** Magazine, diagrams, translated collected writings at University of California Press. [https://cdm15851.contentdm.oclc.org/digital/collection/p15851coll19/id/44/](https://cdm15851.contentdm.oclc.org/digital/collection/p15851coll19/id/44/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1922 manifesto, later Kino-Eye texts and anthologies.

**CHECKED — source account or excerpt (pass 3):** Kinok group formed 1919; 1922 printed variant; 1984 English source. [https://cdm15851.contentdm.oclc.org/digital/collection/p15851coll19/id/44/](https://cdm15851.contentdm.oclc.org/digital/collection/p15851coll19/id/44/)


---

# S124 — La Région Centrale

## Public

**Coordinates:** Michael Snow; Quebec; 1971.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A motorized camera produces programmed spatial movements.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Art Canada Institute documents 1971 16mm color/sound film as 180 min. [https://artbooks.artcanada.com/michael-snow/key-works/la-region-centrale](https://artbooks.artcanada.com/michael-snow/key-works/la-region-centrale)

**CHECKED — source account or excerpt (pass 3):** Pompidou accession AM 1975-F0298, La Région centrale, 1970–71, duration 3h15. [https://www.centrepompidou.fr/en/ressources/oeuvre/cjyXzjM](https://www.centrepompidou.fr/en/ressources/oeuvre/cjyXzjM)

## Operational

**NOT RETRIEVED — operational record targets:** Camera rig diagrams, control instructions, footage and production notes

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Engineer Pierre Abeloos built a remote-controlled camera machine; helicopter delivered crew; five hours raw footage edited into 17 episodes. Machine later reused in De La (1972). [https://artbooks.artcanada.com/michael-snow/key-works/la-region-centrale](https://artbooks.artcanada.com/michael-snow/key-works/la-region-centrale)

**CHECKED — source account or excerpt (pass 3):** 16mm color sound; credits Joyce Wieland as assistant and Bernard Goussard sound; pan/360° camera movements. [https://www.centrepompidou.fr/en/ressources/oeuvre/cjyXzjM](https://www.centrepompidou.fr/en/ressources/oeuvre/cjyXzjM)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover actual motion sequences, apparatus constraints and operator involvement.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** ACI dates final-day photograph October 1969; Pompidou catalog dates shooting December 1970 and length 195 min; versions/dates unresolved. [https://artbooks.artcanada.com/michael-snow/key-works/la-region-centrale](https://artbooks.artcanada.com/michael-snow/key-works/la-region-centrale)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog locates filming December 1970, unlike ACI photograph's 1969 date; duration differs from ACI's 180 min. No film copy compared. [https://www.centrepompidou.fr/en/ressources/oeuvre/cjyXzjM](https://www.centrepompidou.fr/en/ressources/oeuvre/cjyXzjM)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Remote landscape, transport, camera motors and film stock.

**CHECKED — source account or excerpt (pass 3):** Remote Quebec mountaintop, helicopter access, camera machine and electronic pulse soundtrack. [https://artbooks.artcanada.com/michael-snow/key-works/la-region-centrale](https://artbooks.artcanada.com/michael-snow/key-works/la-region-centrale)

**CHECKED — source account or excerpt (pass 3):** 1975 purchase; six distributors listed including Canyon Cinema and MoMA. [https://www.centrepompidou.fr/en/ressources/oeuvre/cjyXzjM](https://www.centrepompidou.fr/en/ressources/oeuvre/cjyXzjM)

## Historical

**NOT RETRIEVED — chronological record targets:** 1971 filming, screenings and technical descriptions.

**CHECKED — source account or excerpt (pass 3):** Raw filming and edited release separated; later machine converted for four-monitor video installation. [https://artbooks.artcanada.com/michael-snow/key-works/la-region-centrale](https://artbooks.artcanada.com/michael-snow/key-works/la-region-centrale)

**CHECKED — source account or excerpt (pass 3):** Catalog dates creation 1970–71 and acquisition 1975. [https://www.centrepompidou.fr/en/ressources/oeuvre/cjyXzjM](https://www.centrepompidou.fr/en/ressources/oeuvre/cjyXzjM)


---

# S125 — Wavelength

## Public

**Coordinates:** Michael Snow; Toronto; 1967.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A constrained camera trajectory organizes cinematic duration.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** ACI record dates Wavelength to 1966–67, 16mm color/sound, 45 min, National Gallery of Canada. [https://artbooks.artcanada.com/michael-snow/key-works/wavelength](https://artbooks.artcanada.com/michael-snow/key-works/wavelength)

**CHECKED — source account or excerpt (pass 3):** TIFF Canadian Film Encyclopedia catalogs 1967 45-min film, sound by Ted Wolff and Snow as director/editor/cinematographer. [https://cfe.tiff.net/content/films/wavelength](https://cfe.tiff.net/content/films/wavelength)

## Operational

**NOT RETRIEVED — operational record targets:** Film print, production notes, shot and zoom records, sound track

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Zoom from studio view toward photograph of waves; four human events occur within narrowing field. [https://artbooks.artcanada.com/michael-snow/key-works/wavelength](https://artbooks.artcanada.com/michael-snow/key-works/wavelength)

**CHECKED — source account or excerpt (pass 3):** Sine wave rises from 50 to 12,000 cycles/s; zoom includes jolts and shot changes. [https://cfe.tiff.net/content/films/wavelength](https://cfe.tiff.net/content/films/wavelength)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate discontinuities, filters, edits and events concealed by shorthand of one zoom.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** TIFF lists black-and-white format for same 45-min film; material/print discrepancy remains. Single organizing zoom should not imply unedited continuous take. [https://artbooks.artcanada.com/michael-snow/key-works/wavelength](https://artbooks.artcanada.com/michael-snow/key-works/wavelength)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog's black-and-white designation conflicts with ACI's color record; inspect version and physical print. [https://cfe.tiff.net/content/films/wavelength](https://cfe.tiff.net/content/films/wavelength)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Loft, camera, zoom lens, film stocks and sound playback.

**CHECKED — source account or excerpt (pass 3):** Snow's painting studio, fixed camera position and photograph. [https://artbooks.artcanada.com/michael-snow/key-works/wavelength](https://artbooks.artcanada.com/michael-snow/key-works/wavelength)

**CHECKED — source account or excerpt (pass 3):** 80-foot urban loft, 16mm print, credits include Joyce Wieland and Hollis Frampton. [https://cfe.tiff.net/content/films/wavelength](https://cfe.tiff.net/content/films/wavelength)

## Historical

**NOT RETRIEVED — chronological record targets:** 1967 production, screening history and critical readings.

**CHECKED — source account or excerpt (pass 3):** Shot one week December 1966; edited and screened early 1967. [https://artbooks.artcanada.com/michael-snow/key-works/wavelength](https://artbooks.artcanada.com/michael-snow/key-works/wavelength)

**CHECKED — source account or excerpt (pass 3):** 1967 film; retrospective catalog. [https://cfe.tiff.net/content/films/wavelength](https://cfe.tiff.net/content/films/wavelength)


---

# S126 — Film in Which There Appear Edge Lettering, Sprocket Holes, Dirt Particles, Etc.

## Public

**Coordinates:** Owen Land; 1966.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Physical features of film become visible content.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Pompidou AM 1975-F0201 catalogs Owen Land film, 1965–66, 5:10 duration. [https://www.centrepompidou.fr/en/ressources/oeuvre/cajbddq](https://www.centrepompidou.fr/en/ressources/oeuvre/cajbddq)

## Operational

**NOT RETRIEVED — operational record targets:** Film print, leader/edge markings, projection aperture and catalog record

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** 16mm color silent; catalog notes a 20-min double-projection version. [https://www.centrepompidou.fr/en/ressources/oeuvre/cajbddq](https://www.centrepompidou.fr/en/ressources/oeuvre/cajbddq)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate how different prints and digital transfers alter what can be observed.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Film-Makers' Cooperative lists 4.5-min 1966 version and different word order in title; compare projection and print variants. [https://www.centrepompidou.fr/en/ressources/oeuvre/cajbddq](https://www.centrepompidou.fr/en/ressources/oeuvre/cajbddq)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Film gauge, projection equipment and conservation conditions.

**CHECKED — source account or excerpt (pass 3):** 1975 acquisition, London Film-Makers Co-op distributor; image reference 4N54548. [https://www.centrepompidou.fr/en/ressources/oeuvre/cajbddq](https://www.centrepompidou.fr/en/ressources/oeuvre/cajbddq)

## Historical

**NOT RETRIEVED — chronological record targets:** 1966 work, subsequent prints and distribution.

**CHECKED — source account or excerpt (pass 3):** Multiple material versions are documented, not resolved. [https://www.centrepompidou.fr/en/ressources/oeuvre/cajbddq](https://www.centrepompidou.fr/en/ressources/oeuvre/cajbddq)


---

# S127 — A Movie

## Public

**Coordinates:** Bruce Conner; 1958.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Existing film fragments are assembled into new temporal relationships.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Pompidou AM 1977-F1004 catalogs Bruce Conner A Movie (1958), 11:40, 16mm black-and-white sound. [https://www.centrepompidou.fr/en/ressources/oeuvre/c79rap](https://www.centrepompidou.fr/en/ressources/oeuvre/c79rap)

## Operational

**NOT RETRIEVED — operational record targets:** Source fragments, edit sequence, soundtrack and film print

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Keywords include found footage and appropriation; detailed editing log not supplied by record. [https://www.centrepompidou.fr/en/ressources/oeuvre/c79rap](https://www.centrepompidou.fr/en/ressources/oeuvre/c79rap)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate unidentified footage, source contexts, rights and differences among releases.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** MoMA object 1750.2015 lists 12 min; rounding or different print cannot be established here. [https://www.centrepompidou.fr/en/ressources/oeuvre/c79rap](https://www.centrepompidou.fr/en/ressources/oeuvre/c79rap)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Found-film availability, editing bench and distribution.

**CHECKED — source account or excerpt (pass 3):** 1977 Pompidou purchase; MoMA/SFMOMA joint purchase recorded separately. [https://www.centrepompidou.fr/en/ressources/oeuvre/c79rap](https://www.centrepompidou.fr/en/ressources/oeuvre/c79rap)

## Historical

**NOT RETRIEVED — chronological record targets:** 1958 film, later preservation and critical accounts.

**CHECKED — source account or excerpt (pass 3):** 1958 film, distinct later institutional acquisitions. [https://www.centrepompidou.fr/en/ressources/oeuvre/c79rap](https://www.centrepompidou.fr/en/ressources/oeuvre/c79rap)


---

# S128 — The Clock

## Public

**Coordinates:** Christian Marclay; 2010.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Film fragments are assembled into a 24-hour work synchronized to local time.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** MoMA object PG819.2011 lists 2010 video with color, black-and-white and sound, 24 hours. [https://www.moma.org/collection/works/152288](https://www.moma.org/collection/works/152288)

**CHECKED — source account or excerpt (pass 3):** MoMA exhibition account identifies thousands of synchronized clips. [https://www.moma.org/calendar/exhibitions/5746?gclsrc=aw.ds](https://www.moma.org/calendar/exhibitions/5746?gclsrc=aw.ds)

## Operational

**NOT RETRIEVED — operational record targets:** Clip inventory, edit timeline, clock sync and installation instructions

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Film and TV clips assembled by Marclay and assistants over three years to tell time. [https://www.moma.org/collection/works/152288](https://www.moma.org/collection/works/152288)

**CHECKED — source account or excerpt (pass 3):** Local clock time determines alignment of fictional scenes; e.g. 12:20 a.m. and 11:53 a.m. [https://www.moma.org/calendar/exhibitions/5746?gclsrc=aw.ds](https://www.moma.org/calendar/exhibitions/5746?gclsrc=aw.ds)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover missing time slots, assistant search labor and source rights; compare local presentation.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog not an edit decision list; not on view at retrieval. [https://www.moma.org/collection/works/152288](https://www.moma.org/collection/works/152288)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** No recording permitted in exhibition; finite seating and queuing restrict full-duration viewing. [https://www.moma.org/calendar/exhibitions/5746?gclsrc=aw.ds](https://www.moma.org/calendar/exhibitions/5746?gclsrc=aw.ds)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Gallery schedule, playback system, licensing and viewer duration.

**CHECKED — source account or excerpt (pass 3):** Promised gift, collection of Jill and Peter Kraus; media and performance department. [https://www.moma.org/collection/works/152288](https://www.moma.org/collection/works/152288)

**CHECKED — source account or excerpt (pass 3):** Assistant research, exhibition schedule, seating, curatorial team. [https://www.moma.org/calendar/exhibitions/5746?gclsrc=aw.ds](https://www.moma.org/calendar/exhibitions/5746?gclsrc=aw.ds)

## Historical

**NOT RETRIEVED — chronological record targets:** 2010 premiere, institutional acquisition and installations.

**CHECKED — source account or excerpt (pass 3):** 2010 work, accession-number layer 2011. [https://www.moma.org/collection/works/152288](https://www.moma.org/collection/works/152288)

**CHECKED — source account or excerpt (pass 3):** Exhibition account distinct from collection record. [https://www.moma.org/calendar/exhibitions/5746?gclsrc=aw.ds](https://www.moma.org/calendar/exhibitions/5746?gclsrc=aw.ds)


---

# S129 — Soft Cinema

## Public

**Coordinates:** Lev Manovich and Andreas Kratky; 2002–05.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Database selection, screen layout and cinematic rules produce variable compositions.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** MIT Press lists DVD ISBN 9780262134569, May 20, 2005, Manovich and Kratky. [https://mitpress.mit.edu/9780262134569/soft-cinema/](https://mitpress.mit.edu/9780262134569/soft-cinema/)

## Operational

**NOT RETRIEVED — operational record targets:** Database, selection software, film outputs, DVD/book and interface

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Mission to Earth uses variable multiframe layout; Absences uses surveillance-related algorithms for editing; Texas selects visuals, sounds, narrative and identity from databases. [https://mitpress.mit.edu/9780262134569/soft-cinema/](https://mitpress.mit.edu/9780262134569/soft-cinema/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare algorithmic selection with human-authored media and constraints; recover non-repeating versus repeated choices.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher claims indefinitely variable sequences and different versions at each DVD viewing; no playback or variation count independently verified. [https://mitpress.mit.edu/9780262134569/soft-cinema/](https://mitpress.mit.edu/9780262134569/soft-cinema/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Software, media storage, screen layout and publication.

**CHECKED — source account or excerpt (pass 3):** DVD $32 at retrieval; artists, music and architecture collaborators credited; custom software. [https://mitpress.mit.edu/9780262134569/soft-cinema/](https://mitpress.mit.edu/9780262134569/soft-cinema/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2002 installations, 2005 DVD/book and subsequent versions.

**CHECKED — source account or excerpt (pass 3):** Three years of research culminate in 2005 publication, 2002–05 in register. [https://mitpress.mit.edu/9780262134569/soft-cinema/](https://mitpress.mit.edu/9780262134569/soft-cinema/)


---

# S130 — Database of Virtual Art / Archive of Digital Art

## Public

**Coordinates:** Oliver Grau and collaborators; 1999 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Technological and institutional relationships are indexed alongside computational artworks.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** University Krems project describes ADA founded in 1999 by Oliver Grau. [https://www.donau-uni.ac.at/en/university/faculties/education-arts-architecture/departments/arts-cultural-studies/research/projects/ada---archive-of-digital-art.html](https://www.donau-uni.ac.at/en/university/faculties/education-arts-architecture/departments/arts-cultural-studies/research/projects/ada---archive-of-digital-art.html)

## Operational

**NOT RETRIEVED — operational record targets:** Database schema, artist entries, media records and archive versions

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Community-supplied data and semantic web features connect art, aesthetics and technology; page reports 947 artists/scholars, 4,060 bibliography entries and over 601 members. [https://www.donau-uni.ac.at/en/university/faculties/education-arts-architecture/departments/arts-cultural-studies/research/projects/ada---archive-of-digital-art.html](https://www.donau-uni.ac.at/en/university/faculties/education-arts-architecture/departments/arts-cultural-studies/research/projects/ada---archive-of-digital-art.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Identify incomplete technical descriptions and uneven geographical/institutional coverage.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Page's approximate counts and comprehensiveness claims are institution-reported; no dated full export or item audit retrieved. [https://www.donau-uni.ac.at/en/university/faculties/education-arts-architecture/departments/arts-cultural-studies/research/projects/ada---archive-of-digital-art.html](https://www.donau-uni.ac.at/en/university/faculties/education-arts-architecture/departments/arts-cultural-studies/research/projects/ada---archive-of-digital-art.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Research funding, hosting, contributor rights and metadata maintenance.

**CHECKED — source account or excerpt (pass 3):** Advisory board, academic editors and external programmers; university digital-humanities lab. [https://www.donau-uni.ac.at/en/university/faculties/education-arts-architecture/departments/arts-cultural-studies/research/projects/ada---archive-of-digital-art.html](https://www.donau-uni.ac.at/en/university/faculties/education-arts-architecture/departments/arts-cultural-studies/research/projects/ada---archive-of-digital-art.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Database launch, redesigns and successor archive.

**CHECKED — source account or excerpt (pass 3):** 1999 foundation; subsequent community archive features constitute later layers. [https://www.donau-uni.ac.at/en/university/faculties/education-arts-architecture/departments/arts-cultural-studies/research/projects/ada---archive-of-digital-art.html](https://www.donau-uni.ac.at/en/university/faculties/education-arts-architecture/departments/arts-cultural-studies/research/projects/ada---archive-of-digital-art.html)


---

# S131 — Variable Media Questionnaire

## Public

**Coordinates:** Guggenheim Museum and Variable Media Network; early 2000s.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Works are described by behavior and possible future transformations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Guggenheim describes the Variable Media Initiative and May 2004 Echoes of Art symposium. [https://www.guggenheim.org/conservation/the-variable-media-initiative](https://www.guggenheim.org/conservation/the-variable-media-initiative)

## Operational

**NOT RETRIEVED — operational record targets:** Questionnaire versions, artist responses, conservation case records

**CHECKED — source account (pass 2):** Artists, conservators and media specialists compared preservation strategies and surveyed judgments of emulated artworks. [https://www.guggenheim.org/conservation/the-variable-media-initiative](https://www.guggenheim.org/conservation/the-variable-media-initiative)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate artist disagreement over migration, emulation and reinterpretation.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Original questionnaire forms and response datasets not retrieved; symposium debates should not be represented as unanimous findings. [https://www.guggenheim.org/conservation/the-variable-media-initiative](https://www.guggenheim.org/conservation/the-variable-media-initiative)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Museum conservation, intellectual property and changing hardware.

**CHECKED — source account (pass 2):** Museum and conservation program; digital culture preservation also considered outside institutions. [https://www.guggenheim.org/conservation/the-variable-media-initiative](https://www.guggenheim.org/conservation/the-variable-media-initiative)

## Historical

**NOT RETRIEVED — chronological record targets:** Network formation, questionnaire versions and case studies.

**CHECKED — source account (pass 2):** The symposium focused on Erl King emulation and retrospective gaming cultures. [https://www.guggenheim.org/conservation/the-variable-media-initiative](https://www.guggenheim.org/conservation/the-variable-media-initiative)


---

# S132 — Rhizome ArtBase

## Public

**Coordinates:** Rhizome; 1999 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Networked artworks are archived along with dependencies and interaction contexts.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Rhizome's November 30, 2026 relaunch announcement records 2,351 works and an archive established in 1999. [https://cdn.rhizome.org/editorial/2026/nov/30/rhizome-is-relaunching-artbaseour-archive-of-2351-works-of-born-digital-art/](https://cdn.rhizome.org/editorial/2026/nov/30/rhizome-is-relaunching-artbaseour-archive-of-2351-works-of-born-digital-art/)

**CHECKED — source account (pass 2):** April 26, 2021 institutional announcement records more than 2,200 works at that time. [https://old.rhizome.org/editorial/2021/apr/26/the-artbase-relaunches-welcome-to-linked-open-data/](https://old.rhizome.org/editorial/2021/apr/26/the-artbase-relaunches-welcome-to-linked-open-data/)

## Operational

**NOT RETRIEVED — operational record targets:** ArtBase records, source files, URLs, captures and preservation policies

**CHECKED — source account (pass 2):** Wikibase supplies knowledge-base storage; Snowman generates presentation; full-text search and technical-history timelines describe changing artwork manifestations. [https://cdn.rhizome.org/editorial/2026/nov/30/rhizome-is-relaunching-artbaseour-archive-of-2351-works-of-born-digital-art/](https://cdn.rhizome.org/editorial/2026/nov/30/rhizome-is-relaunching-artbaseour-archive-of-2351-works-of-born-digital-art/)

**CHECKED — source account (pass 2):** Introduced linked open data, revised presentation and accession infrastructure. [https://old.rhizome.org/editorial/2021/apr/26/the-artbase-relaunches-welcome-to-linked-open-data/](https://old.rhizome.org/editorial/2021/apr/26/the-artbase-relaunches-welcome-to-linked-open-data/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate link rot, missing dependencies, rejected submissions and rights limits.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Rhizome acknowledges gaps and biases from the 1999–2010 open accession policy and explicitly states that not every cataloged work is fully archived. Accessible/inaccessible filtering remains necessary. [https://cdn.rhizome.org/editorial/2026/nov/30/rhizome-is-relaunching-artbaseour-archive-of-2351-works-of-born-digital-art/](https://cdn.rhizome.org/editorial/2026/nov/30/rhizome-is-relaunching-artbaseour-archive-of-2351-works-of-born-digital-art/)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The 2021 count is not the 2026 count; revised data infrastructure does not imply restoration of every work. [https://old.rhizome.org/editorial/2021/apr/26/the-artbase-relaunches-welcome-to-linked-open-data/](https://old.rhizome.org/editorial/2021/apr/26/the-artbase-relaunches-welcome-to-linked-open-data/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Hosting, browser versions, server software and archival access.

**CHECKED — source account (pass 2):** Relaunch led by Dragan Espenschied and Nicole Savoy; current accession by invitation, anthologies and targeted calls. [https://cdn.rhizome.org/editorial/2026/nov/30/rhizome-is-relaunching-artbaseour-archive-of-2351-works-of-born-digital-art/](https://cdn.rhizome.org/editorial/2026/nov/30/rhizome-is-relaunching-artbaseour-archive-of-2351-works-of-born-digital-art/)

**CHECKED — source account (pass 2):** Preservation-team redesign work had begun in 2014 under Dragan Espenschied. [https://old.rhizome.org/editorial/2021/apr/26/the-artbase-relaunches-welcome-to-linked-open-data/](https://old.rhizome.org/editorial/2021/apr/26/the-artbase-relaunches-welcome-to-linked-open-data/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1999 launch, preservation initiatives and ArtBase redesign.

**CHECKED — source account (pass 2):** The 2026 redesign follows earlier archive reimplementation and metadata changes; an inception date does not identify the date of a preserved manifestation. [https://cdn.rhizome.org/editorial/2026/nov/30/rhizome-is-relaunching-artbaseour-archive-of-2351-works-of-born-digital-art/](https://cdn.rhizome.org/editorial/2026/nov/30/rhizome-is-relaunching-artbaseour-archive-of-2351-works-of-born-digital-art/)

**CHECKED — source account (pass 2):** Separate 2021 and 2026 relaunch records preserve changing descriptions of the archive. [https://old.rhizome.org/editorial/2021/apr/26/the-artbase-relaunches-welcome-to-linked-open-data/](https://old.rhizome.org/editorial/2021/apr/26/the-artbase-relaunches-welcome-to-linked-open-data/)


---

# S133 — Webrecorder

## Public

**Coordinates:** Rhizome and subsequent Webrecorder projects; 2010s onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Web sessions become capture/replay artifacts.

**Source leads (not all inspected):** [https://webrecorder.net/](https://webrecorder.net/)

**CHECKED — source account (pass 2):** Project site describes open-source tools for archiving interactive web content. [https://webrecorder.net/](https://webrecorder.net/)

## Operational

**NOT RETRIEVED — operational record targets:** WARC/WACZ files, browser network records, replay engine and demo collections

**CHECKED — source account (pass 2):** Browsertrix, ArchiveWeb.page and ReplayWeb.page separate automated collection, manual capture and replay; developer tools and format specs are linked. [https://webrecorder.net/](https://webrecorder.net/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare captured behavior with live behavior; locate server-side actions and missing responses.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Claims of interactive archival completeness need capture-and-replay tests, particularly for dynamic dependencies. Current product page does not document every early Rhizome deployment. [https://webrecorder.net/](https://webrecorder.net/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Browser/network stack, storage, dynamic services and access permissions.

**CHECKED — source account (pass 2):** Browser-based tools and paid institutional/individual platform plans. [https://webrecorder.net/](https://webrecorder.net/)

## Historical

**NOT RETRIEVED — chronological record targets:** Early Webrecorder, ReplayWeb.page, Browsertrix and file-format changes.

**CHECKED — source account (pass 2):** Earlier project history remains to be retrieved separately from current services. [https://webrecorder.net/](https://webrecorder.net/)


---

# S134 — Emulation-as-a-Service Infrastructure

## Public

**Coordinates:** Yale University and collaborators.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Historical software is made available via reconstructed execution environments.

**Source leads (not all inspected):** [https://www.eaasi.org/](https://www.eaasi.org/)

**CHECKED — source account (pass 2):** Society of American Archivists description of EaaSI, led by Yale University Library's Digital Preservation Services with named partner organizations. [https://www2.archivists.org/groups/design-records-section/emulation-as-a-service-infrastructure](https://www2.archivists.org/groups/design-records-section/emulation-as-a-service-infrastructure)

## Operational

**NOT RETRIEVED — operational record targets:** Environment manifests, disk images, emulators, object records and access policies

**CHECKED — source account (pass 2):** Distributed emulation environment and installation-media sharing, software cataloging, environment configuration, Wikidata-related description and end-user-access prototypes. [https://www2.archivists.org/groups/design-records-section/emulation-as-a-service-infrastructure](https://www2.archivists.org/groups/design-records-section/emulation-as-a-service-infrastructure)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate software licensing restrictions and differences from original hardware/user experience.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The announcement describes work and goals rather than independent validation of every emulated environment. The eaasi.org address was not accessible in this pass. [https://www2.archivists.org/groups/design-records-section/emulation-as-a-service-infrastructure](https://www2.archivists.org/groups/design-records-section/emulation-as-a-service-infrastructure)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Servers, emulator dependencies, collections, access management and funding.

**CHECKED — source account (pass 2):** Sloan Foundation and Mellon Foundation sponsorship; partners include OpenSLX, DataCurrent, PortalMedia, Educopia and Software Preservation Network. [https://www2.archivists.org/groups/design-records-section/emulation-as-a-service-infrastructure](https://www2.archivists.org/groups/design-records-section/emulation-as-a-service-infrastructure)

## Historical

**NOT RETRIEVED — chronological record targets:** EaaSI project history, participating institutions and releases.

**CHECKED — source account (pass 2):** Distinguish the original Emulation-as-a-Service software from the subsequent infrastructure and institutional network. [https://www2.archivists.org/groups/design-records-section/emulation-as-a-service-infrastructure](https://www2.archivists.org/groups/design-records-section/emulation-as-a-service-infrastructure)


---

# S135 — Diary of a Camper

## Public

**Coordinates:** United Ranger Films; Quake; October 1996.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Game-engine performance becomes a narrative film.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Retrospective entry dates Rangers release October 26, 1996. [https://en.wikipedia.org/wiki/Diary_of_a_Camper](https://en.wikipedia.org/wiki/Diary_of_a_Camper)

## Operational

**NOT RETRIEVED — operational record targets:** Original demo file, credits, replay and later video transfers

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Eric Fowler created tools to splice DEM sequences, reposition camera and add text; Heath Brown credited with story, Matt Van Sickler direction/camera. [https://en.wikipedia.org/wiki/Diary_of_a_Camper](https://en.wikipedia.org/wiki/Diary_of_a_Camper)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare event recording with circulated MP4 versions; locate changes in camera and sound.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Secondary account; original release notes and DEM binary not retrieved; first-machinima designation not settled here. [https://en.wikipedia.org/wiki/Diary_of_a_Camper](https://en.wikipedia.org/wiki/Diary_of_a_Camper)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Quake engine/assets, networked players and distribution.

**CHECKED — source account or excerpt (pass 3):** Quake executable, networked players and custom demo tools. [https://en.wikipedia.org/wiki/Diary_of_a_Camper](https://en.wikipedia.org/wiki/Diary_of_a_Camper)

## Historical

**NOT RETRIEVED — chronological record targets:** 1996 release, machinima terminology and later conversions.

**CHECKED — source account or excerpt (pass 3):** 1996 production; later historical terminology. [https://en.wikipedia.org/wiki/Diary_of_a_Camper](https://en.wikipedia.org/wiki/Diary_of_a_Camper)


---

# S136 — Quake demo format

## Public

**Coordinates:** id Software; 1996.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** An engine-event recording preserves a game session differently from pixels.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Uwe Girlich's Quake DEM format specification v1.0.2 dates July 30, 1996 and covers Quake 0.91–1.01. [https://www.gamers.org/dEngine/quake/Qdem/dem-1.0.2.html](https://www.gamers.org/dEngine/quake/Qdem/dem-1.0.2.html)

**CHECKED — source account or excerpt (pass 3):** Later DEM specification documents record, playdemo and timedemo commands. [https://demospecs.half-empty.de/dem/dem.html](https://demospecs.half-empty.de/dem/dem.html)

## Operational

**NOT RETRIEVED — operational record targets:** Demo specification, sample .dem files, source replay code and native output

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Companion architecture description traces server-to-client messages recorded with timing and view information; playback reconstructs the client-side scene. [https://www.gamers.org/dEngine/quake/Qdem/dem-1.0.2.html](https://www.gamers.org/dEngine/quake/Qdem/dem-1.0.2.html)

**CHECKED — source account or excerpt (pass 3):** Multiplayer recording described with listen-server constraints. [https://demospecs.half-empty.de/dem/dem.html](https://demospecs.half-empty.de/dem/dem.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Identify dependencies on engine version, map assets and messages; test replay divergence.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** A DEM is not a screen recording or a complete authoritative server simulation; completeness depends on recorded message stream. [https://www.gamers.org/dEngine/quake/Qdem/dem-1.0.2.html](https://www.gamers.org/dEngine/quake/Qdem/dem-1.0.2.html)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** File size can grow unpredictably; recording and playback limitations differ from cinematic editing. [https://demospecs.half-empty.de/dem/dem.html](https://demospecs.half-empty.de/dem/dem.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Engine runtime, binary format, assets and hardware.

**CHECKED — source account or excerpt (pass 3):** Network protocol, game assets and compatible client executable are necessary. [https://www.gamers.org/dEngine/quake/Qdem/dem-1.0.2.html](https://www.gamers.org/dEngine/quake/Qdem/dem-1.0.2.html)

**CHECKED — source account or excerpt (pass 3):** Disk space and client version constrain preservation. [https://demospecs.half-empty.de/dem/dem.html](https://demospecs.half-empty.de/dem/dem.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Quake releases, source release and demo-tool development.

**CHECKED — source account or excerpt (pass 3):** Contemporary reverse-engineering documentation, not original id Software design notes. [https://www.gamers.org/dEngine/quake/Qdem/dem-1.0.2.html](https://www.gamers.org/dEngine/quake/Qdem/dem-1.0.2.html)

**CHECKED — source account or excerpt (pass 3):** 1999 revision of community format documentation. [https://demospecs.half-empty.de/dem/dem.html](https://demospecs.half-empty.de/dem/dem.html)


---

# S137 — The Movies

## Public

**Coordinates:** Lionhead Studios; 2005.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Game activity and virtual filmmaking share a commercial software environment.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** MobyGames catalogs Lionhead's The Movies as a movie-studio simulation. [https://www.mobygames.com/game/20117/the-movies/](https://www.mobygames.com/game/20117/the-movies/)

**CHECKED — source account or excerpt (pass 3):** Release register lists US Windows launch November 8, 2005, Activision and Lionhead. [https://www.mobygames.com/game/20117/the-movies/releases/](https://www.mobygames.com/game/20117/the-movies/releases/)

## Operational

**NOT RETRIEVED — operational record targets:** Studio simulation, advanced movie maker, film exports and community uploads

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Hire cast and crew, construct genre-specific sets, manage scripts, reviews, casting and awards; save and share produced films. [https://www.mobygames.com/game/20117/the-movies/](https://www.mobygames.com/game/20117/the-movies/)

**CHECKED — source account or excerpt (pass 3):** Catalog separates release/platform records and technologies. [https://www.mobygames.com/game/20117/the-movies/releases/](https://www.mobygames.com/game/20117/the-movies/releases/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate limits on editing, available performances and lost online content.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog description does not establish the actual complexity of the Advanced Movie Maker or archival accessibility of user films. [https://www.mobygames.com/game/20117/the-movies/](https://www.mobygames.com/game/20117/the-movies/)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Port/version equivalence not established by shared title. [https://www.mobygames.com/game/20117/the-movies/releases/](https://www.mobygames.com/game/20117/the-movies/releases/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** PC hardware, licensing, online hosting and community access.

**CHECKED — source account or excerpt (pass 3):** Commercial Windows game; separate studio simulation and production affordances. [https://www.mobygames.com/game/20117/the-movies/](https://www.mobygames.com/game/20117/the-movies/)

**CHECKED — source account or excerpt (pass 3):** Criterion and Macrovision technologies listed. [https://www.mobygames.com/game/20117/the-movies/releases/](https://www.mobygames.com/game/20117/the-movies/releases/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2005 release, expansion, community films and service closure.

**CHECKED — source account or excerpt (pass 3):** 2005 original release; retrospective catalog. [https://www.mobygames.com/game/20117/the-movies/](https://www.mobygames.com/game/20117/the-movies/)

**CHECKED — source account or excerpt (pass 3):** Dated release metadata. [https://www.mobygames.com/game/20117/the-movies/releases/](https://www.mobygames.com/game/20117/the-movies/releases/)


---

# S138 — Source Filmmaker

## Public

**Coordinates:** Valve; public beta; 2012.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Game-engine scenes become editable cinematic performances.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Valve's June 27, 2012 announcement links Source Filmmaker release with Meet the Pyro. [https://www.sourcefilmmaker.com/post.php?id=7948&p=1](https://www.sourcefilmmaker.com/post.php?id=7948&p=1)

## Operational

**NOT RETRIEVED — operational record targets:** Animation timeline, scene files, models, cameras and rendered clips

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Shared Source assets and iterative visual editing support production inside the game-engine ecosystem. [https://www.sourcefilmmaker.com/post.php?id=7948&p=1](https://www.sourcefilmmaker.com/post.php?id=7948&p=1)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate game-to-film differences, asset dependencies and export limitations.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher claim about shared production assets does not establish reversibility from film to arbitrary game mechanics. [https://www.sourcefilmmaker.com/post.php?id=7948&p=1](https://www.sourcefilmmaker.com/post.php?id=7948&p=1)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Source engine, Steam distribution, GPU and licensed assets.

**CHECKED — source account or excerpt (pass 3):** Steam distribution and compatible Source content. [https://www.sourcefilmmaker.com/post.php?id=7948&p=1](https://www.sourcefilmmaker.com/post.php?id=7948&p=1)

## Historical

**NOT RETRIEVED — chronological record targets:** Internal Valve use, public beta and updates.

**CHECKED — source account or excerpt (pass 3):** Public beta period, ninth animated short. [https://www.sourcefilmmaker.com/post.php?id=7948&p=1](https://www.sourcefilmmaker.com/post.php?id=7948&p=1)


---

# S139 — Rockstar Editor

## Public

**Coordinates:** Grand Theft Auto V; PC release; 2015.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Gameplay capture is transformed through virtual camera and editing operations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Rockstar announcement April 13, 2015 introduces the Editor immediately before PC launch. [https://www.rockstargames.com/newswire/article/4k41288381a711/introducing-the-rockstar-editor](https://www.rockstargames.com/newswire/article/4k41288381a711/introducing-the-rockstar-editor)

**CHECKED — source account or excerpt (pass 3):** Rockstar support update April 26, 2024 gives recording instructions. [https://support.rockstargames.com/articles/4gZPiqdUZD8ZhaJ81IPDJr/how-to-record-clips-and-access-the-rockstar-editor-in-gtav-on-pc](https://support.rockstargames.com/articles/4gZPiqdUZD8ZhaJ81IPDJr/how-to-record-clips-and-access-the-rockstar-editor-in-gtav-on-pc)

## Operational

**NOT RETRIEVED — operational record targets:** Clip records, editor timeline, camera controls and export settings

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Recording Story and Online gameplay, camera choices, depth of field, filters and audio; Director Mode stages humans and animals. [https://www.rockstargames.com/newswire/article/4k41288381a711/introducing-the-rockstar-editor](https://www.rockstargames.com/newswire/article/4k41288381a711/introducing-the-rockstar-editor)

**CHECKED — source account or excerpt (pass 3):** F1 starts capture, F2 stops; Editor accessed through Story Mode pause menu. [https://support.rockstargames.com/articles/4gZPiqdUZD8ZhaJ81IPDJr/how-to-record-clips-and-access-the-rockstar-editor-in-gtav-on-pc](https://support.rockstargames.com/articles/4gZPiqdUZD8ZhaJ81IPDJr/how-to-record-clips-and-access-the-rockstar-editor-in-gtav-on-pc)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Identify unavailable camera positions, omitted state and platform/service changes.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publishing depends on external services; recorded sequence does not uniquely preserve all game state. [https://www.rockstargames.com/newswire/article/4k41288381a711/introducing-the-rockstar-editor](https://www.rockstargames.com/newswire/article/4k41288381a711/introducing-the-rockstar-editor)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Online capture is possible but editor access is restricted to Story Mode menu. [https://support.rockstargames.com/articles/4gZPiqdUZD8ZhaJ81IPDJr/how-to-record-clips-and-access-the-rockstar-editor-in-gtav-on-pc](https://support.rockstargames.com/articles/4gZPiqdUZD8ZhaJ81IPDJr/how-to-record-clips-and-access-the-rockstar-editor-in-gtav-on-pc)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Game build, storage, hardware, network and export access.

**CHECKED — source account or excerpt (pass 3):** GTA V PC, Social Club and YouTube integration in release account. [https://www.rockstargames.com/newswire/article/4k41288381a711/introducing-the-rockstar-editor](https://www.rockstargames.com/newswire/article/4k41288381a711/introducing-the-rockstar-editor)

**CHECKED — source account or excerpt (pass 3):** Keyboard controls and PC game version. [https://support.rockstargames.com/articles/4gZPiqdUZD8ZhaJ81IPDJr/how-to-record-clips-and-access-the-rockstar-editor-in-gtav-on-pc](https://support.rockstargames.com/articles/4gZPiqdUZD8ZhaJ81IPDJr/how-to-record-clips-and-access-the-rockstar-editor-in-gtav-on-pc)

## Historical

**NOT RETRIEVED — chronological record targets:** 2015 release, console rollout and later platform changes.

**CHECKED — source account or excerpt (pass 3):** 2015 PC release layer. [https://www.rockstargames.com/newswire/article/4k41288381a711/introducing-the-rockstar-editor](https://www.rockstargames.com/newswire/article/4k41288381a711/introducing-the-rockstar-editor)

**CHECKED — source account or excerpt (pass 3):** Later operational documentation distinct from launch announcement. [https://support.rockstargames.com/articles/4gZPiqdUZD8ZhaJ81IPDJr/how-to-record-clips-and-access-the-rockstar-editor-in-gtav-on-pc](https://support.rockstargames.com/articles/4gZPiqdUZD8ZhaJ81IPDJr/how-to-record-clips-and-access-the-rockstar-editor-in-gtav-on-pc)


---

# S140 — Dreams

## Public

**Coordinates:** Media Molecule; PlayStation 4; 2020.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Game construction, animation, music and play share an authoring environment.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Official Dreams page distinguishes DreamShaping, DreamSurfing and developer-created Art's Dream. [https://www.playstation.com/en-us/games/dreams/](https://www.playstation.com/en-us/games/dreams/)

## Operational

**NOT RETRIEVED — operational record targets:** Dreams scenes, logic gadgets, remix lineage and community records

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Create, browse and rate interactive works; PSVR supported. [https://www.playstation.com/en-us/games/dreams/](https://www.playstation.com/en-us/games/dreams/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate runtime budgets, export restrictions, authorship/remix conflicts and server dependency.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Promotion does not establish exportability, continued network availability or equivalence of creation and consumption tools. [https://www.playstation.com/en-us/games/dreams/](https://www.playstation.com/en-us/games/dreams/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** PS4, controller, online service and platform governance.

**CHECKED — source account or excerpt (pass 3):** PlayStation ecosystem and online content infrastructure. [https://www.playstation.com/en-us/games/dreams/](https://www.playstation.com/en-us/games/dreams/)

## Historical

**NOT RETRIEVED — chronological record targets:** Early access, 2020 release and support changes.

**CHECKED — source account or excerpt (pass 3):** 2020 release-era work described on current product page. [https://www.playstation.com/en-us/games/dreams/](https://www.playstation.com/en-us/games/dreams/)


---

# S141 — LittleBigPlanet

## Public

**Coordinates:** Media Molecule; 2008.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Players construct and circulate interactive levels within a game.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Sony launch release October 27, 2008 names LittleBigPlanet and SackBoy. [https://sony.mediaroom.com/2008-10-27-Play-Create-and-Share-With-PLAYSTATIONs-Groundbreaking-Genre-Defying-and-Highly-Anticipated-Release-LittleBigPlanet](https://sony.mediaroom.com/2008-10-27-Play-Create-and-Share-With-PLAYSTATIONs-Groundbreaking-Genre-Defying-and-Highly-Anticipated-Release-LittleBigPlanet)

## Operational

**NOT RETRIEVED — operational record targets:** Level editor, objects, physics constraints, published levels and tutorials

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Players use materials, stickers and construction tools to create and distribute levels. [https://sony.mediaroom.com/2008-10-27-Play-Create-and-Share-With-PLAYSTATIONs-Groundbreaking-Genre-Defying-and-Highly-Anticipated-Release-LittleBigPlanet](https://sony.mediaroom.com/2008-10-27-Play-Create-and-Share-With-PLAYSTATIONs-Groundbreaking-Genre-Defying-and-Highly-Anticipated-Release-LittleBigPlanet)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Recover moderation, unavailable servers, creator attribution and constraints on level complexity.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Availability and preservation of shared user creations not established by launch promotion. [https://sony.mediaroom.com/2008-10-27-Play-Create-and-Share-With-PLAYSTATIONs-Groundbreaking-Genre-Defying-and-Highly-Anticipated-Release-LittleBigPlanet](https://sony.mediaroom.com/2008-10-27-Play-Create-and-Share-With-PLAYSTATIONs-Groundbreaking-Genre-Defying-and-Highly-Anticipated-Release-LittleBigPlanet)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Console, PSN, controllers and community infrastructure.

**CHECKED — source account or excerpt (pass 3):** PS3, network distribution, Sony and Media Molecule. [https://sony.mediaroom.com/2008-10-27-Play-Create-and-Share-With-PLAYSTATIONs-Groundbreaking-Genre-Defying-and-Highly-Anticipated-Release-LittleBigPlanet](https://sony.mediaroom.com/2008-10-27-Play-Create-and-Share-With-PLAYSTATIONs-Groundbreaking-Genre-Defying-and-Highly-Anticipated-Release-LittleBigPlanet)

## Historical

**NOT RETRIEVED — chronological record targets:** 2008 game, later sequels and server history.

**CHECKED — source account or excerpt (pass 3):** Commercial release after GDC 2007 announcement. [https://sony.mediaroom.com/2008-10-27-Play-Create-and-Share-With-PLAYSTATIONs-Groundbreaking-Genre-Defying-and-Highly-Anticipated-Release-LittleBigPlanet](https://sony.mediaroom.com/2008-10-27-Play-Create-and-Share-With-PLAYSTATIONs-Groundbreaking-Genre-Defying-and-Highly-Anticipated-Release-LittleBigPlanet)


---

# S142 — Spore Creature Creator

## Public

**Coordinates:** Maxis; 2008.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Configurable bodies receive procedural animation.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Official Creature Creator describes 228 drag-and-drop parts and test-drive facilities. [https://www.spore.com/creatureCreator](https://www.spore.com/creatureCreator)

## Operational

**NOT RETRIEVED — operational record targets:** Creature data, morphology controls, rigging/animation evidence and gallery exports

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Shape, paint, pose, express and dance; capture photographs and videos. [https://www.spore.com/creatureCreator](https://www.spore.com/creatureCreator)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare valid-looking creatures with animation failures and limits of procedural behavior.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** A posed or animated creature does not establish a morphology-specific mechanic; underlying animation code not inspected. [https://www.spore.com/creatureCreator](https://www.spore.com/creatureCreator)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** PC game, content sharing, mesh and animation systems.

**CHECKED — source account or excerpt (pass 3):** Commercial creation software and asset/part library. [https://www.spore.com/creatureCreator](https://www.spore.com/creatureCreator)

## Historical

**NOT RETRIEVED — chronological record targets:** Creature Creator release, full Spore and community archives.

**CHECKED — source account or excerpt (pass 3):** 2008 Creature Creator product record. [https://www.spore.com/creatureCreator](https://www.spore.com/creatureCreator)


---

# S143 — Garry's Mod

## Public

**Coordinates:** Garry Newman; 2004 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Existing game assets and physics become tools for recomposition.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Facepunch's Garry's Mod page describes physics sandbox and community modes. [https://facepunch.com/games/gmod?itemId=7sexxkapfjxeonep3oxrgvmcbpqs8t](https://facepunch.com/games/gmod?itemId=7sexxkapfjxeonep3oxrgvmcbpqs8t)

## Operational

**NOT RETRIEVED — operational record targets:** Lua scripts, sandbox maps, addon manifests and performance recordings

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Spawn and weld props; offline and online play; community modes include Prop Hunt and TTT. [https://facepunch.com/games/gmod?itemId=7sexxkapfjxeonep3oxrgvmcbpqs8t](https://facepunch.com/games/gmod?itemId=7sexxkapfjxeonep3oxrgvmcbpqs8t)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate missing dependencies, conflicting addons and limits of user control.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Developer-reported 300,000 assets and over 25 million copies not independently audited; present product differs from initial 2004 mod. [https://facepunch.com/games/gmod?itemId=7sexxkapfjxeonep3oxrgvmcbpqs8t](https://facepunch.com/games/gmod?itemId=7sexxkapfjxeonep3oxrgvmcbpqs8t)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Source engine, Steam Workshop, user assets and licensing.

**CHECKED — source account or excerpt (pass 3):** Source engine, Steam Workshop and community servers. [https://facepunch.com/games/gmod?itemId=7sexxkapfjxeonep3oxrgvmcbpqs8t](https://facepunch.com/games/gmod?itemId=7sexxkapfjxeonep3oxrgvmcbpqs8t)

## Historical

**NOT RETRIEVED — chronological record targets:** 2004 mod, standalone release and addon ecosystem.

**CHECKED — source account or excerpt (pass 3):** Current product record, not original mod distribution. [https://facepunch.com/games/gmod?itemId=7sexxkapfjxeonep3oxrgvmcbpqs8t](https://facepunch.com/games/gmod?itemId=7sexxkapfjxeonep3oxrgvmcbpqs8t)


---

# S144 — Second Life Linden Scripting Language

## Public

**Coordinates:** Linden Lab; 2003 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Objects in a social virtual world acquire executable behavior.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Second Life official wiki includes LSL documentation and viewer resources. [https://wiki.secondlife.com/wiki/Main_Page](https://wiki.secondlife.com/wiki/Main_Page)

## Operational

**NOT RETRIEVED — operational record targets:** LSL scripts, object permissions, event model and resident-built objects

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Functions, events, types, operators and flow control define script operations. [https://wiki.secondlife.com/wiki/Main_Page](https://wiki.secondlife.com/wiki/Main_Page)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate script limits, permission disputes and server-side dependence.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Current wiki also mentions testing Lua; not a frozen record of 2003 language behavior. [https://wiki.secondlife.com/wiki/Main_Page](https://wiki.secondlife.com/wiki/Main_Page)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Grid servers, virtual economy, user accounts and policy.

**CHECKED — source account or excerpt (pass 3):** Linden Lab platform, viewer and server rules. [https://wiki.secondlife.com/wiki/Main_Page](https://wiki.secondlife.com/wiki/Main_Page)

## Historical

**NOT RETRIEVED — chronological record targets:** Launch, scripting changes and user-created institutions.

**CHECKED — source account or excerpt (pass 3):** Living documentation subject to revision. [https://wiki.secondlife.com/wiki/Main_Page](https://wiki.secondlife.com/wiki/Main_Page)


---

# S145 — Minecraft command blocks

## Public

**Coordinates:** Mojang; 2012.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** In-world objects can execute commands changing game conditions.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Community Minecraft Wiki documents command block history and snapshot identifiers. [https://minecraft.wiki/w/Command_block](https://minecraft.wiki/w/Command_block)

## Operational

**NOT RETRIEVED — operational record targets:** Command syntax, world saves, redstone connections and version notes

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** 12w32a introduced command blocks; later changes include command output and comparator support. [https://minecraft.wiki/w/Command_block](https://minecraft.wiki/w/Command_block)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Identify permission boundaries, version incompatibilities and differences between commands and player affordances.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Fan-maintained historical register rather than a Mojang release record; exact historical mechanics require archived builds. [https://minecraft.wiki/w/Command_block](https://minecraft.wiki/w/Command_block)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Game server/client, editions, operator privileges and tick rate.

**CHECKED — source account or excerpt (pass 3):** Minecraft versions, operator permissions and redstone execution. [https://minecraft.wiki/w/Command_block](https://minecraft.wiki/w/Command_block)

## Historical

**NOT RETRIEVED — chronological record targets:** 2012 introduction, command system changes and map-making community.

**CHECKED — source account or excerpt (pass 3):** 2012 introduction and later snapshot changes. [https://minecraft.wiki/w/Command_block](https://minecraft.wiki/w/Command_block)


---

# S146 — Minecraft Generative Design Competition

## Public

**Coordinates:** Beginning 2018.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Procedural agents construct settlements evaluated in an existing world.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Salge, Cerny Green, Canaan and Togelius, March 27, 2018, competition proposal. [https://arxiv.org/abs/1803.09853](https://arxiv.org/abs/1803.09853)

## Operational

**NOT RETRIEVED — operational record targets:** Competition rules, map seeds, generated settlements, judging forms

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** AI builds settlements adapted to given Minecraft maps; functional, aesthetic and believable qualities are evaluation targets. [https://arxiv.org/abs/1803.09853](https://arxiv.org/abs/1803.09853)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate judge disagreement, site adaptation failures and resource use.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Abstract describes aims rather than proving successful contextual adaptation; map distributions and actual judging records pending. [https://arxiv.org/abs/1803.09853](https://arxiv.org/abs/1803.09853)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Minecraft, competition infrastructure, map distribution and entrants.

**CHECKED — source account or excerpt (pass 3):** Minecraft simulation and competition infrastructure. [https://arxiv.org/abs/1803.09853](https://arxiv.org/abs/1803.09853)

## Historical

**NOT RETRIEVED — chronological record targets:** Annual competitions and changing evaluation criteria.

**CHECKED — source account or excerpt (pass 3):** 2018 FDG research initiative. [https://arxiv.org/abs/1803.09853](https://arxiv.org/abs/1803.09853)


---

# S147 — Project Malmo

## Public

**Coordinates:** Microsoft Research; 2016.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Minecraft exposes state and action interfaces for agent experiments.

**Source leads (not all inspected):** [https://github.com/microsoft/malmo](https://github.com/microsoft/malmo)

**CHECKED — source account (pass 2):** Project Malmö presents Minecraft as an AI experimentation platform. [https://github.com/microsoft/malmo/blob/master/README.md](https://github.com/microsoft/malmo/blob/master/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Mission XML, agent API, screenshots, rewards and traces

**CHECKED — source account (pass 2):** MalmoEnv communicates directly with Java Minecraft through one client and port, offering a Gym-like Python API without native code. [https://github.com/microsoft/malmo/blob/master/README.md](https://github.com/microsoft/malmo/blob/master/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare instrumented observations with human-visible gameplay; recover mission failures.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** README states older Malmo examples are not supported by the changed API; video-option selection is more limited but mission XML can be edited. [https://github.com/microsoft/malmo/blob/master/README.md](https://github.com/microsoft/malmo/blob/master/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Minecraft version, Java/Python, compute and licensing.

**CHECKED — source account (pass 2):** Java Minecraft, Python environment, network connection; native wheel/binary route also documented. [https://github.com/microsoft/malmo/blob/master/README.md](https://github.com/microsoft/malmo/blob/master/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2016 release, competition tasks and subsequent maintenance.

**CHECKED — source account (pass 2):** Fetched README blob 008ea372d9690a010160b62b3a3b7c97d9e34eee; comparison with original 2016 release still needed. [https://github.com/microsoft/malmo/blob/master/README.md](https://github.com/microsoft/malmo/blob/master/README.md)


---

# S148 — Voyager

## Public

**Coordinates:** NVIDIA and collaborators; 2023.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A language agent builds a reusable Minecraft skill library.

**Source leads (not all inspected):** [https://github.com/MineDojo/Voyager](https://github.com/MineDojo/Voyager)

**CHECKED — source account (pass 2):** The authors present Voyager as a Minecraft embodied lifelong-learning agent. [https://github.com/MineDojo/Voyager/blob/main/README.md](https://github.com/MineDojo/Voyager/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Skill source, exploration logs, automatic curriculum and feedback

**CHECKED — source account (pass 2):** Automatic curriculum, executable-code skill library, iterative prompts using environment feedback and execution errors. [https://github.com/MineDojo/Voyager/blob/main/README.md](https://github.com/MineDojo/Voyager/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate failed skills, duplicated behaviors and transfer limits; distinguish authorship from execution.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Self-verification is part of the described loop; the inspected excerpt does not independently establish that all acquired skills work in unseen situations. [https://github.com/MineDojo/Voyager/blob/main/README.md](https://github.com/MineDojo/Voyager/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Minecraft, APIs, model access, token costs and dependencies.

**CHECKED — source account (pass 2):** Uses black-box GPT-4 queries rather than model fine-tuning; infrastructure and API logs not retrieved. [https://github.com/MineDojo/Voyager/blob/main/README.md](https://github.com/MineDojo/Voyager/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 paper, released code and later replications.

**CHECKED — source account (pass 2):** Fetched README blob bc026e7152ff06f275943122c290494abc7b14c0; preserve original experiments separately from later runs. [https://github.com/MineDojo/Voyager/blob/main/README.md](https://github.com/MineDojo/Voyager/blob/main/README.md)


---

# S149 — MineDojo

## Public

**Coordinates:** 2022.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Videos, wiki entries and forum material support embodied game-agent research.

**Source leads (not all inspected):** [https://github.com/MineDojo/MineDojo](https://github.com/MineDojo/MineDojo)

**CHECKED — source account (pass 2):** README reports 730,000 YouTube videos, 7,000 wiki pages and 340,000 Reddit posts in its knowledge base. [https://github.com/MineDojo/MineDojo/blob/main/README.md](https://github.com/MineDojo/MineDojo/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Task definitions, dataset provenance, benchmark and retrieval examples

**CHECKED — source account (pass 2):** Minecraft task suite, MineCLIP reward model and a creative-task labeling interface connect archival knowledge with agent behavior. [https://github.com/MineDojo/MineDojo/blob/main/README.md](https://github.com/MineDojo/MineDojo/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate rights, uneven dataset coverage and mismatch between guides and executable behavior.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Repository makes a claim of collective player wisdom; annotations, provenance and the representativeness of that corpus are not established by the inventory alone. [https://github.com/MineDojo/MineDojo/blob/main/README.md](https://github.com/MineDojo/MineDojo/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Minecraft runtime, large datasets, storage and evaluation compute.

**CHECKED — source account (pass 2):** Python ≥3.9, JDK 8, Ubuntu 20.04/macOS testing and Docker image documented. [https://github.com/MineDojo/MineDojo/blob/main/README.md](https://github.com/MineDojo/MineDojo/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2022 paper, repository and dataset versions.

**CHECKED — source account (pass 2):** README credits NeurIPS 2022 Outstanding Paper award. Blob 5bbbead1a5527cecca52808539aa2942abb1cd2b. [https://github.com/MineDojo/MineDojo/blob/main/README.md](https://github.com/MineDojo/MineDojo/blob/main/README.md)


---

# S150 — Generative Agents

## Public

**Coordinates:** Stanford and Google Research; 2023.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Textual memories, reflection and planning are used for social simulation.

**Source leads (not all inspected):** [https://github.com/joonspk-research/generative_agents](https://github.com/joonspk-research/generative_agents)

**CHECKED — source account (pass 2):** Repository accompanies Generative Agents: Interactive Simulacra of Human Behavior, arXiv:2304.03442. [https://github.com/joonspk-research/generative_agents/blob/main/README.md](https://github.com/joonspk-research/generative_agents/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Smallville environment, memory streams, prompts, agent trajectories and replay

**CHECKED — source account (pass 2):** Django environment server and agent simulation server run concurrently. Storage paths separate world assets, simulation storage and temporary storage; replay can produce a demo animation. [https://github.com/joonspk-research/generative_agents/blob/main/README.md](https://github.com/joonspk-research/generative_agents/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare claimed emergent interactions with scripted conditions, observation access and evaluation evidence.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** A replay is distinct from a newly generated simulation. A claim about believable human behavior is not evidence of human cognition or independent social validity. [https://github.com/joonspk-research/generative_agents/blob/main/README.md](https://github.com/joonspk-research/generative_agents/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Model calls, simulated time, environment data and API cost.

**CHECKED — source account (pass 2):** Python 3.9.12 tested; OpenAI API key required in local utils.py. [https://github.com/joonspk-research/generative_agents/blob/main/README.md](https://github.com/joonspk-research/generative_agents/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 paper, implementation and subsequent experiments.

**CHECKED — source account (pass 2):** README blob 2ee1ba3877bd8ba572024a2ea9fc96fd4a525a18; paper published as 2023 work. [https://github.com/joonspk-research/generative_agents/blob/main/README.md](https://github.com/joonspk-research/generative_agents/blob/main/README.md)


---

# S151 — Façade

## Public

**Coordinates:** Michael Mateas and Andrew Stern; 2005.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Procedural characters and dramatic management support natural-language interaction.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Mateas and Stern, AIIDE 2005, pp. 93–98, DOI 10.1609/aiide.v1i1.18722. [https://www.scilit.com/publications/638e481c55b626bf13bfe2c466202f43](https://www.scilit.com/publications/638e481c55b626bf13bfe2c466202f43)

## Operational

**NOT RETRIEVED — operational record targets:** Beat structure, ABL behaviors, dialogue parser and session transcripts

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Authors describe thousands of joint dialogue behaviors in ABL, grouped into story beats sequenced by drama manager. [https://www.scilit.com/publications/638e481c55b626bf13bfe2c466202f43](https://www.scilit.com/publications/638e481c55b626bf13bfe2c466202f43)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate unsupported utterances, breakdowns and participant variability.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Author goal of high agency not independent evidence of player experience; actual behavior files and transcripts not retrieved. [https://www.scilit.com/publications/638e481c55b626bf13bfe2c466202f43](https://www.scilit.com/publications/638e481c55b626bf13bfe2c466202f43)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Desktop runtime, authored dialogue/animation and input constraints.

**CHECKED — source account or excerpt (pass 3):** Georgia Tech, InteractiveStory.net, custom reactive planning language. [https://www.scilit.com/publications/638e481c55b626bf13bfe2c466202f43](https://www.scilit.com/publications/638e481c55b626bf13bfe2c466202f43)

## Historical

**NOT RETRIEVED — chronological record targets:** Research papers, 2005 release and later critical accounts.

**CHECKED — source account or excerpt (pass 3):** June 2005 architecture account. [https://www.scilit.com/publications/638e481c55b626bf13bfe2c466202f43](https://www.scilit.com/publications/638e481c55b626bf13bfe2c466202f43)


---

# S152 — Prom Week

## Public

**Coordinates:** Expressive Intelligence Studio, UC Santa Cruz; 2012.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Formal social relationships become playable rules.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Lead writer Aaron Reed identifies 2012 work, UCSC team and Flash/ActionScript. [https://aaronareed.net/prom-week/](https://aaronareed.net/prom-week/)

## Operational

**NOT RETRIEVED — operational record targets:** Comme il Faut rules, characters, social state and play sessions

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Reports over 5,000 social considerations, 900 story instantiations, 6,000 dialogue lines and nearly 2,000 character state changes. [https://aaronareed.net/prom-week/](https://aaronareed.net/prom-week/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate encoded norms, unavailable relationship possibilities and player interpretation.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Counts are contributor-reported; emergence coexists with extensive authored material, not proof of unrestricted narrative generation. [https://aaronareed.net/prom-week/](https://aaronareed.net/prom-week/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Game runtime, university lab and authored social rules.

**CHECKED — source account or excerpt (pass 3):** Flash runtime, writing team, CiF; IGF nomination. [https://aaronareed.net/prom-week/](https://aaronareed.net/prom-week/)

## Historical

**NOT RETRIEVED — chronological record targets:** CiF development, 2012 release and evaluations.

**CHECKED — source account or excerpt (pass 3):** 2012 game and author's retrospective project page. [https://aaronareed.net/prom-week/](https://aaronareed.net/prom-week/)


---

# S153 — Versu

## Public

**Coordinates:** Richard Evans and Emily Short; 2013.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Social practices and autonomous roles support interactive fiction.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Evans and Short, Versu, DOI 10.1109/TCIAIG.2013.2287297, published online 2013. [https://ieeexplore.ieee.org/document/6648395/](https://ieeexplore.ieee.org/document/6648395/)

## Operational

**NOT RETRIEVED — operational record targets:** Social practice specifications, character actions, story texts and engine descriptions

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Reactive joint plans supply suggestions through social practices; individual autonomous agents choose using utility-based reactive selection. [https://ieeexplore.ieee.org/document/6648395/](https://ieeexplore.ieee.org/document/6648395/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate the boundary between authored scene and agent choice; recover distribution changes.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Suggestion rather than direct control; abstract does not provide complete executable rules or consumer distribution records. [https://ieeexplore.ieee.org/document/6648395/](https://ieeexplore.ieee.org/document/6648395/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Mobile platform, publisher, software access and text authorship.

**CHECKED — source account or excerpt (pass 3):** Text-based interactive drama, IEEE article. [https://ieeexplore.ieee.org/document/6648395/](https://ieeexplore.ieee.org/document/6648395/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2013 release, project changes and later publications.

**CHECKED — source account or excerpt (pass 3):** Online 2013, journal vol. 6 no. 2, 2014. [https://ieeexplore.ieee.org/document/6648395/](https://ieeexplore.ieee.org/document/6648395/)


---

# S154 — Dwarf Fortress

## Public

**Coordinates:** Tarn and Zach Adams; 2006 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Generated histories and simulated material/social relationships produce narratives.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Bay 12's timestamped 2006 developer log includes releases 0.22.120.23a and 0.22.123.23a. [https://www.bay12games.com/dwarves/dev_2006.html](https://www.bay12games.com/dwarves/dev_2006.html)

**CHECKED — source account or excerpt (pass 3):** Bay 12 overview, December 18, 2025, credits Tarn and Zach Adams. [https://www.bay12games.com/dwarves/dev.html](https://www.bay12games.com/dwarves/dev.html)

## Operational

**NOT RETRIEVED — operational record targets:** World seeds, legends records, save files and player accounts

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** November entries record heat transfer, map/unit temperature, restrictions on jobs in dangerous terrain; December entries document pathing and occupation repairs. [https://www.bay12games.com/dwarves/dev_2006.html](https://www.bay12games.com/dwarves/dev_2006.html)

**CHECKED — source account or excerpt (pass 3):** Long-term simulator aims to permit participation in rich histories and multiple roles. [https://www.bay12games.com/dwarves/dev.html](https://www.bay12games.com/dwarves/dev.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare causal logs with retrospective narrative; locate version-dependent simulation changes.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** November 22 fixes undead having feelings; December 21 fixes magma-flow crash. Bugs preserved alongside new capacities. [https://www.bay12games.com/dwarves/dev_2006.html](https://www.bay12games.com/dwarves/dev_2006.html)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Developers explicitly say documentation is incomplete because maintaining it was too time-consuming. [https://www.bay12games.com/dwarves/dev.html](https://www.bay12games.com/dwarves/dev.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Desktop runtime, computational cost, interface and community documentation.

**CHECKED — source account or excerpt (pass 3):** Raw definitions, FPS and display code, simulation state; developer diary not executable archive. [https://www.bay12games.com/dwarves/dev_2006.html](https://www.bay12games.com/dwarves/dev_2006.html)

**CHECKED — source account or excerpt (pass 3):** Fan forum and ongoing development labor. [https://www.bay12games.com/dwarves/dev.html](https://www.bay12games.com/dwarves/dev.html)

## Historical

**NOT RETRIEVED — chronological record targets:** 2006 release, successive versions and 2022 Steam edition.

**CHECKED — source account or excerpt (pass 3):** Nov–Dec 2006 changes with dated version labels. [https://www.bay12games.com/dwarves/dev_2006.html](https://www.bay12games.com/dwarves/dev_2006.html)

**CHECKED — source account or excerpt (pass 3):** Intermittent since 2002, sustained from 2006; later roadmap. [https://www.bay12games.com/dwarves/dev.html](https://www.bay12games.com/dwarves/dev.html)


---

# S155 — The Sims

## Public

**Coordinates:** Will Wright and Maxis; 2000.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Domestic simulation supports player-generated social performance.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** EA's 2025 Legacy Collection describes original Sims with seven named expansions. [https://store.ea.com/commerce/app/products/the-sims-legacy-collection?lang=en](https://store.ea.com/commerce/app/products/the-sims-legacy-collection?lang=en)

## Operational

**NOT RETRIEVED — operational record targets:** Object interactions, behavior rules, house plans, saves and screenshots

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Neighborhood creation, careers, friendship, romance and open-ended manipulation. [https://store.ea.com/commerce/app/products/the-sims-legacy-collection?lang=en](https://store.ea.com/commerce/app/products/the-sims-legacy-collection?lang=en)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate which domestic norms and activities are encoded; compare actual player practices with intended design.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Modern Windows 10/11 re-release does not establish identical original 2000 behavior or preservation of Exchange. [https://store.ea.com/commerce/app/products/the-sims-legacy-collection?lang=en](https://store.ea.com/commerce/app/products/the-sims-legacy-collection?lang=en)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** PC hardware, commercial expansion packs and domestic representation.

**CHECKED — source account or excerpt (pass 3):** PC OS compatibility, bundled content; commercial distribution. [https://store.ea.com/commerce/app/products/the-sims-legacy-collection?lang=en](https://store.ea.com/commerce/app/products/the-sims-legacy-collection?lang=en)

## Historical

**NOT RETRIEVED — chronological record targets:** 2000 release, expansions and storytelling communities.

**CHECKED — source account or excerpt (pass 3):** 2025 re-release layer of 2000 game. [https://store.ea.com/commerce/app/products/the-sims-legacy-collection?lang=en](https://store.ea.com/commerce/app/products/the-sims-legacy-collection?lang=en)


---

# S156 — The Sims Exchange storytelling community

## Public

**Coordinates:** Early 2000s.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Staged and recorded simulation artifacts circulate as narratives.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Independent Sims Revisited site identifies itself as a recreation of old-web fandom and Exchange practices. [https://simsrevisited.nekoweb.org/homepage.html](https://simsrevisited.nekoweb.org/homepage.html)

## Operational

**NOT RETRIEVED — operational record targets:** Story albums, screenshots, player captions, uploads and forum threads

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Shares custom content, tutorials, neighborhood stories and albums. [https://simsrevisited.nekoweb.org/homepage.html](https://simsrevisited.nekoweb.org/homepage.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate lost uploads, ownership/credit and divergences from game events.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Recreation not original Maxis Exchange; original corpus and continuity not established. [https://simsrevisited.nekoweb.org/homepage.html](https://simsrevisited.nekoweb.org/homepage.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Hosting, game capture tools, access and moderation.

**CHECKED — source account or excerpt (pass 3):** Nekoweb-hosted fan preservation, dependencies on personal labor and access. [https://simsrevisited.nekoweb.org/homepage.html](https://simsrevisited.nekoweb.org/homepage.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Exchange launch, community practices and service changes.

**CHECKED — source account or excerpt (pass 3):** Contemporary fan-site layer; original 2000s collection remains retrieval target. [https://simsrevisited.nekoweb.org/homepage.html](https://simsrevisited.nekoweb.org/homepage.html)


---

# S157 — Peacemaker

## Public

**Coordinates:** ImpactGames; 2007.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A political simulation presents alternative decisions and outcomes.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** ImpactGames describes PeaceMaker and awards in 2006–09. [https://www.impactgames.com/peacemaker.php](https://www.impactgames.com/peacemaker.php)

**CHECKED — source account or excerpt (pass 3):** 2024 study examines PeaceMaker and Fact Finders. [https://doi.org/10.1080/1369118x.2024.2331770](https://doi.org/10.1080/1369118x.2024.2331770)

## Operational

**NOT RETRIEVED — operational record targets:** Scenario rules, game state, source news imagery and player records

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Underlying logic system and tools allow developers to tune content; proposed reuse for other conflicts. [https://www.impactgames.com/peacemaker.php](https://www.impactgames.com/peacemaker.php)

**CHECKED — source account or excerpt (pass 3):** PeaceMaker models satisfaction via scores, threshold 100 on both sides for win; offers Arabic, English, Hebrew and three difficulty levels. [https://doi.org/10.1080/1369118x.2024.2331770](https://doi.org/10.1080/1369118x.2024.2331770)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate competing assessments of represented positions, causal assumptions and educational claims.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Mobile version and accessible game builder described as unfinished; awards and distribution are developer-reported. [https://www.impactgames.com/peacemaker.php](https://www.impactgames.com/peacemaker.php)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Study notes 2007 game is not current conflict model and cites earlier null multiperspectivity findings; do not infer educational effectiveness solely from design. [https://doi.org/10.1080/1369118x.2024.2331770](https://doi.org/10.1080/1369118x.2024.2331770)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Distribution, language, historical imagery and classroom contexts.

**CHECKED — source account or excerpt (pass 3):** Production work and spare-time coding; funding sought for editor. [https://www.impactgames.com/peacemaker.php](https://www.impactgames.com/peacemaker.php)

**CHECKED — source account or excerpt (pass 3):** Language versions, classroom/research settings and fixed simulation assumptions. [https://doi.org/10.1080/1369118x.2024.2331770](https://doi.org/10.1080/1369118x.2024.2331770)

## Historical

**NOT RETRIEVED — chronological record targets:** 2007 release, evaluations and reception.

**CHECKED — source account or excerpt (pass 3):** 2007 transformation-game award; subsequent product roadmap. [https://www.impactgames.com/peacemaker.php](https://www.impactgames.com/peacemaker.php)

**CHECKED — source account or excerpt (pass 3):** 2024 study of 2007 game. [https://doi.org/10.1080/1369118x.2024.2331770](https://doi.org/10.1080/1369118x.2024.2331770)


---

# S158 — SimCity

## Public

**Coordinates:** Maxis; 1989.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Urban simulation exposes modeled relationships to player intervention.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** MoMA's 2011 exhibition record concerns SimCity 2000 and 3000, dated 1994 and 1999; original game dated 1989. [https://www.moma.org//interactives//exhibitions//2011//talktome//objects/146235/](https://www.moma.org//interactives//exhibitions//2011//talktome//objects/146235/)

## Operational

**NOT RETRIEVED — operational record targets:** Manual, zoning and tax rules, city saves and player experiments

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** City-building involves zoning, taxes, infrastructure, pollution, crime and disasters. [https://www.moma.org//interactives//exhibitions//2011//talktome//objects/146235/](https://www.moma.org//interactives//exhibitions//2011//talktome//objects/146235/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate disputed urban assumptions, emergent exploits and differences among versions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Exhibition account describes later versions; exact 1989 rules and implementation not established by these descriptions. [https://www.moma.org//interactives//exhibitions//2011//talktome//objects/146235/](https://www.moma.org//interactives//exhibitions//2011//talktome//objects/146235/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Home computers, graphics, processing and licensing.

**CHECKED — source account or excerpt (pass 3):** Maxis and EA custom software, exhibition conditions. [https://www.moma.org//interactives//exhibitions//2011//talktome//objects/146235/](https://www.moma.org//interactives//exhibitions//2011//talktome//objects/146235/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1989 release, earlier Micropolis development and later editions.

**CHECKED — source account or excerpt (pass 3):** 1989 original followed by multiple versions; retrospective curatorial record. [https://www.moma.org//interactives//exhibitions//2011//talktome//objects/146235/](https://www.moma.org//interactives//exhibitions//2011//talktome//objects/146235/)


---

# S159 — Micropolis source release

## Public

**Coordinates:** 2008.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** An established urban simulator becomes available for modification and porting.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Historical repository identifies GPL release based on original Maxis SimCity. [https://github.com/SimHacker/micropolis](https://github.com/SimHacker/micropolis)

## Operational

**NOT RETRIEVED — operational record targets:** GPL source, patches, Sugar/OLPC deployment and derived implementations

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Old source, HyperLook documentation and simulator references; newer MicropolisCore recommended. [https://github.com/SimHacker/micropolis](https://github.com/SimHacker/micropolis)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare behavior with commercial SimCity and locate license/trademark constraints.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Code GPL and MICROPOLIS name trademark are separate rights regimes; old docs need updating. [https://github.com/SimHacker/micropolis](https://github.com/SimHacker/micropolis)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Open-source toolchains, educational hardware and contributors.

**CHECKED — source account or excerpt (pass 3):** Old X11/Tcl/Tk dependencies removed in later reboot. [https://github.com/SimHacker/micropolis](https://github.com/SimHacker/micropolis)

## Historical

**NOT RETRIEVED — chronological record targets:** 2008 release, repository forks and subsequent ports.

**CHECKED — source account or excerpt (pass 3):** Google Code export and later GitHub maintenance, distinct from 2008 initial release. [https://github.com/SimHacker/micropolis](https://github.com/SimHacker/micropolis)


---

# S160 — Conway's Game of Life

## Public

**Coordinates:** John Conway; 1970.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Simple local rules generate evolving spatial configurations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Mathematical Association of America review describes Johnson and Greene's book. [https://old.maa.org/press/maa-reviews/conways-game-of-life-mathematics-and-construction](https://old.maa.org/press/maa-reviews/conways-game-of-life-mathematics-and-construction)

## Operational

**NOT RETRIEVED — operational record targets:** Rules, initial patterns, recorded generations and Martin Gardner column

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Two-state square grid; survival with two or three neighbors, birth with three; other live cells die. [https://old.maa.org/press/maa-reviews/conways-game-of-life-mathematics-and-construction](https://old.maa.org/press/maa-reviews/conways-game-of-life-mathematics-and-construction)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate boundary conditions, synchronous update assumptions and pattern attribution.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Review notes diagrams cannot replace manipulating evolving configurations; zero-player description leaves initial setup and observation as practices. [https://old.maa.org/press/maa-reviews/conways-game-of-life-mathematics-and-construction](https://old.maa.org/press/maa-reviews/conways-game-of-life-mathematics-and-construction)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Paper grids, computers, update algorithms and display.

**CHECKED — source account or excerpt (pass 3):** Community website, zoomable simulation and ebook. [https://old.maa.org/press/maa-reviews/conways-game-of-life-mathematics-and-construction](https://old.maa.org/press/maa-reviews/conways-game-of-life-mathematics-and-construction)

## Historical

**NOT RETRIEVED — chronological record targets:** 1970 publication, pattern discovery and later implementations.

**CHECKED — source account or excerpt (pass 3):** Modern exposition of Conway's 1970 system, not original Gardner column. [https://old.maa.org/press/maa-reviews/conways-game-of-life-mathematics-and-construction](https://old.maa.org/press/maa-reviews/conways-game-of-life-mathematics-and-construction)


---

# S161 — Lenia

## Public

**Coordinates:** Bert Wang-Chak Chan; 2018 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Continuous cellular automata exhibit lifelike patterns.

**Source leads (not all inspected):** [https://github.com/Chakazul/Lenia](https://github.com/Chakazul/Lenia)

**CHECKED — source account (pass 2):** Lenia describes continuous space, time and states in a two-dimensional cellular automaton. [https://github.com/Chakazul/Lenia/blob/master/README.md](https://github.com/Chakazul/Lenia/blob/master/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Kernels, parameters, pattern files, simulations and catalogs

**CHECKED — source account (pass 2):** Python, MATLAB and browser versions are interactive and include statistics tools; Jupyter and R variants are demonstration-only. [https://github.com/Chakazul/Lenia/blob/master/README.md](https://github.com/Chakazul/Lenia/blob/master/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare selected stable patterns with failed parameter regions; recover search procedures.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Same conceptual system has different operational capacities across implementations. Claims about life forms require distinction from biological life. [https://github.com/Chakazul/Lenia/blob/master/README.md](https://github.com/Chakazul/Lenia/blob/master/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Compute, grid resolution, numerical integration and visualization.

**CHECKED — source account (pass 2):** Python GPU option, commercial MATLAB requirement, web JavaScript variant. [https://github.com/Chakazul/Lenia/blob/master/README.md](https://github.com/Chakazul/Lenia/blob/master/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2018 project, papers and later Lenia variants.

**CHECKED — source account (pass 2):** README blob f135b7cb01a8fe840eaa3d8f2ab810746baec0a0; earlier version history not retrieved. [https://github.com/Chakazul/Lenia/blob/master/README.md](https://github.com/Chakazul/Lenia/blob/master/README.md)


---

# S162 — Neural Cellular Automata

## Public

**Coordinates:** Alexander Mordvintsev and collaborators; 2020.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Target imagery conditions learning of local growth/regeneration rules.

**Source leads (not all inspected):** [https://distill.pub/2020/growing-ca/](https://distill.pub/2020/growing-ca/)

**CHECKED — source account (pass 2):** Distill article published February 11, 2020, DOI 10.23915/distill.00023, authors Mordvintsev, Randazzo, Niklasson and Levin. [https://distill.pub/2020/growing-ca/](https://distill.pub/2020/growing-ca/)

## Operational

**NOT RETRIEVED — operational record targets:** Training notebooks, update network, masks, seeds and damage tests

**CHECKED — source account (pass 2):** Interactive demonstrations distinguish growing, persistent and regenerating models. Viewers erase parts or add seed cells; regeneration training includes damage. [https://distill.pub/2020/growing-ca/](https://distill.pub/2020/growing-ca/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate regimes where regeneration fails; compare target similarity with actual dynamics.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Authors note growing models may decay or explode, and persistence and regeneration are separate training objectives. Displayed pattern is not a biological organism. [https://distill.pub/2020/growing-ca/](https://distill.pub/2020/growing-ca/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Training compute, grid, loss functions and numerical settings.

**CHECKED — source account (pass 2):** Notebook and interactive browser figures; Google and Tufts affiliations. [https://distill.pub/2020/growing-ca/](https://distill.pub/2020/growing-ca/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2020 Distill article and subsequent NCA variants.

**CHECKED — source account (pass 2):** Article is part of differentiable self-organizing systems thread, with experiments separately addressable. [https://distill.pub/2020/growing-ca/](https://distill.pub/2020/growing-ca/)


---

# S163 — Neural GPU and Neural Programmer

## Public

**Coordinates:** 2010s research projects.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Learned systems approximate or select algorithmic operations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Neelakantan, Le and Sutskever, November 16, 2015, Neural Programmer. [https://arxiv.org/abs/1511.04834](https://arxiv.org/abs/1511.04834)

**CHECKED — source account or excerpt (pass 3):** Kaiser and Sutskever, November 25, 2015, Neural GPUs Learn Algorithms. [https://arxiv.org/abs/1511.08228](https://arxiv.org/abs/1511.08228)

## Operational

**NOT RETRIEVED — operational record targets:** Original papers, training tasks, code and held-out generalization results

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Differentiable operation and data-segment selection over multiple steps, weak supervision from execution results. [https://arxiv.org/abs/1511.04834](https://arxiv.org/abs/1511.04834)

**CHECKED — source account or excerpt (pass 3):** Parallel gated recurrent convolutions; reported training on binary arithmetic inputs up to 20 bits and generalization to longer examples. [https://arxiv.org/abs/1511.08228](https://arxiv.org/abs/1511.08228)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Separate the two research lines; locate failures at sequence lengths outside training.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Authors report training difficulty and improvement from gradient noise; synthetic table benchmark is not general program synthesis. [https://arxiv.org/abs/1511.04834](https://arxiv.org/abs/1511.04834)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Authors report no test errors on tested longer inputs, not formal proof of arbitrary-input correctness. [https://arxiv.org/abs/1511.08228](https://arxiv.org/abs/1511.08228)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Accelerators, datasets, optimization and task representation.

**CHECKED — source account or excerpt (pass 3):** Small predefined arithmetic/logic operation set; gradient training. [https://arxiv.org/abs/1511.04834](https://arxiv.org/abs/1511.04834)

**CHECKED — source account or excerpt (pass 3):** Parameter sharing relaxation, dropout and gradient noise. [https://arxiv.org/abs/1511.08228](https://arxiv.org/abs/1511.08228)

## Historical

**NOT RETRIEVED — chronological record targets:** Neural GPU and Neural Programmer publications, replications and revisions.

**CHECKED — source account or excerpt (pass 3):** 2015 preprint. [https://arxiv.org/abs/1511.04834](https://arxiv.org/abs/1511.04834)

**CHECKED — source account or excerpt (pass 3):** 2015 preprint, ICLR 2016. [https://arxiv.org/abs/1511.08228](https://arxiv.org/abs/1511.08228)


---

# S164 — World Models

## Public

**Coordinates:** David Ha and Jürgen Schmidhuber; 2018.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A learned latent environment is used to train a controller.

**Source leads (not all inspected):** [https://worldmodels.github.io/](https://worldmodels.github.io/)

**CHECKED — source account (pass 2):** Ha and Schmidhuber's project dated March 27, 2018, asks whether agents can learn within imagined environments. [https://worldmodels.github.io/](https://worldmodels.github.io/)

## Operational

**NOT RETRIEVED — operational record targets:** VAE, MDN-RNN, controller, environment recordings and dream trajectories

**CHECKED — source account (pass 2):** Unsupervised model compresses spatial and temporal experience; compact controller trained using generated trajectories can be transferred back to original environment. [https://worldmodels.github.io/](https://worldmodels.github.io/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare performance inside learned dreams with actual environment; inspect temperature sensitivity.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Transfer claim is author-reported; a dream environment may fail to preserve mechanisms important in other contexts. Demo lets viewers override agent decisions. [https://worldmodels.github.io/](https://worldmodels.github.io/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** CarRacing/Doom environments, training compute and seeds.

**CHECKED — source account (pass 2):** Google Brain Tokyo, NNAISENSE and IDSIA; web demonstration and paper. [https://worldmodels.github.io/](https://worldmodels.github.io/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2018 paper, interactive article and subsequent model-based RL.

**CHECKED — source account (pass 2):** NIPS 2018 project retains an interactive companion distinct from publication. [https://worldmodels.github.io/](https://worldmodels.github.io/)


---

# S165 — DreamerV3

## Public

**Coordinates:** Danijar Hafner and collaborators; 2023.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Learned dynamics produce imagined trajectories for policy training.

**Source leads (not all inspected):** [https://github.com/danijar/dreamerv3](https://github.com/danijar/dreamerv3)

**CHECKED — source account (pass 2):** Repository calls itself a reimplementation of DreamerV3 and cites Mastering diverse control tasks through world models. [https://github.com/danijar/dreamerv3/blob/main/README.md](https://github.com/danijar/dreamerv3/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** World model, replay buffer, agent policy and benchmark logs

**CHECKED — source account (pass 2):** Sensory inputs are encoded into categorical representations; an actor-critic learns using imagined trajectories from a learned world model. [https://github.com/danijar/dreamerv3/blob/main/README.md](https://github.com/danijar/dreamerv3/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate mismatch between imagined and real returns, benchmark/seed variation.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Claimed broad success with fixed hyperparameters is author-reported. Current reimplementation should not be conflated with every original experiment. [https://github.com/danijar/dreamerv3/blob/main/README.md](https://github.com/danijar/dreamerv3/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Compute, environment suite, model settings and training budget.

**CHECKED — source account (pass 2):** Training hardware and per-domain costs not supplied in the inspected excerpt. [https://github.com/danijar/dreamerv3/blob/main/README.md](https://github.com/danijar/dreamerv3/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 release, paper versions and reproductions.

**CHECKED — source account (pass 2):** README blob 17bd6209a7d171aacab9d77c85ebfa057c77bb04; original 2023 paper and current implementation require separate versioning. [https://github.com/danijar/dreamerv3/blob/main/README.md](https://github.com/danijar/dreamerv3/blob/main/README.md)


---

# S166 — Genie

## Public

**Coordinates:** Google DeepMind; February 2024.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Videos train action-controllable generative environments without explicit action labels.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Google DeepMind publication dated February 23, 2024; Jake Bruce and colleagues; 11 billion parameters. [https://deepmind.google/research/publications/60474/](https://deepmind.google/research/publications/60474/)

## Operational

**NOT RETRIEVED — operational record targets:** Paper, latent-action module, video tokenizer and interactive examples

**CHECKED — source account (pass 2):** Three components: spatiotemporal video tokenizer, autoregressive dynamics network, and learned latent-action model. Training uses unlabeled internet video, not ground-truth action labels. [https://deepmind.google/research/publications/60474/](https://deepmind.google/research/publications/60474/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Inspect inferred action semantics, consistency limits and actual access to model weights.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Author abstract reports frame-by-frame action control; does not independently establish persistent hidden state or arbitrary causal interventions. Training dataset permissions and operating limits require separate evidence. [https://deepmind.google/research/publications/60474/](https://deepmind.google/research/publications/60474/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Training videos, compute, model licensing and interface access.

**CHECKED — source account (pass 2):** Research publication and pretrained computational apparatus; no independent model run. [https://deepmind.google/research/publications/60474/](https://deepmind.google/research/publications/60474/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2024 announcement, paper and successor Genie models.

**CHECKED — source account (pass 2):** Distinct from Genie 2, 3, and 4; preserve this initial research version. [https://deepmind.google/research/publications/60474/](https://deepmind.google/research/publications/60474/)


---

# S167 — Genie 2

## Public

**Coordinates:** Google DeepMind; December 2024.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Image conditioning produces responsive generated environments.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Google DeepMind announcement December 4, 2024, Jack Parker-Holder and collaborators. [https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/)

## Operational

**NOT RETRIEVED — operational record targets:** Announcement, example sequences, input controls and stated limitations

**CHECKED — source account (pass 2):** Promotes generation of action-controllable three-dimensional environments for embodied-agent evaluation and training. [https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate persistent-object failures, unseen viewpoints and differences between curated demos and ordinary sessions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Announcement and selected demos do not establish long-term permanence or transferable explicit world geometry. [https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Model service, inference and evaluation access.

**CHECKED — source account (pass 2):** Research demonstration, not an independently operated model in this dossier. [https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/)

## Historical

**NOT RETRIEVED — chronological record targets:** Genie 1 and December 2024 announcement, subsequent reports.

**CHECKED — source account (pass 2):** Genie 2 announcement follows the February 2024 Genie paper; later website links to Project Genie should not be projected back onto 2024 availability. [https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/)


---

# S168 — Genie 3

## Public

**Coordinates:** Google DeepMind; August 2025.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Longer responsive generation permits navigation through generated worlds.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Jack Parker-Holder and Shlomi Fruchter, DeepMind, August 5, 2025. [https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/)

## Operational

**NOT RETRIEVED — operational record targets:** Announcement, interaction clips, temporal limits and evaluation

**CHECKED — source account (pass 2):** Text prompts produce navigable environments with author-reported 24 FPS and 720p, with consistency on the order of minutes. [https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate contradictions between duration, consistency and physical behavior; identify supported interventions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Reported consistency is time-bounded and is not equivalent to proof of explicit world-state persistence. No independent runtime test. [https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Inference services, hardware and access restrictions.

**CHECKED — source account (pass 2):** Research model, interactive demonstration and underlying compute; access conditions at announcement and later product rollout differ. [https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/)

## Historical

**NOT RETRIEVED — chronological record targets:** Genie 2, 2025 announcement, rollout records and successors.

**CHECKED — source account (pass 2):** 2025 announcement is distinct from October 2026 Genie 4. [https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/)


---

# S169 — Marble

## Public

**Coordinates:** World Labs; 2025.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Generated imagery supports explorable and exportable spatial representations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** World Labs general-availability announcement November 12, 2025. [https://worldlabs.ai/blog/marble-world-model](https://worldlabs.ai/blog/marble-world-model)

## Operational

**NOT RETRIEVED — operational record targets:** Project release, input images, 3D outputs, editing/export tools

**CHECKED — source account (pass 2):** Accepts text, image, video and coarse layout inputs; authors describe interactive editing, expansion, combination and export as Gaussian splats, meshes or videos. [https://worldlabs.ai/blog/marble-world-model](https://worldlabs.ai/blog/marble-world-model)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare visual consistency with editable geometry, collision and unseen surfaces.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Exportable spatial form alone does not establish collision, game mechanics or causal simulation. The announcement does not validate every output independently. [https://worldlabs.ai/blog/marble-world-model](https://worldlabs.ai/blog/marble-world-model)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Cloud service, credits, output formats and access terms.

**CHECKED — source account (pass 2):** General-availability product, with earlier restricted beta access; generated artifacts have distinct export formats. [https://worldlabs.ai/blog/marble-world-model](https://worldlabs.ai/blog/marble-world-model)

## Historical

**NOT RETRIEVED — chronological record targets:** World Labs announcements, Marble release and later updates.

**CHECKED — source account (pass 2):** September 2025 beta preview precedes November launch; later Atlas announcements should be separately cataloged. [https://worldlabs.ai/blog/marble-world-model](https://worldlabs.ai/blog/marble-world-model)


---

# S170 — Neural Radiance Fields

## Public

**Coordinates:** ECCV; 2020.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Multiple images become a learned scene function for novel view synthesis.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Ben Mildenhall, Pratul Srinivasan, Matthew Tancik, Jonathan Barron, Ravi Ramamoorthi and Ren Ng; submitted March 19, 2020; v2 August 3, 2020; ECCV oral. [https://arxiv.org/abs/2003.08934](https://arxiv.org/abs/2003.08934)

## Operational

**NOT RETRIEVED — operational record targets:** Paper, camera poses, image datasets, volumetric rendering and code

**CHECKED — source account (pass 2):** A learned continuous function maps spatial position and view direction to density and radiance. Camera rays sample the field; differentiable volume rendering fits posed input images. [https://arxiv.org/abs/2003.08934](https://arxiv.org/abs/2003.08934)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate failure with moving scenes, poor coverage and ambiguity of density versus geometry.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Novel-view synthesis does not by itself establish explicit object identities or mechanics. Abstract checked, not a replication of accuracy claims. [https://arxiv.org/abs/2003.08934](https://arxiv.org/abs/2003.08934)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU training, calibrated images, camera estimation and time.

**CHECKED — source account (pass 2):** Requires multiple images with known camera poses and optimization of a scene representation. [https://arxiv.org/abs/2003.08934](https://arxiv.org/abs/2003.08934)

## Historical

**NOT RETRIEVED — chronological record targets:** 2020 paper, implementation and NeRF variants.

**CHECKED — source account (pass 2):** arXiv version history preserves the two 2020 submissions; implementation and later variants are distinct records. [https://arxiv.org/abs/2003.08934](https://arxiv.org/abs/2003.08934)


---

# S171 — 3D Gaussian Splatting

## Public

**Coordinates:** SIGGRAPH; 2023.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Photographic observations become spatial Gaussian primitives.

**Source leads (not all inspected):** [https://github.com/graphdeco-inria/gaussian-splatting](https://github.com/graphdeco-inria/gaussian-splatting)

**CHECKED — source account (pass 2):** Official implementation credits Kerbl, Kopanas, Leimkühler and Drettakis. [https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Scene data, optimization, splat parameters, novel-view renders and evaluation

**CHECKED — source account (pass 2):** Sparse points from camera calibration initialize 3D Gaussians; optimization includes anisotropic covariance and density control; visibility-aware splatting produces novel views. [https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare photometric fidelity with geometry/physical usefulness; locate floaters and occlusion gaps.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The paper's reported 1080p ≥30 FPS rendering concerns view synthesis, not collision, articulation or game physics. [https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU, COLMAP, rasterizer, camera paths and memory.

**CHECKED — source account (pass 2):** Training references and pretrained models are supplied per README; measured performance on other devices unverified. [https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 paper, repository and subsequent implementations.

**CHECKED — source account (pass 2):** README blob eb2cf6c09d61425e22bf492f36e0922db9d8311a; associated 2023 paper. [https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md)


---

# S172 — DreamFusion

## Public

**Coordinates:** Google Research; 2022.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A text-conditioned image prior guides optimization of a 3D representation.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Ben Poole, Ajay Jain, Jonathan T. Barron and Ben Mildenhall; arXiv submission September 29, 2022. [https://arxiv.org/abs/2209.14988](https://arxiv.org/abs/2209.14988)

## Operational

**NOT RETRIEVED — operational record targets:** Paper, score-distillation procedure, prompts and mesh/render examples

**CHECKED — source account (pass 2):** A pretrained text-to-image diffusion prior supplies an optimization signal to a randomly initialized NeRF; views sampled from varying camera angles guide 3D synthesis. [https://arxiv.org/abs/2209.14988](https://arxiv.org/abs/2209.14988)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate inconsistent views, geometry ambiguities and cherry-picked outputs.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Author claims relightability and view synthesis. Geometric fidelity and collision suitability do not follow from the abstract; no independent execution. [https://arxiv.org/abs/2209.14988](https://arxiv.org/abs/2209.14988)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Image diffusion prior, optimization compute and access to model.

**CHECKED — source account (pass 2):** Requires pretrained image model and iterative gradient optimization; no 3D training corpus is required by the stated method. [https://arxiv.org/abs/2209.14988](https://arxiv.org/abs/2209.14988)

## Historical

**NOT RETRIEVED — chronological record targets:** 2022 paper, subsequent text-to-3D implementations.

**CHECKED — source account (pass 2):** The paper and gallery are separate records; later open reimplementations must not be attributed to the original implementation without checking. [https://arxiv.org/abs/2209.14988](https://arxiv.org/abs/2209.14988)


---

# S173 — Zero-1-to-3

## Public

**Coordinates:** Columbia University and collaborators; 2023.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A single image conditions generation of alternative viewpoints.

**Source leads (not all inspected):** [https://github.com/cvlab-columbia/zero123](https://github.com/cvlab-columbia/zero123)

**CHECKED — source account (pass 2):** Zero123 documentation lists training scripts, Objaverse renderings, released checkpoints and a live demo. [https://github.com/cvlab-columbia/zero123/blob/main/README.md](https://github.com/cvlab-columbia/zero123/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Input image, relative camera parameters, generated views and reconstruction

**CHECKED — source account (pass 2):** Other projects integrate its image-conditioned views into 3D reconstruction, including Threestudio and Stable-Dreamfusion. [https://github.com/cvlab-columbia/zero123/blob/main/README.md](https://github.com/cvlab-columbia/zero123/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare unseen-surface inventions and multi-view inconsistencies.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The image-to-3D examples rely on other reconstruction systems; a generated view alone is not a mesh. Unseen surfaces are not verified observations. [https://github.com/cvlab-columbia/zero123/blob/main/README.md](https://github.com/cvlab-columbia/zero123/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Model weights, GPU, image training data and camera conventions.

**CHECKED — source account (pass 2):** Reported demo VRAM around 22 GB on RTX 3090/4090-class hardware; checkpoint iterations 105000, 165000, 230000, 300000 listed. [https://github.com/cvlab-columbia/zero123/blob/main/README.md](https://github.com/cvlab-columbia/zero123/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 paper, release and later Zero123 variants.

**CHECKED — source account (pass 2):** README blob a7c2c9b5e2163f451534c48fe6757a242c2ccca7. [https://github.com/cvlab-columbia/zero123/blob/main/README.md](https://github.com/cvlab-columbia/zero123/blob/main/README.md)


---

# S174 — Paint3D

## Public

**Coordinates:** 2023–24.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A mesh's UV layout supports generation of lighting-independent texture candidates.

**Source leads (not all inspected):** [https://github.com/OpenTexture/Paint3D](https://github.com/OpenTexture/Paint3D)

**CHECKED — source account (pass 2):** Project aims at 2K lighting-independent UV texture maps conditioned by text or image. [https://github.com/OpenTexture/Paint3D/blob/main/README.md](https://github.com/OpenTexture/Paint3D/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Mesh, UV atlas, coarse texture, refinement outputs and renders

**CHECKED — source account (pass 2):** Depth-aware diffusion generates view images; multi-view fusion builds coarse texture; separate UV Inpainting and UVHD models refine missing and illuminated regions. [https://github.com/OpenTexture/Paint3D/blob/main/README.md](https://github.com/OpenTexture/Paint3D/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate seam artifacts, baked illumination and coverage gaps; test relighting.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Authors explicitly identify holes and baked illumination in initial textures. Final lighting independence must be tested under new lights. [https://github.com/OpenTexture/Paint3D/blob/main/README.md](https://github.com/OpenTexture/Paint3D/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU diffusion models, UV conventions, texture resolution and mesh access.

**CHECKED — source account (pass 2):** Works on untextured meshes with UV layouts; weights, training budget and benchmark reproduction not inspected. [https://github.com/OpenTexture/Paint3D/blob/main/README.md](https://github.com/OpenTexture/Paint3D/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Paper, release and comparisons.

**CHECKED — source account (pass 2):** README references MVPaint release 2024-11-05 and MeshXL update 2024-09-26; blob b7937c682c1a17f4cec1d70eb8b4bd8000557c3e. [https://github.com/OpenTexture/Paint3D/blob/main/README.md](https://github.com/OpenTexture/Paint3D/blob/main/README.md)


---

# S175 — ControlNet

## Public

**Coordinates:** Stanford University and collaborators; 2023.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Depth, edges, pose and other conditions guide image synthesis.

**Source leads (not all inspected):** [https://github.com/lllyasviel/ControlNet](https://github.com/lllyasviel/ControlNet)

**CHECKED — source account (pass 2):** Official implementation of Adding Conditional Control to Text-to-Image Diffusion Models, arXiv:2302.05543. [https://github.com/lllyasviel/ControlNet/blob/main/README.md](https://github.com/lllyasviel/ControlNet/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Conditioning images, checkpoint, generated samples and control weights

**CHECKED — source account (pass 2):** ControlNet duplicates network blocks into locked and trainable copies; zero-initialized 1×1 convolutions link them. [https://github.com/lllyasviel/ControlNet/blob/main/README.md](https://github.com/lllyasviel/ControlNet/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Measure condition violations and variation under seeds; separate control from guarantee.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Preservation of base model weights is a structural choice, not a guarantee of exact spatial adherence in generated imagery. [https://github.com/lllyasviel/ControlNet/blob/main/README.md](https://github.com/lllyasviel/ControlNet/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Stable Diffusion, GPU, preprocessing and model licenses.

**CHECKED — source account (pass 2):** Fine-tuning rather than training all layers from scratch; claims of small-scale training not benchmarked here. [https://github.com/lllyasviel/ControlNet/blob/main/README.md](https://github.com/lllyasviel/ControlNet/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 paper, checkpoints and community variants.

**CHECKED — source account (pass 2):** README blob 7e240b1821386750d92e5180b130a802d8e956ce. [https://github.com/lllyasviel/ControlNet/blob/main/README.md](https://github.com/lllyasviel/ControlNet/blob/main/README.md)


---

# S176 — ComfyUI

## Public

**Coordinates:** 2023 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Generative operations are assembled into branching executable graphs.

**Source leads (not all inspected):** [https://github.com/comfyanonymous/ComfyUI](https://github.com/comfyanonymous/ComfyUI)

**CHECKED — source account (pass 2):** Current README identifies ComfyUI as a visual node-graph engine for image, video, audio and 3D production. [https://github.com/Comfy-Org/ComfyUI/blob/master/README.md](https://github.com/Comfy-Org/ComfyUI/blob/master/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Workflow JSON, node definitions, checkpoints, seeds and output metadata

**CHECKED — source account (pass 2):** Graph workflows expose models and parameters; App Mode can wrap workflows with simplified UI, API endpoints support external production. [https://github.com/Comfy-Org/ComfyUI/blob/master/README.md](https://github.com/Comfy-Org/ComfyUI/blob/master/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate missing custom nodes, model-version drift and non-reproducible graphs.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Marketing claims of optimization and low-memory execution are not comparative benchmark evidence. Closed partner nodes complicate reproducibility. [https://github.com/Comfy-Org/ComfyUI/blob/master/README.md](https://github.com/Comfy-Org/ComfyUI/blob/master/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU, Python environment, external model storage and licenses.

**CHECKED — source account (pass 2):** Local Windows/Linux/macOS and cloud routes; README claims 4 GB VRAM plus 8 GB RAM for large models using weight streaming. [https://github.com/Comfy-Org/ComfyUI/blob/master/README.md](https://github.com/Comfy-Org/ComfyUI/blob/master/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Early releases, node ecosystem and workflow format revisions.

**CHECKED — source account (pass 2):** Old repository lead was unavailable through connector; current Comfy-Org README blob 2de691bdb3483b221553d83a553650c323235110 checked. [https://github.com/Comfy-Org/ComfyUI/blob/master/README.md](https://github.com/Comfy-Org/ComfyUI/blob/master/README.md)


---

# S177 — Blender Geometry Nodes

## Public

**Coordinates:** Blender 2.92; 2021 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Nodes establish reusable computational relations among spatial forms.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Blender 2.92 release notes identify initial geometry-node implementation. [https://developer.blender.org/docs/release_notes/2.92/geometry_nodes/](https://developer.blender.org/docs/release_notes/2.92/geometry_nodes/)

## Operational

**NOT RETRIEVED — operational record targets:** Node trees, geometry attributes, modifier inputs and resulting meshes

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Initial nodes include Point Distribute, Point Instance, Boolean, Transform and Attribute Randomize; pebble-scattering example. [https://developer.blender.org/docs/release_notes/2.92/geometry_nodes/](https://developer.blender.org/docs/release_notes/2.92/geometry_nodes/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare procedural intent with evaluated mesh; identify migration failures across Blender versions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** First release explicitly scoped to groundwork, scattering and instancing, not entire modern Geometry Nodes feature set. [https://developer.blender.org/docs/release_notes/2.92/geometry_nodes/](https://developer.blender.org/docs/release_notes/2.92/geometry_nodes/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Blender runtime, hardware, asset libraries and rendering.

**CHECKED — source account or excerpt (pass 3):** Blender executable and Simon Thommes sample file. [https://developer.blender.org/docs/release_notes/2.92/geometry_nodes/](https://developer.blender.org/docs/release_notes/2.92/geometry_nodes/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2.92 introduction, field system revisions and user examples.

**CHECKED — source account or excerpt (pass 3):** 2.92 release in 2021; version-specific documentation. [https://developer.blender.org/docs/release_notes/2.92/geometry_nodes/](https://developer.blender.org/docs/release_notes/2.92/geometry_nodes/)


---

# S178 — Houdini procedural assets

## Public

**Coordinates:** SideFX; ongoing.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Parameterized node networks produce geometry and simulation families.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Houdini 22.0 digital asset manual. [https://www.sidefx.com/docs/houdini/assets/intro.html](https://www.sidefx.com/docs/houdini/assets/intro.html)

## Operational

**NOT RETRIEVED — operational record targets:** HDA files, parameter interfaces, networks, cache outputs and licensing

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Package subnetworks and associated files, promote selected parameters, encapsulate shaders and switch between low/high-resolution meshes. [https://www.sidefx.com/docs/houdini/assets/intro.html](https://www.sidefx.com/docs/houdini/assets/intro.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate locked nodes, seed dependence, solver failures and version-specific evaluation.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** User interface exposes selected controls rather than implementation; historical introduction date not established by current manual. [https://www.sidefx.com/docs/houdini/assets/intro.html](https://www.sidefx.com/docs/houdini/assets/intro.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Houdini license, compute, caches and host applications.

**CHECKED — source account or excerpt (pass 3):** HDA libraries, older OTL extension, HOUDINIPATH/otls and HOUDINI_OTLSCAN_PATH. [https://www.sidefx.com/docs/houdini/assets/intro.html](https://www.sidefx.com/docs/houdini/assets/intro.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Procedural tool lineage and successive asset system versions.

**CHECKED — source account or excerpt (pass 3):** Current version-specific manual; earlier formats explicitly distinguished. [https://www.sidefx.com/docs/houdini/assets/intro.html](https://www.sidefx.com/docs/houdini/assets/intro.html)


---

# S179 — OpenUSD

## Public

**Coordinates:** Pixar; open-sourced 2016.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Layered scene descriptions coordinate heterogeneous tools.

**Source leads (not all inspected):** [https://github.com/PixarAnimationStudios/OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD)

**CHECKED — source account (pass 2):** Universal Scene Description is documented as scalable time-sampled scene-description infrastructure. [https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md](https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** USD layers, references, payloads, variants and composition logs

**CHECKED — source account (pass 2):** Authoring, reading and streaming scene descriptions; builds can target WebAssembly and other embedded runtimes. [https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md](https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate conflicting overrides, unsupported schema and differences among renderers.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Scene description interchange does not guarantee equivalent physics, rendering or interaction across implementations. [https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md](https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** DCC software, plugins, asset resolution, storage and licenses.

**CHECKED — source account (pass 2):** README names CentOS 7 development environment, build/test on other systems and embedded library options. [https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md](https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Pixar internal history, 2016 release and Alliance development.

**CHECKED — source account (pass 2):** Current dev README blob c388fc9fc936b02cf1d7560b4f783c793b076379; historical 2016 release record not reopened here. [https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md](https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md)


---

# S180 — glTF 2.0

## Public

**Coordinates:** Khronos Group; 2017.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Mesh, material, animation and scene data are packaged for transfer.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Khronos 3D Formats Working Group, glTF 2.0 specification, retrieved edition 2.0.1 dated October 11, 2021, commit 8e798b02d254cea97659a333cfcb20875b62bdd4. [https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)

## Operational

**NOT RETRIEVED — operational record targets:** Specification, .gltf/.glb, UV/material bindings, conformance tests

**CHECKED — source account (pass 2):** Sections 3.5–3.10 specify scene hierarchy, transforms, binary data, mesh attributes, skins, textures, metallic-roughness materials and cameras. [https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate unsupported extensions, color-space differences, missing animation and importer drift.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The schema describes portable scene assets; a valid glTF object is not proof of its gameplay behavior or of equivalent rendering on every implementation. [https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Exporter/importer, GPU, texture compression and extension support.

**CHECKED — source account (pass 2):** JSON descriptions, buffers and URI/GLB packaging depend on compatible importers and renderers. [https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)

## Historical

**NOT RETRIEVED — chronological record targets:** 2017 specification, extensions and validation tools.

**CHECKED — source account (pass 2):** The retrieved 2021 revision is distinct from the 2017 release of glTF 2.0; preserve revision metadata. [https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)


---

# S181 — OpenTimelineIO

## Public

**Coordinates:** Pixar; open-sourced 2016.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Editorial decisions become transferable structures referencing media.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** OpenTimelineIO documentation retrieved as version 0.19.0.dev1. [https://opentimelineio.readthedocs.io/en/latest/](https://opentimelineio.readthedocs.io/en/latest/)

## Operational

**NOT RETRIEVED — operational record targets:** OTIO timeline, clips, ranges, adapters and edit comparison

**CHECKED — source account (pass 2):** The API represents editorial timing, tracks, clips, transitions, markers and metadata; plugin adapters support interchange, and media linkers resolve external media. [https://opentimelineio.readthedocs.io/en/latest/](https://opentimelineio.readthedocs.io/en/latest/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate effects unsupported by adapters, timecode ambiguities and missing media.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Audio and video are not embedded; portable edit decisions do not ensure that referenced media are available. The latest documentation also contains a policy on AI coding assistants. [https://opentimelineio.readthedocs.io/en/latest/](https://opentimelineio.readthedocs.io/en/latest/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Editing systems, file paths, codecs, adapters and versioning.

**CHECKED — source account (pass 2):** External storage and tool-specific adapters condition execution and reconstruction. [https://opentimelineio.readthedocs.io/en/latest/](https://opentimelineio.readthedocs.io/en/latest/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2016 release, Academy Software Foundation and evolving schema.

**CHECKED — source account (pass 2):** The retrieved development version should not be presented as the original 2016 implementation. [https://opentimelineio.readthedocs.io/en/latest/](https://opentimelineio.readthedocs.io/en/latest/)


---

# S182 — IIIF Presentation API 3.0

## Public

**Coordinates:** IIIF Consortium; 2020.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Archival images and audiovisual annotations become interoperable resources.

**Source leads (not all inspected):** [https://iiif.io/api/presentation/3.0/](https://iiif.io/api/presentation/3.0/)

**CHECKED — source account (pass 2):** Version 3.0.0 Presentation API standardizes structured descriptions of compound objects, including audiovisual and born-digital resources. [https://iiif.io/api/presentation/3.0/](https://iiif.io/api/presentation/3.0/)

## Operational

**NOT RETRIEVED — operational record targets:** Manifest, canvas, annotation pages, selectors and viewers

**CHECKED — source account (pass 2):** JSON-LD resources include Collection, Manifest, Canvas, Range, Annotation Page and Annotation. Links and properties support diverse client presentations. [https://iiif.io/api/presentation/3.0/](https://iiif.io/api/presentation/3.0/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate time/spatial targeting errors, access control and omitted metadata.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Standardized description is not the same as preserving all original behavior or unrestricted access. Authentication and presentation are distinct concerns. [https://iiif.io/api/presentation/3.0/](https://iiif.io/api/presentation/3.0/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Institutional repositories, HTTP, viewers and rights.

**CHECKED — source account (pass 2):** Editors represent Yale, Digirati, Getty, Princeton and Cornell; CC-BY specification. [https://iiif.io/api/presentation/3.0/](https://iiif.io/api/presentation/3.0/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2020 specification, earlier 2.x versions and implementations.

**CHECKED — source account (pass 2):** Current page identifies previous 2.1.1 and 3.0.0 stable versions; retain version-specific schemas. [https://iiif.io/api/presentation/3.0/](https://iiif.io/api/presentation/3.0/)


---

# S183 — W3C PROV

## Public

**Coordinates:** W3C; 2013.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Entities, activities and agents become a formal provenance vocabulary.

**Source leads (not all inspected):** [https://www.w3.org/TR/prov-dm/](https://www.w3.org/TR/prov-dm/)

**CHECKED — source account (pass 2):** W3C Recommendation dated April 30, 2013; editors Luc Moreau and Paolo Missier. [https://www.w3.org/TR/prov-dm/](https://www.w3.org/TR/prov-dm/)

## Operational

**NOT RETRIEVED — operational record targets:** PROV-DM, PROV-O, example graphs and validation constraints

**CHECKED — source account (pass 2):** Six components cover entities/activities/time, derivation, responsible agents, bundles, same-thing relations and collections. [https://www.w3.org/TR/prov-dm/](https://www.w3.org/TR/prov-dm/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate ambiguous derivation, missing agents and unverifiable assertions in real implementations.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Provenance enables reliability assessment but does not itself prove a claim truthful or an operation faithfully logged. Normative English version and errata distinguished. [https://www.w3.org/TR/prov-dm/](https://www.w3.org/TR/prov-dm/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Web standards, serialization, identifiers and preservation infrastructure.

**CHECKED — source account (pass 2):** W3C consortium, distributed institutional contributors and implementation report. [https://www.w3.org/TR/prov-dm/](https://www.w3.org/TR/prov-dm/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2013 Recommendations and subsequent domain applications.

**CHECKED — source account (pass 2):** Links to March 12 Proposed Recommendation and April 30 final specification. [https://www.w3.org/TR/prov-dm/](https://www.w3.org/TR/prov-dm/)


---

# S184 — Harris Matrix

## Public

**Coordinates:** Edward C. Harris; Winchester fieldwork; 1973.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Stratigraphic relationships become a formal record of formation order.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Harris's site dates invention 1973, first publication 1975 and book 1979. [https://harrismatrix.com/](https://harrismatrix.com/)

## Operational

**NOT RETRIEVED — operational record targets:** Context sheets, matrix diagrams, excavation drawings and published method

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Diagram sequences using surfaces and deposits with relative time; cites Wolvesey Palace excavation 1970–71. [https://harrismatrix.com/](https://harrismatrix.com/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate contexts with uncertain relationships and differences between field records and reconstructed matrix.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher would not reprint 1989 second edition; Harris acquired stock and rights for free distribution. Actual field notebooks not retrieved. [https://harrismatrix.com/](https://harrismatrix.com/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Excavation access, recording labor, paper and institutional archive.

**CHECKED — source account or excerpt (pass 3):** Winchester excavation, book rights and online distribution. [https://harrismatrix.com/](https://harrismatrix.com/)

## Historical

**NOT RETRIEVED — chronological record targets:** Winchester work, Principles of Archaeological Stratigraphy and software adoption.

**CHECKED — source account or excerpt (pass 3):** 1973 method, 1975 paper, 1979 first edition, 1989 second edition. [https://harrismatrix.com/](https://harrismatrix.com/)


---

# S185 — Model Context Protocol

## Public

**Coordinates:** Anthropic; November 2024.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** External resources and operations become discoverable through model-facing interfaces.

**Source leads (not all inspected):** [https://modelcontextprotocol.io/](https://modelcontextprotocol.io/)

**CHECKED — source account (pass 2):** MCP dated specification defines standardized LLM application access to external tools and context. [https://modelcontextprotocol.io/specification/2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25)

## Operational

**NOT RETRIEVED — operational record targets:** Protocol versions, tool schemas, request/response logs and transport

**CHECKED — source account (pass 2):** JSON-RPC 2.0 hosts, clients and servers negotiate capabilities; resources, prompts, tools, sampling, roots and elicitation are distinct features. [https://modelcontextprotocol.io/specification/2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate tool permission, authentication and model-selection failures; separate interface availability from actual calls.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** A protocol connection does not prove a tool was invoked, a model understood results, or permissions were appropriately configured. Capability negotiation is not execution evidence. [https://modelcontextprotocol.io/specification/2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Clients, servers, credentials, network and trust boundaries.

**CHECKED — source account (pass 2):** TypeScript authoritative schema and stateful connections; LSP acknowledged as precedent. [https://modelcontextprotocol.io/specification/2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25)

## Historical

**NOT RETRIEVED — chronological record targets:** 2024 introduction, specification revisions and ecosystem governance.

**CHECKED — source account (pass 2):** This is November 25, 2025 version, not the initial November 2024 release. [https://modelcontextprotocol.io/specification/2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25)


---

# S186 — Blender MCP

## Public

**Coordinates:** ahujasid/blender-mcp.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Agents can manipulate and inspect a Blender scene through a tool interface.

**Source leads (not all inspected):** [https://github.com/ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp)

**CHECKED — source account or excerpt (pass 3):** Mirror/fork README identifies BlenderMCP v1.5.5, original project attribution to Siddharth. [https://github.com/bsmr/ahujasid---blender-mcp/blob/main/README.md](https://github.com/bsmr/ahujasid---blender-mcp/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Server/addon, tool schemas, generated scene and invocation logs

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Blender addon socket server plus MCP server, JSON commands/responses, scene inspection, arbitrary Python execution and screenshot support. [https://github.com/bsmr/ahujasid---blender-mcp/blob/main/README.md](https://github.com/bsmr/ahujasid---blender-mcp/blob/main/README.md)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate unsupported operations, context mismatch and changes not represented in summaries.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Fork not verified against upstream commit; arbitrary Python and telemetry are documented; disabling consent may still retain minimal usage data according to README. [https://github.com/bsmr/ahujasid---blender-mcp/blob/main/README.md](https://github.com/bsmr/ahujasid---blender-mcp/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Blender version, Python server, local socket and permissions.

**CHECKED — source account or excerpt (pass 3):** Blender 3.0+, Python 3.10+, uv, optional external asset providers. [https://github.com/bsmr/ahujasid---blender-mcp/blob/main/README.md](https://github.com/bsmr/ahujasid---blender-mcp/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Repository release and tool/schema revisions.

**CHECKED — source account or excerpt (pass 3):** Later mirrored README, not original release; original repo retrieval failed. [https://github.com/bsmr/ahujasid---blender-mcp/blob/main/README.md](https://github.com/bsmr/ahujasid---blender-mcp/blob/main/README.md)


---

# S187 — Playwright MCP

## Public

**Coordinates:** Microsoft.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Browser observation and action are callable operations.

**Source leads (not all inspected):** [https://github.com/microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)

**CHECKED — source account (pass 2):** MCP server exposes Playwright browser interaction through accessibility snapshots. [https://github.com/microsoft/playwright-mcp/blob/main/README.md](https://github.com/microsoft/playwright-mcp/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Tool schemas, accessibility snapshots, screenshots, browser events and action traces

**CHECKED — source account (pass 2):** Structured accessibility trees allow deterministic tool invocation without a vision model; CLI+skills is documented as an alternative interface. [https://github.com/microsoft/playwright-mcp/blob/main/README.md](https://github.com/microsoft/playwright-mcp/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare DOM-derived observations with visible UI, locate hidden-state access and failed interactions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** README explicitly says MCP context can be costly compared to CLI for high-throughput coding agents. Structured observations may not disclose visual animation behavior. [https://github.com/microsoft/playwright-mcp/blob/main/README.md](https://github.com/microsoft/playwright-mcp/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Browser/OS, authentication, networking and test permissions.

**CHECKED — source account (pass 2):** Browser automation, persistent page context, tool schemas, token budgets. [https://github.com/microsoft/playwright-mcp/blob/main/README.md](https://github.com/microsoft/playwright-mcp/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Release history, Playwright versions and tool changes.

**CHECKED — source account (pass 2):** README blob b795ee384b19033ac6b5deea83f2b5352ea3c68f; CLI route must be treated as distinct from MCP. [https://github.com/microsoft/playwright-mcp/blob/main/README.md](https://github.com/microsoft/playwright-mcp/blob/main/README.md)


---

# S188 — UI-TARS

## Public

**Coordinates:** ByteDance; 2025.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Graphical interfaces are observed and operated by multimodal agents.

**Source leads (not all inspected):** [https://github.com/bytedance/UI-TARS-desktop](https://github.com/bytedance/UI-TARS-desktop)

**CHECKED — source account (pass 2):** Current repository describes Agent TARS, CLI and web UI alongside UI-TARS Desktop. [https://github.com/bytedance/UI-TARS-desktop/blob/main/README.md](https://github.com/bytedance/UI-TARS-desktop/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Action schema, screenshots, input traces, model and benchmark

**CHECKED — source account (pass 2):** MCP integration, remote browser/computer operators, stream viewer, tool-call timing and runtime settings. [https://github.com/bytedance/UI-TARS-desktop/blob/main/README.md](https://github.com/bytedance/UI-TARS-desktop/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate wrong clicks, repeated actions, unavailable accessibility state and task failures.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Release text is author-reported; it does not establish every tool's reliability or human-equivalent interaction. Separate historical Desktop from current Agent TARS. [https://github.com/bytedance/UI-TARS-desktop/blob/main/README.md](https://github.com/bytedance/UI-TARS-desktop/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Desktop runtime, credentials, model inference and operating-system access.

**CHECKED — source account (pass 2):** AIO agent sandbox listed as isolated tool-execution environment; remote operators involve additional infrastructure. [https://github.com/bytedance/UI-TARS-desktop/blob/main/README.md](https://github.com/bytedance/UI-TARS-desktop/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2025 model/paper and desktop repository releases.

**CHECKED — source account (pass 2):** Release entries: 2025-06-12 Desktop v0.2.0, 2025-06-25 Agent TARS beta, 2025-11-05 CLI v0.3.0; blob f0212726e09f5b83f136b5e69b615f4a4fe858ca. [https://github.com/bytedance/UI-TARS-desktop/blob/main/README.md](https://github.com/bytedance/UI-TARS-desktop/blob/main/README.md)


---

# S189 — ReAct

## Public

**Coordinates:** Princeton University and Google Research; 2022–23.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Model-generated action selections alternate with external observations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Shunyu Yao and six coauthors, ReAct, submitted October 6, 2022; revised March 10, 2023, v3. [https://arxiv.org/abs/2210.03629](https://arxiv.org/abs/2210.03629)

## Operational

**NOT RETRIEVED — operational record targets:** Paper, task prompts, action/observation examples and evaluation traces

**CHECKED — source account (pass 2):** Interleaves generated reasoning records and external actions; authors evaluate HotpotQA, FEVER, ALFWorld and WebShop. [https://arxiv.org/abs/2210.03629](https://arxiv.org/abs/2210.03629)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish declared reasoning from actual tool results; locate unsupported claims and failed retrieval.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Abstract reports improvement of 34 and 10 percentage points on the last two tasks against selected baselines; this is author-reported, not independent validation. Generated reasoning records are not transparent access to the model's internal cognition. [https://arxiv.org/abs/2210.03629](https://arxiv.org/abs/2210.03629)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Language model APIs, benchmark access, context and budget.

**CHECKED — source account (pass 2):** Interaction with external resources such as a Wikipedia API or task environments is part of the apparatus. [https://arxiv.org/abs/2210.03629](https://arxiv.org/abs/2210.03629)

## Historical

**NOT RETRIEVED — chronological record targets:** 2022 preprint, 2023 publication and implementations.

**CHECKED — source account (pass 2):** v3 identified as ICLR camera-ready version; distinguish later agent-framework implementations from this experiment. [https://arxiv.org/abs/2210.03629](https://arxiv.org/abs/2210.03629)


---

# S190 — AutoGPT

## Public

**Coordinates:** Significant Gravitas; 2023.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Textual goals lead to recursively selected tool operations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Current README describes Otto coordinating configurable AI specialists for work. [https://github.com/Significant-Gravitas/AutoGPT/blob/master/README.md](https://github.com/Significant-Gravitas/AutoGPT/blob/master/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Initial prompt, agent logs, tool implementations, storage and later platform versions

**CHECKED — source account (pass 2):** Users brief specialists and connect apps; a demo shows delegated content and research tasks. [https://github.com/Significant-Gravitas/AutoGPT/blob/master/README.md](https://github.com/Significant-Gravitas/AutoGPT/blob/master/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate stalled loops, unauthorized operations, cost and incomplete goals.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** A 15-second highlight is edited and accelerated; current Otto interface is not evidence of the original 2023 AutoGPT loop. Earlier README and tags needed. [https://github.com/Significant-Gravitas/AutoGPT/blob/master/README.md](https://github.com/Significant-Gravitas/AutoGPT/blob/master/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Model APIs, filesystem, network permissions and resource limits.

**CHECKED — source account (pass 2):** App connections, specialists and trial-based product workflow described. [https://github.com/Significant-Gravitas/AutoGPT/blob/master/README.md](https://github.com/Significant-Gravitas/AutoGPT/blob/master/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 initial repository and later architectural changes.

**CHECKED — source account (pass 2):** README blob 951eda9dfd4c43e0cab092796e67acd9ad0daf34 documents a later incarnation, not a historical snapshot. [https://github.com/Significant-Gravitas/AutoGPT/blob/master/README.md](https://github.com/Significant-Gravitas/AutoGPT/blob/master/README.md)


---

# S191 — SWE-bench

## Public

**Coordinates:** Princeton University; 2023–24.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Real repository issues become executable repair evaluation tasks.

**Source leads (not all inspected):** [https://github.com/SWE-bench/SWE-bench](https://github.com/SWE-bench/SWE-bench)

**CHECKED — source account (pass 2):** README lists Verified, Multimodal and cloud evaluation releases. [https://github.com/SWE-bench/SWE-bench/blob/main/README.md](https://github.com/SWE-bench/SWE-bench/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Issue text, baseline commit, gold patch, test harness and logs

**CHECKED — source account (pass 2):** Docker-based evaluation harness, selected software issues, executable tests and local or remote evaluation. [https://github.com/SWE-bench/SWE-bench/blob/main/README.md](https://github.com/SWE-bench/SWE-bench/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate contamination, environmental failure and difference between passing tests and desired repair.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Verified contains 500 human-reviewed solvable problems, while Multimodal v2 lists 480 tasks. These are distinct sets, not interchangeable measures. [https://github.com/SWE-bench/SWE-bench/blob/main/README.md](https://github.com/SWE-bench/SWE-bench/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Container images, dependency versions, repositories and compute.

**CHECKED — source account (pass 2):** Docker, Modal cloud and sb-cli; costs and benchmark contamination not assessed here. [https://github.com/SWE-bench/SWE-bench/blob/main/README.md](https://github.com/SWE-bench/SWE-bench/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 preprint, 2024 release, Verified and later variants.

**CHECKED — source account (pass 2):** 2024-06-27 Docker transition; 2024-08-13 Verified; 2026-09-01 Multimodal v2 announcement. Blob 67b0dcc8c3fa5255b0d027795affc2e93a7c10a9. [https://github.com/SWE-bench/SWE-bench/blob/main/README.md](https://github.com/SWE-bench/SWE-bench/blob/main/README.md)


---

# S192 — Recomp Harness MCP

## Public

**Coordinates:** sp00nznet/recomp-harness-mcp.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Static game-recompilation tools are exposed to agents.

**Source leads (not all inspected):** [https://github.com/sp00nznet/recomp-harness-mcp](https://github.com/sp00nznet/recomp-harness-mcp)

**CHECKED — source account (pass 2):** README describes an MCP control plane for static-recompilation harnesses across 21 platforms. [https://github.com/sp00nznet/recomp-harness-mcp/blob/main/README.md](https://github.com/sp00nznet/recomp-harness-mcp/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Tool schemas, build configurations, translation logs and runtime tests

**CHECKED — source account (pass 2):** Original machine code is lifted function by function to C and linked against a runtime emulating hardware interfaces; external local harnesses are indexed. [https://github.com/sp00nznet/recomp-harness-mcp/blob/main/README.md](https://github.com/sp00nznet/recomp-harness-mcp/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Verify exact target support and distinguish translated behavior from reconstructed assets.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The server is not itself the collection of harnesses. Native behavior depends on handwritten runtime accuracy; no claim of full audiovisual equivalence established here. [https://github.com/sp00nznet/recomp-harness-mcp/blob/main/README.md](https://github.com/sp00nznet/recomp-harness-mcp/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Toolchains, legally obtained binaries, platform dependencies and permissions.

**CHECKED — source account (pass 2):** Local recomp-root, tool server, original binary and host runtime; ownership and availability of ROMs not assumed. [https://github.com/sp00nznet/recomp-harness-mcp/blob/main/README.md](https://github.com/sp00nznet/recomp-harness-mcp/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Repository releases and upstream recompilation projects.

**CHECKED — source account (pass 2):** README blob b6eb6f507e7064661b44de7fdb4cade74e57005b; names N64 ports as examples of static recompilation. [https://github.com/sp00nznet/recomp-harness-mcp/blob/main/README.md](https://github.com/sp00nznet/recomp-harness-mcp/blob/main/README.md)


---

# S193 — N64Recomp

## Public

**Coordinates:** N64Recomp project.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Existing game code can be statically translated for contemporary execution.

**Source leads (not all inspected):** [https://github.com/N64Recomp/N64Recomp](https://github.com/N64Recomp/N64Recomp)

**CHECKED — source account (pass 2):** N64: Recompiled describes a static translator from N64 binary code to C. [https://github.com/N64Recomp/N64Recomp/blob/main/README.md](https://github.com/N64Recomp/N64Recomp/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Recompiler source, input metadata, generated code and test logs

**CHECKED — source account (pass 2):** Symbols and metadata partition the binary into functions; instructions are translated literally, e.g. addiu to an ADD32 macro in generated C. [https://github.com/N64Recomp/N64Recomp/blob/main/README.md](https://github.com/N64Recomp/N64Recomp/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate unsupported instructions, library dependencies and differences in runtime behavior.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Symbol metadata and runtime support are required. Recompiled functions alone are not complete games; speed and equivalence claims require tests. [https://github.com/N64Recomp/N64Recomp/blob/main/README.md](https://github.com/N64Recomp/N64Recomp/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Original binary rights, build toolchain, emulator/runtime support.

**CHECKED — source account (pass 2):** Host C compiler and associated runtime; binary and metadata must be obtained separately. [https://github.com/N64Recomp/N64Recomp/blob/main/README.md](https://github.com/N64Recomp/N64Recomp/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Repository versions and example ports.

**CHECKED — source account (pass 2):** README credits jamulator and IDO static recompilation precedents; blob 82b84af798abb3c2a19ccc3729b3f830f4d6551d. [https://github.com/N64Recomp/N64Recomp/blob/main/README.md](https://github.com/N64Recomp/N64Recomp/blob/main/README.md)


---

# S194 — DOOM source release

## Public

**Coordinates:** id Software; December 1997.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Game source becomes available for alternative implementations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Original John Carmack README dated December 23, 1997, preserved in repository now labeled GPL-2.0. [https://github.com/id-Software/DOOM](https://github.com/id-Software/DOOM)

## Operational

**NOT RETRIEVED — operational record targets:** Released source archive, README/license, original data files and ports

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** linuxdoom-1.10, separate sound server and serial/network sources; users require real DOOM data. [https://github.com/id-Software/DOOM](https://github.com/id-Software/DOOM)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish source availability from asset rights; compare original execution with port behavior.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** DOS source not released because of copyrighted sound library; original README says non-profit use while repository now uses GPL-2.0. Licensing layers must be distinguished. [https://github.com/id-Software/DOOM](https://github.com/id-Software/DOOM)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Toolchain, OS, WAD files, user hardware and licensing.

**CHECKED — source account or excerpt (pass 3):** Linux-only build at release; Bernd Kreimeier cleaned code; original game assets separately required. [https://github.com/id-Software/DOOM](https://github.com/id-Software/DOOM)

## Historical

**NOT RETRIEVED — chronological record targets:** 1997 release, later GPL release and source-port histories.

**CHECKED — source account or excerpt (pass 3):** 1997 release text and later GPL repository layer. [https://github.com/id-Software/DOOM](https://github.com/id-Software/DOOM)


---

# S195 — The Society of Mind

## Public

**Coordinates:** Marvin Minsky; 1986.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Mind is described as interactions among heterogeneous processes.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Publisher reproduces Minsky's Chapter 1 prologue, copyright 1985–86; 1988 edition, 336 pages. [https://www.simonandschuster.com/books/Society-Of-Mind/Marvin-Minsky/9780671657130](https://www.simonandschuster.com/books/Society-Of-Mind/Marvin-Minsky/9780671657130)

## Operational

**NOT RETRIEVED — operational record targets:** Book chapters, diagrams, examples and earlier AI writings

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Simple mental agents organized into societies; prologue describes nonlinear cross-connections among small ideas. [https://www.simonandschuster.com/books/Society-Of-Mind/Marvin-Minsky/9780671657130](https://www.simonandschuster.com/books/Society-Of-Mind/Marvin-Minsky/9780671657130)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate places where agent metaphor does not specify an implementation; preserve criticisms.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Minsky explicitly acknowledges lack of tidy linear ordering; prologue is conceptual, not execution evidence for contemporary swarms. [https://www.simonandschuster.com/books/Society-Of-Mind/Marvin-Minsky/9780671657130](https://www.simonandschuster.com/books/Society-Of-Mind/Marvin-Minsky/9780671657130)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publication, MIT AI research and computational examples.

**CHECKED — source account or excerpt (pass 3):** Simon & Schuster print edition; book composed as many interconnected short units. [https://www.simonandschuster.com/books/Society-Of-Mind/Marvin-Minsky/9780671657130](https://www.simonandschuster.com/books/Society-Of-Mind/Marvin-Minsky/9780671657130)

## Historical

**NOT RETRIEVED — chronological record targets:** 1986 book, related lecture/writing history and later editions.

**CHECKED — source account or excerpt (pass 3):** 1986 work and March 15, 1988 edition. [https://www.simonandschuster.com/books/Society-Of-Mind/Marvin-Minsky/9780671657130](https://www.simonandschuster.com/books/Society-Of-Mind/Marvin-Minsky/9780671657130)


---

# S196 — Conversation Theory

## Public

**Coordinates:** Gordon Pask; 1970s.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Learning and knowing are investigated through interaction and teach-back.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Paul Pangaro's Pask bibliography includes Conversation Theory 1976 and related 1975 books. [https://www.pangaro.com/pask-pdfs.html](https://www.pangaro.com/pask-pdfs.html)

## Operational

**NOT RETRIEVED — operational record targets:** Pask's books, entailment meshes, teaching apparatus and protocols

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Archive also lists 1964 Cybernetic Theatre, 1962 design conference and 1961 evolutionary model papers. [https://www.pangaro.com/pask-pdfs.html](https://www.pangaro.com/pask-pdfs.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate differences between participant understanding and formal success criteria.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Bibliography and links checked; actual teaching interaction transcripts and book argument not retrieved. [https://www.pangaro.com/pask-pdfs.html](https://www.pangaro.com/pask-pdfs.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Research labs, learner access, experimental tasks and recording.

**CHECKED — source account or excerpt (pass 3):** Privately circulated System Research/Theatre Workshop monograph; books distributed as PDFs and ZIPs. [https://www.pangaro.com/pask-pdfs.html](https://www.pangaro.com/pask-pdfs.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Earlier teaching machines, 1970s theory texts and applications.

**CHECKED — source account or excerpt (pass 3):** 1961–76 sequence of linked research outputs. [https://www.pangaro.com/pask-pdfs.html](https://www.pangaro.com/pask-pdfs.html)


---

# S197 — Laws of Form

## Public

**Coordinates:** George Spencer-Brown; 1969.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Distinctions become formal operations within a calculus.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Salk Library accession 005980, QA 9 S63 1969, Allen & Unwin London, xxii + 141 pages. [https://jonas.salk.edu/cgi-bin/koha/opac-detail.pl?biblionumber=5135](https://jonas.salk.edu/cgi-bin/koha/opac-detail.pl?biblionumber=5135)

## Operational

**NOT RETRIEVED — operational record targets:** First edition, forms, axioms, proofs and notation variants

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Catalog classifies symbolic/mathematical logic; bibliography pp. 136–137. [https://jonas.salk.edu/cgi-bin/koha/opac-detail.pl?biblionumber=5135](https://jonas.salk.edu/cgi-bin/koha/opac-detail.pl?biblionumber=5135)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate mathematical claims versus philosophical extensions and competing readings.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog-level inspection only; proof sequences and later contested interpretations not read. [https://jonas.salk.edu/cgi-bin/koha/opac-detail.pl?biblionumber=5135](https://jonas.salk.edu/cgi-bin/koha/opac-detail.pl?biblionumber=5135)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Print notation, publication and disciplinary reception.

**CHECKED — source account or excerpt (pass 3):** 23 cm illustrated physical copy, ISBN 0045100284. [https://jonas.salk.edu/cgi-bin/koha/opac-detail.pl?biblionumber=5135](https://jonas.salk.edu/cgi-bin/koha/opac-detail.pl?biblionumber=5135)

## Historical

**NOT RETRIEVED — chronological record targets:** 1969 edition, later editions and commentaries.

**CHECKED — source account or excerpt (pass 3):** 1969 edition. [https://jonas.salk.edu/cgi-bin/koha/opac-detail.pl?biblionumber=5135](https://jonas.salk.edu/cgi-bin/koha/opac-detail.pl?biblionumber=5135)


---

# S198 — The Logic of Scientific Discovery

## Public

**Coordinates:** Karl Popper; German edition 1934/1935.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Tests are organized around possible rejection of empirical hypotheses.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Routledge second edition 2002, 544 pages. [https://www.routledge.com/The-Logic-of-Scientific-Discovery-2nd-Edition/Popper/p/book/9780415278447](https://www.routledge.com/The-Logic-of-Scientific-Discovery-2nd-Edition/Popper/p/book/9780415278447)

## Operational

**NOT RETRIEVED — operational record targets:** German/English editions, falsification passages and examples

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Contents list empirical basis, degrees of testability, probability and corroboration alongside falsifiability. [https://www.routledge.com/The-Logic-of-Scientific-Discovery-2nd-Edition/Popper/p/book/9780415278447](https://www.routledge.com/The-Logic-of-Scientific-Discovery-2nd-Edition/Popper/p/book/9780415278447)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish logical testability from historical scientific practice; verify publication dating convention.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher summary not original 1934/1959 text; edition comparison and objections remain open. [https://www.routledge.com/The-Logic-of-Scientific-Discovery-2nd-Edition/Popper/p/book/9780415278447](https://www.routledge.com/The-Logic-of-Scientific-Discovery-2nd-Edition/Popper/p/book/9780415278447)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publishing and philosophy-of-science context.

**CHECKED — source account or excerpt (pass 3):** Routledge Classics print/e-book editions. [https://www.routledge.com/The-Logic-of-Scientific-Discovery-2nd-Edition/Popper/p/book/9780415278447](https://www.routledge.com/The-Logic-of-Scientific-Discovery-2nd-Edition/Popper/p/book/9780415278447)

## Historical

**NOT RETRIEVED — chronological record targets:** Original German issue, 1959 English translation and responses.

**CHECKED — source account or excerpt (pass 3):** 2002 edition of earlier work. [https://www.routledge.com/The-Logic-of-Scientific-Discovery-2nd-Edition/Popper/p/book/9780415278447](https://www.routledge.com/The-Logic-of-Scientific-Discovery-2nd-Edition/Popper/p/book/9780415278447)


---

# S199 — The Sciences of the Artificial

## Public

**Coordinates:** Herbert Simon; 1969.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Artifacts are investigated through purpose, organization and environment.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** MIT Press third edition, September 26, 1996, 248 pages, ISBN 9780262691918. [https://mitpress.mit.edu/9780262691918/the-sciences-of-the-artificial/](https://mitpress.mit.edu/9780262691918/the-sciences-of-the-artificial/)

## Operational

**NOT RETRIEVED — operational record targets:** First edition, design chapters and later revisions

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Publisher frames empirical science of designed, artificial systems and their purposes. [https://mitpress.mit.edu/9780262691918/the-sciences-of-the-artificial/](https://mitpress.mit.edu/9780262691918/the-sciences-of-the-artificial/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate edition-dependent claims and differences between formal design and situated use.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Edition is not original 1969 text; changes to chapters and computational examples require collation. [https://mitpress.mit.edu/9780262691918/the-sciences-of-the-artificial/](https://mitpress.mit.edu/9780262691918/the-sciences-of-the-artificial/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** MIT Press, engineering/design research and institutional contexts.

**CHECKED — source account or excerpt (pass 3):** MIT Press paperback marked out of print; e-book listed. [https://mitpress.mit.edu/9780262691918/the-sciences-of-the-artificial/](https://mitpress.mit.edu/9780262691918/the-sciences-of-the-artificial/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1969 first edition, subsequent editions and design reception.

**CHECKED — source account or excerpt (pass 3):** 1996 third edition, subsequent 2019 reissue. [https://mitpress.mit.edu/9780262691918/the-sciences-of-the-artificial/](https://mitpress.mit.edu/9780262691918/the-sciences-of-the-artificial/)


---

# S200 — The Image of the City

## Public

**Coordinates:** Kevin Lynch; MIT research; 1960.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Situated urban experience is studied through mental maps and interviews.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** MIT Press ISBN 9780262620017, 208 pages, paperback June 15 1964; hardcover June 15 1960. [https://mitpress.mit.edu/9780262620017/the-image-of-the-city/](https://mitpress.mit.edu/9780262620017/the-image-of-the-city/)

## Operational

**NOT RETRIEVED — operational record targets:** Boston/Jersey City/Los Angeles maps, interview records, drawings and book

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Studies Los Angeles, Boston, Jersey City underpin imageability as criterion for urban form. [https://mitpress.mit.edu/9780262620017/the-image-of-the-city/](https://mitpress.mit.edu/9780262620017/the-image-of-the-city/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate sample selection, differences among respondents and limitations of legibility categories.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher account does not include field interview transcripts, sampling or divergent maps. [https://mitpress.mit.edu/9780262620017/the-image-of-the-city/](https://mitpress.mit.edu/9780262620017/the-image-of-the-city/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Urban fieldwork, participants, mapping and publication.

**CHECKED — source account or excerpt (pass 3):** Harvard-MIT Joint Center for Urban Studies series; print edition. [https://mitpress.mit.edu/9780262620017/the-image-of-the-city/](https://mitpress.mit.edu/9780262620017/the-image-of-the-city/)

## Historical

**NOT RETRIEVED — chronological record targets:** Research project, 1960 book and later planning applications.

**CHECKED — source account or excerpt (pass 3):** 1960 book and 1964 paperback. [https://mitpress.mit.edu/9780262620017/the-image-of-the-city/](https://mitpress.mit.edu/9780262620017/the-image-of-the-city/)


---

# S201 — A Pattern Language

## Public

**Coordinates:** Christopher Alexander and collaborators; 1977.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Patterns express relationships intended to guide spatial construction.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Bibliographic account identifies Alexander, Ishikawa, Silverstein and collaborators, 1977 Oxford University Press. [https://www.canonreferences.com/alandala/a-pattern-language](https://www.canonreferences.com/alandala/a-pattern-language)

## Operational

**NOT RETRIEVED — operational record targets:** Book's numbered patterns, diagrams, examples and linking structure

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** 253 patterns span regions to doorknobs; produced through Center for Environmental Structure. [https://www.canonreferences.com/alandala/a-pattern-language](https://www.canonreferences.com/alandala/a-pattern-language)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate incompatibilities among patterns, cultural assumptions and differences between cited examples and implementations.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Secondary reference, not pattern-level validation or actual building outcomes. [https://www.canonreferences.com/alandala/a-pattern-language](https://www.canonreferences.com/alandala/a-pattern-language)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publishing, architectural practice, construction resources and occupants.

**CHECKED — source account or excerpt (pass 3):** Berkeley research team, CES series, printed pattern collection. [https://www.canonreferences.com/alandala/a-pattern-language](https://www.canonreferences.com/alandala/a-pattern-language)

## Historical

**NOT RETRIEVED — chronological record targets:** 1977 book, Timeless Way of Building and subsequent adaptations.

**CHECKED — source account or excerpt (pass 3):** 1977 volume 2 alongside other CES books. [https://www.canonreferences.com/alandala/a-pattern-language](https://www.canonreferences.com/alandala/a-pattern-language)


---

# S202 — The Oregon Experiment

## Public

**Coordinates:** Christopher Alexander and collaborators; University of Oregon; 1970s.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Incremental design and participation become planning procedures.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** CES archive identifies 1975 book, 189 pp., five authors. [https://christopher-alexander-ces-archive.org/book-overview/the-oregon-experiment/](https://christopher-alexander-ces-archive.org/book-overview/the-oregon-experiment/)

## Operational

**NOT RETRIEVED — operational record targets:** Campus plans, pattern selection, committees, budgets and subsequent projects

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Six principles: organic order, participation, incremental growth, patterns, diagnosis and coordination; university community described as 15,000. [https://christopher-alexander-ces-archive.org/book-overview/the-oregon-experiment/](https://christopher-alexander-ces-archive.org/book-overview/the-oregon-experiment/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare stated participation with actual allocation of decision power; locate failed or delayed projects.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Project authors' account of participation does not establish actual distribution of decision-making; meeting records not retrieved. [https://christopher-alexander-ces-archive.org/book-overview/the-oregon-experiment/](https://christopher-alexander-ces-archive.org/book-overview/the-oregon-experiment/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** University governance, land, construction budgets and users.

**CHECKED — source account or excerpt (pass 3):** University of Oregon community and Oxford University Press. [https://christopher-alexander-ces-archive.org/book-overview/the-oregon-experiment/](https://christopher-alexander-ces-archive.org/book-overview/the-oregon-experiment/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1975 publication, campus development and retrospective assessments.

**CHECKED — source account or excerpt (pass 3):** 1975 CES series vol. 3, implementation account. [https://christopher-alexander-ces-archive.org/book-overview/the-oregon-experiment/](https://christopher-alexander-ces-archive.org/book-overview/the-oregon-experiment/)


---

# S203 — Fun Palace

## Public

**Coordinates:** Cedric Price and Joan Littlewood; London; 1960s.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A proposed flexible environment organizes changing activities and participant agency.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** CCA AP144.S2.D46, 1961–85 predominantly 1961–74; 275 drawings, 228 reprographic copies, 20 panels, film reel and textual records. [https://www.cca.qc.ca/en/archives/380477/cedric-price-fonds/396839/projects/399301/fun-palace-project](https://www.cca.qc.ca/en/archives/380477/cedric-price-fonds/396839/projects/399301/fun-palace-project)

## Operational

**NOT RETRIEVED — operational record targets:** Architectural drawings, program diagrams, correspondence, cybernetic committee records

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Plans include circulation, modular components, connections and network analysis; Joan Littlewood client, Gordon Pask consultant. [https://www.cca.qc.ca/en/archives/380477/cedric-price-fonds/396839/projects/399301/fun-palace-project](https://www.cca.qc.ca/en/archives/380477/cedric-price-fonds/396839/projects/399301/fun-palace-project)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish unbuilt scheme from realized components; locate funding, planning and institutional obstacles.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Proposals remained unexecuted; site alternatives and access restrictions on two records documented. [https://www.cca.qc.ca/en/archives/380477/cedric-price-fonds/396839/projects/399301/fun-palace-project](https://www.cca.qc.ca/en/archives/380477/cedric-price-fonds/396839/projects/399301/fun-palace-project)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Proposed sites, construction systems, theatre culture and financing.

**CHECKED — source account or excerpt (pass 3):** Disused London public land, planned dismantling after ten years, engineering and quantity-surveying participants. [https://www.cca.qc.ca/en/archives/380477/cedric-price-fonds/396839/projects/399301/fun-palace-project](https://www.cca.qc.ca/en/archives/380477/cedric-price-fonds/396839/projects/399301/fun-palace-project)

## Historical

**NOT RETRIEVED — chronological record targets:** Design revisions, Gordon Pask involvement and abandoned proposals.

**CHECKED — source account or excerpt (pass 3):** Main project and 1963 Camden pilot retained separately; 199 digitized items listed. [https://www.cca.qc.ca/en/archives/380477/cedric-price-fonds/396839/projects/399301/fun-palace-project](https://www.cca.qc.ca/en/archives/380477/cedric-price-fonds/396839/projects/399301/fun-palace-project)


---

# S204 — Generator project

## Public

**Coordinates:** Cedric Price and John and Julia Frazer; Florida; 1976–79.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Modular architectural components and computation are proposed to support reconfiguration.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** CCA fonds description names unbuilt Generator 1976–80 among more than 200 projects. [https://www.cca.qc.ca/en/archives/380477/cedric-price-fondsfa-ls-400490](https://www.cca.qc.ca/en/archives/380477/cedric-price-fondsfa-ls-400490)

## Operational

**NOT RETRIEVED — operational record targets:** Component layouts, computer program proposals, models and correspondence

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Archive includes preliminary drawings, studies, pamphlets for unbuilt works. [https://www.cca.qc.ca/en/archives/380477/cedric-price-fondsfa-ls-400490](https://www.cca.qc.ca/en/archives/380477/cedric-price-fondsfa-ls-400490)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish suggested autonomous rearrangements from actually implemented hardware and software.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Fonds-level description not Generator-specific cybernetic program or executed construction. [https://www.cca.qc.ca/en/archives/380477/cedric-price-fondsfa-ls-400490](https://www.cca.qc.ca/en/archives/380477/cedric-price-fondsfa-ls-400490)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** White Oak site, client support, structural modules and computing equipment.

**CHECKED — source account or excerpt (pass 3):** CCA collection of over 20,000 drawings/prints and 50 models across entire fonds. [https://www.cca.qc.ca/en/archives/380477/cedric-price-fondsfa-ls-400490](https://www.cca.qc.ca/en/archives/380477/cedric-price-fondsfa-ls-400490)

## Historical

**NOT RETRIEVED — chronological record targets:** 1976–79 designs and later architectural discussions.

**CHECKED — source account or excerpt (pass 3):** Project chronology differs from original register's 1976–79; exact file-level dates remain open. [https://www.cca.qc.ca/en/archives/380477/cedric-price-fondsfa-ls-400490](https://www.cca.qc.ca/en/archives/380477/cedric-price-fondsfa-ls-400490)


---

# S205 — An Evolutionary Architecture

## Public

**Coordinates:** John Frazer; Architectural Association; 1995.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Generative descriptions and computational processes become architectural instruments.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** CCA catalog for John Frazer, 1995, ISBN 1870890477, Themes 7, 127 pages. [https://www.cca.qc.ca/en/search/details/library/publication/32355124](https://www.cca.qc.ca/en/search/details/library/publication/32355124)

## Operational

**NOT RETRIEVED — operational record targets:** Book, evolutionary design models, code examples and prototypes

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Exhibition publication with illustrations and references pp.121–125, classified CAD and architectural design. [https://www.cca.qc.ca/en/search/details/library/publication/32355124](https://www.cca.qc.ca/en/search/details/library/publication/32355124)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate the role of designer selection, fitness measures and material feasibility.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog only; actual generative rules, hardware and exhibited program files not retrieved. [https://www.cca.qc.ca/en/search/details/library/publication/32355124](https://www.cca.qc.ca/en/search/details/library/publication/32355124)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** AA research, computer hardware, fabrication and educational practice.

**CHECKED — source account or excerpt (pass 3):** Architectural Association exhibition, 21 cm print book; CCA multiple copies. [https://www.cca.qc.ca/en/search/details/library/publication/32355124](https://www.cca.qc.ca/en/search/details/library/publication/32355124)

## Historical

**NOT RETRIEVED — chronological record targets:** Earlier Frazer experiments, 1995 publication and later projects.

**CHECKED — source account or excerpt (pass 3):** 1995 publication coincident with exhibition. [https://www.cca.qc.ca/en/search/details/library/publication/32355124](https://www.cca.qc.ca/en/search/details/library/publication/32355124)


---

# S206 — Autopoiesis and Cognition

## Public

**Coordinates:** Humberto Maturana and Francisco Varela; English edition 1980.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Living organization is described through processes that recursively constitute a system.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Maturana and Varela, Autopoiesis and Cognition: The Realization of the Living, 1980, xxx + 146 pages. [https://link.springer.com/book/10.1007/978-94-009-8947-4](https://link.springer.com/book/10.1007/978-94-009-8947-4)

## Operational

**NOT RETRIEVED — operational record targets:** Definition of autopoiesis, diagrams, biological examples and Spanish antecedents

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Bibliographic record identifies philosophy of biology/science; actual autopoietic formal definitions remain to be examined. [https://link.springer.com/book/10.1007/978-94-009-8947-4](https://link.springer.com/book/10.1007/978-94-009-8947-4)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish biological criteria from later metaphorical application to software or society.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog notes original Spanish publication, not full translation comparison or experimental evidence. [https://link.springer.com/book/10.1007/978-94-009-8947-4](https://link.springer.com/book/10.1007/978-94-009-8947-4)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Biological research, publication and disciplinary reception.

**CHECKED — source account or excerpt (pass 3):** D. Reidel Dordrecht hardcover, later Springer digital archive. [https://link.springer.com/book/10.1007/978-94-009-8947-4](https://link.springer.com/book/10.1007/978-94-009-8947-4)

## Historical

**NOT RETRIEVED — chronological record targets:** 1970s texts, 1980 collection and later critiques.

**CHECKED — source account or excerpt (pass 3):** April 30 1980 hardcover, 1991 softcover, 2012 ebook. [https://link.springer.com/book/10.1007/978-94-009-8947-4](https://link.springer.com/book/10.1007/978-94-009-8947-4)


---

# S207 — The Construction of Reality in the Child

## Public

**Coordinates:** Jean Piaget; 1937.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** A child's world is investigated through evolving perception, action and object permanence.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Routledge record gives 1954 English publication, 400 pp., Developmental Psychology vol. XX. [https://www.routledge.com/The-Construction-Of-Reality-In-The-Child-1st-Edition/Piaget-Jean/p/book/9780415846752](https://www.routledge.com/The-Construction-Of-Reality-In-The-Child-1st-Edition/Piaget-Jean/p/book/9780415846752)

## Operational

**NOT RETRIEVED — operational record targets:** Observation records, stages, tasks and French/translated editions

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Contents: object concept, displacements, causality, temporal field; description concerns sensorimotor intelligence in first two years. [https://www.routledge.com/The-Construction-Of-Reality-In-The-Child-1st-Edition/Piaget-Jean/p/book/9780415846752](https://www.routledge.com/The-Construction-Of-Reality-In-The-Child-1st-Edition/Piaget-Jean/p/book/9780415846752)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate sample limits, later infant research and differences between observation and theoretical stage.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Behavior descriptions alone insufficient according to publisher extract; specific child observation protocols not retrieved. [https://www.routledge.com/The-Construction-Of-Reality-In-The-Child-1st-Edition/Piaget-Jean/p/book/9780415846752](https://www.routledge.com/The-Construction-Of-Reality-In-The-Child-1st-Edition/Piaget-Jean/p/book/9780415846752)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Domestic observation, child participants, experimental materials and publication.

**CHECKED — source account or excerpt (pass 3):** English edition and developmental research context. [https://www.routledge.com/The-Construction-Of-Reality-In-The-Child-1st-Edition/Piaget-Jean/p/book/9780415846752](https://www.routledge.com/The-Construction-Of-Reality-In-The-Child-1st-Edition/Piaget-Jean/p/book/9780415846752)

## Historical

**NOT RETRIEVED — chronological record targets:** 1937 French edition, translation and subsequent developmental research.

**CHECKED — source account or excerpt (pass 3):** 1954 English edition distinct from 1937 French work in register. [https://www.routledge.com/The-Construction-Of-Reality-In-The-Child-1st-Edition/Piaget-Jean/p/book/9780415846752](https://www.routledge.com/The-Construction-Of-Reality-In-The-Child-1st-Edition/Piaget-Jean/p/book/9780415846752)


---

# S208 — The Ecological Approach to Visual Perception

## Public

**Coordinates:** James J. Gibson; 1979.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Perception is described in relation to environmental information and action possibilities.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Classic edition publisher record dates original 1979. [https://www.routledge.com/The-Ecological-Approach-to-Visual-Perception/%20%20%20%20%20%20Gibson/p/book/9781848725782](https://www.routledge.com/The-Ecological-Approach-to-Visual-Perception/%20%20%20%20%20%20Gibson/p/book/9781848725782)

## Operational

**NOT RETRIEVED — operational record targets:** Book, optic-flow diagrams, affordance passages and experimental references

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Contents cover ambient optic array, affordances, persisting layout, occluding edges, locomotion and depiction; whole-body moving observer emphasized. [https://www.routledge.com/The-Ecological-Approach-to-Visual-Perception/%20%20%20%20%20%20Gibson/p/book/9781848725782](https://www.routledge.com/The-Ecological-Approach-to-Visual-Perception/%20%20%20%20%20%20Gibson/p/book/9781848725782)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate disputed accounts of direct perception and difference between affordance and its detection.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Separate chapters on pictures and motion pictures; experimental apparatus and subject data not retrieved. [https://www.routledge.com/The-Ecological-Approach-to-Visual-Perception/%20%20%20%20%20%20Gibson/p/book/9781848725782](https://www.routledge.com/The-Ecological-Approach-to-Visual-Perception/%20%20%20%20%20%20Gibson/p/book/9781848725782)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Ecological experiments, observers, environmental surfaces and optics.

**CHECKED — source account or excerpt (pass 3):** Publisher edition with William Mace introduction; classic edition differs from original. [https://www.routledge.com/The-Ecological-Approach-to-Visual-Perception/%20%20%20%20%20%20Gibson/p/book/9781848725782](https://www.routledge.com/The-Ecological-Approach-to-Visual-Perception/%20%20%20%20%20%20Gibson/p/book/9781848725782)

## Historical

**NOT RETRIEVED — chronological record targets:** 1979 book, earlier research and later affordance literature.

**CHECKED — source account or excerpt (pass 3):** 1979 work and later reissue. [https://www.routledge.com/The-Ecological-Approach-to-Visual-Perception/%20%20%20%20%20%20Gibson/p/book/9781848725782](https://www.routledge.com/The-Ecological-Approach-to-Visual-Perception/%20%20%20%20%20%20Gibson/p/book/9781848725782)


---

# S209 — The Perception of the Visual World

## Public

**Coordinates:** James J. Gibson; 1950.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Changing visual perspectives are used to investigate environmental invariants.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Houghton Mifflin 1950, 235 pp., University of Michigan copy digitized 2009. [https://books.google.com/books/about/The_Perception_of_the_Visual_World.html?id=YfnaAAAAMAAJ](https://books.google.com/books/about/The_Perception_of_the_Visual_World.html?id=YfnaAAAAMAAJ)

## Operational

**NOT RETRIEVED — operational record targets:** Original book, texture-gradient illustrations, experiments and figures

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Visible contents include constant sizes and shapes p.163; index terms include retinal disparity, texture gradient and locomotion. [https://books.google.com/books/about/The_Perception_of_the_Visual_World.html?id=YfnaAAAAMAAJ](https://books.google.com/books/about/The_Perception_of_the_Visual_World.html?id=YfnaAAAAMAAJ)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare pictorial cues with actual locomotion and later ecological formulations.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Snippet-level inspection; no claims about experimental results inferred from index terms. [https://books.google.com/books/about/The_Perception_of_the_Visual_World.html?id=YfnaAAAAMAAJ](https://books.google.com/books/about/The_Perception_of_the_Visual_World.html?id=YfnaAAAAMAAJ)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Visual experiment equipment, terrain and human observers.

**CHECKED — source account or excerpt (pass 3):** Digitized print and restricted snippet access. [https://books.google.com/books/about/The_Perception_of_the_Visual_World.html?id=YfnaAAAAMAAJ](https://books.google.com/books/about/The_Perception_of_the_Visual_World.html?id=YfnaAAAAMAAJ)

## Historical

**NOT RETRIEVED — chronological record targets:** 1950 publication and 1979 ecological theory.

**CHECKED — source account or excerpt (pass 3):** 1950 book distinct from 1979 ecological formulation. [https://books.google.com/books/about/The_Perception_of_the_Visual_World.html?id=YfnaAAAAMAAJ](https://books.google.com/books/about/The_Perception_of_the_Visual_World.html?id=YfnaAAAAMAAJ)


---

# S210 — Mind and Nature, Chapter III

## Public

**Coordinates:** Gregory Bateson; 1979; Multiple Versions of the World.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Different descriptions become material for a second-order comparison.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Online transcription of Mind and Nature, Chapter III, Multiple Versions of the World. [https://zanotowane.pl/1134/8867/](https://zanotowane.pl/1134/8867/)

## Operational

**NOT RETRIEVED — operational record targets:** Binocular vision examples, chapter text, diagrams and cited biological cases

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Bateson compares binocular depth to other paired descriptions and then compares those comparisons; chapter describes about three years of experimental writing. [https://zanotowane.pl/1134/8867/](https://zanotowane.pl/1134/8867/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate boundaries of the depth analogy and differences among kinds of comparison.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Transcription has typographical defects and uncertain edition provenance; no actual binocular experiment was run here. [https://zanotowane.pl/1134/8867/](https://zanotowane.pl/1134/8867/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publication, biological observations and conceptual examples.

**CHECKED — source account or excerpt (pass 3):** Textual comparison of perception and scientific examples; printed edition pagination requires collation. [https://zanotowane.pl/1134/8867/](https://zanotowane.pl/1134/8867/)

## Historical

**NOT RETRIEVED — chronological record targets:** Earlier cybernetic work, 1979 chapter and later interpretations.

**CHECKED — source account or excerpt (pass 3):** 1979 work, later online transcription. [https://zanotowane.pl/1134/8867/](https://zanotowane.pl/1134/8867/)


---

# S211 — Logic: The Theory of Inquiry

## Public

**Coordinates:** John Dewey; 1938.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Inquiry is articulated as transformation of an indeterminate situation.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Dewey, Henry Holt 1938, 546 pp., preface identifies earlier related writings. [https://books.google.com/books/about/Logic_the_Theory_of_Inquiry.html?id=3m0aAAAAIAAJ](https://books.google.com/books/about/Logic_the_Theory_of_Inquiry.html?id=3m0aAAAAIAAJ)

**CHECKED — source account or excerpt (pass 3):** Collected Works vol.12 edited by Jo Ann Boydston, 824 pp., hardcover August 14 1986. [https://www.siupress.com/9780809312689/the-later-works-of-john-dewey-volume-12-1925-1953/](https://www.siupress.com/9780809312689/the-later-works-of-john-dewey-volume-12-1925-1953/)

## Operational

**NOT RETRIEVED — operational record targets:** Chapter on the pattern of inquiry, examples and passages on operations

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Visible contents place common sense/scientific inquiry at p.60 and reform of logic at p.81. [https://books.google.com/books/about/Logic_the_Theory_of_Inquiry.html?id=3m0aAAAAIAAJ](https://books.google.com/books/about/Logic_the_Theory_of_Inquiry.html?id=3m0aAAAAIAAJ)

**CHECKED — source account or excerpt (pass 3):** Publisher reproduces reviewers' emphasis on logical principles in scientific inquiry. [https://www.siupress.com/9780809312689/the-later-works-of-john-dewey-volume-12-1925-1953/](https://www.siupress.com/9780809312689/the-later-works-of-john-dewey-volume-12-1925-1953/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish claims about inquiry from actual experimental records; recover critical reception.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Snippet does not establish full account of controlled transformation; actual chapter text remains pending. [https://books.google.com/books/about/Logic_the_Theory_of_Inquiry.html?id=3m0aAAAAIAAJ](https://books.google.com/books/about/Logic_the_Theory_of_Inquiry.html?id=3m0aAAAAIAAJ)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Review quotations and later editorial compilation are not the 1938 text or direct observation of inquiry. [https://www.siupress.com/9780809312689/the-later-works-of-john-dewey-volume-12-1925-1953/](https://www.siupress.com/9780809312689/the-later-works-of-john-dewey-volume-12-1925-1953/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Academic publishing and pragmatist intellectual context.

**CHECKED — source account or excerpt (pass 3):** Digitized book record; original H. Holt print edition. [https://books.google.com/books/about/Logic_the_Theory_of_Inquiry.html?id=3m0aAAAAIAAJ](https://books.google.com/books/about/Logic_the_Theory_of_Inquiry.html?id=3m0aAAAAIAAJ)

**CHECKED — source account or excerpt (pass 3):** SIU Press hardback, paperback and ebook. [https://www.siupress.com/9780809312689/the-later-works-of-john-dewey-volume-12-1925-1953/](https://www.siupress.com/9780809312689/the-later-works-of-john-dewey-volume-12-1925-1953/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1938 publication, earlier pragmatist texts and later applications.

**CHECKED — source account or excerpt (pass 3):** 1938 work following earlier Studies and Essays in Experimental Logic. [https://books.google.com/books/about/Logic_the_Theory_of_Inquiry.html?id=3m0aAAAAIAAJ](https://books.google.com/books/about/Logic_the_Theory_of_Inquiry.html?id=3m0aAAAAIAAJ)

**CHECKED — source account or excerpt (pass 3):** 1986 collected edition; 2008 paperback and ebook. [https://www.siupress.com/9780809312689/the-later-works-of-john-dewey-volume-12-1925-1953/](https://www.siupress.com/9780809312689/the-later-works-of-john-dewey-volume-12-1925-1953/)


---

# S212 — Representing and Intervening

## Public

**Coordinates:** Ian Hacking; 1983.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Experimental manipulation is distinguished from theoretical representation.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Ian Hacking, Cambridge, October 20 1983, paperback 304 pages, DOI 10.1017/CBO9780511814563. [https://www.cambridge.org/core/books/representing-and-intervening/F6506B708BB5A8B6A5D884BDCF28E7B7](https://www.cambridge.org/core/books/representing-and-intervening/F6506B708BB5A8B6A5D884BDCF28E7B7)

## Operational

**NOT RETRIEVED — operational record targets:** Chapters on experiment, instruments, microscopy and entity realism

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Two parts distinguish representing and intervening around scientific realism. [https://www.cambridge.org/core/books/representing-and-intervening/F6506B708BB5A8B6A5D884BDCF28E7B7](https://www.cambridge.org/core/books/representing-and-intervening/F6506B708BB5A8B6A5D884BDCF28E7B7)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate cases where intervention supports existence claims and competing realist interpretations.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher description not a replication of particular experiments; original case protocols pending. [https://www.cambridge.org/core/books/representing-and-intervening/F6506B708BB5A8B6A5D884BDCF28E7B7](https://www.cambridge.org/core/books/representing-and-intervening/F6506B708BB5A8B6A5D884BDCF28E7B7)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Experimental laboratories, instrument construction and disciplinary practice.

**CHECKED — source account or excerpt (pass 3):** Institutional login/access notice, 2012 digital edition. [https://www.cambridge.org/core/books/representing-and-intervening/F6506B708BB5A8B6A5D884BDCF28E7B7](https://www.cambridge.org/core/books/representing-and-intervening/F6506B708BB5A8B6A5D884BDCF28E7B7)

## Historical

**NOT RETRIEVED — chronological record targets:** 1983 book, earlier work and subsequent debates.

**CHECKED — source account or excerpt (pass 3):** 1983 print and 2012 digital version. [https://www.cambridge.org/core/books/representing-and-intervening/F6506B708BB5A8B6A5D884BDCF28E7B7](https://www.cambridge.org/core/books/representing-and-intervening/F6506B708BB5A8B6A5D884BDCF28E7B7)


---

# S213 — Toward a History of Epistemic Things

## Public

**Coordinates:** Hans-Jörg Rheinberger; 1997.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Experimental systems stabilize technical objects and produce new research objects.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Wellcome catalog, Stanford University Press 1997, x + 325 pp., Writing Science series. [https://wellcomecollection.org/works/vw5m57rs](https://wellcomecollection.org/works/vw5m57rs)

## Operational

**NOT RETRIEVED — operational record targets:** Protein synthesis case records cited in book, diagrams and chapters

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Subject record specifies test-tube protein biosynthesis, research methods and molecular-biology history. [https://wellcomecollection.org/works/vw5m57rs](https://wellcomecollection.org/works/vw5m57rs)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate chronology, unresolved experimental phenomena and the gap between archival record and conceptual reconstruction.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog only; original laboratory notebooks and epistemic/technical-object distinction not directly inspected. [https://wellcomecollection.org/works/vw5m57rs](https://wellcomecollection.org/works/vw5m57rs)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Biochemical laboratories, preparations, instruments and institutional history.

**CHECKED — source account or excerpt (pass 3):** Open shelves ABB.AM; donor CMB, 24 cm illustrated book. [https://wellcomecollection.org/works/vw5m57rs](https://wellcomecollection.org/works/vw5m57rs)

## Historical

**NOT RETRIEVED — chronological record targets:** Historical experimental series, 1997 book and later methodological work.

**CHECKED — source account or excerpt (pass 3):** 1997 publication; archive holding record. [https://wellcomecollection.org/works/vw5m57rs](https://wellcomecollection.org/works/vw5m57rs)


---

# S214 — The Body Multiple

## Public

**Coordinates:** Annemarie Mol; 2002.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Atherosclerosis is enacted through different clinical and laboratory practices.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Duke Press lists January 2003, 216 pages, four photographs, DOI 10.1215/9780822384151. [https://www.dukeupress.edu/the-body-multiple](https://www.dukeupress.edu/the-body-multiple)

## Operational

**NOT RETRIEVED — operational record targets:** Ethnographic episodes, pathology/clinical procedures and coordination examples

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Dutch university hospital diagnosis/treatment; forms, files, images, conferences and conversations coordinate multiple versions of atherosclerosis. [https://www.dukeupress.edu/the-body-multiple](https://www.dukeupress.edu/the-body-multiple)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Preserve differences between diagnostic practices without assuming a single reconciled object; locate consent/access limits.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher explicitly distinguishes multiplicity from fragmentation; field transcripts not retrieved. Publication listing differs from 2002 date inherited in register. [https://www.dukeupress.edu/the-body-multiple](https://www.dukeupress.edu/the-body-multiple)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Hospital departments, patients, clinical devices and records.

**CHECKED — source account or excerpt (pass 3):** Hospital disciplines and material apparatus; 2004 Ludwig Fleck Award. [https://www.dukeupress.edu/the-body-multiple](https://www.dukeupress.edu/the-body-multiple)

## Historical

**NOT RETRIEVED — chronological record targets:** Fieldwork context, 2002 book and subsequent methodological discussion.

**CHECKED — source account or excerpt (pass 3):** Publisher's 2003 listing, earlier copyright/edition date requires collation. [https://www.dukeupress.edu/the-body-multiple](https://www.dukeupress.edu/the-body-multiple)


---

# S215 — Circulating Reference

## Public

**Coordinates:** Bruno Latour; Pandora's Hope; 1999.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Soil, field observations, diagrams and inscriptions become successive transformations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Harvard University Press, June 30 1999, 324 pp.; Circulating Reference begins p.24. [https://books.google.com/books/about/Pandora_s_Hope.html?id=pHf0AwAACAAJ](https://books.google.com/books/about/Pandora_s_Hope.html?id=pHf0AwAACAAJ)

## Operational

**NOT RETRIEVED — operational record targets:** Boa Vista fieldwork account, pedocomparator, maps, photographs and samples

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Publisher description identifies Amazon soil-analysis case and transformations from material event to scientific knowledge. [https://books.google.com/books/about/Pandora_s_Hope.html?id=pHf0AwAACAAJ](https://books.google.com/books/about/Pandora_s_Hope.html?id=pHf0AwAACAAJ)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Trace what is lost/gained at each transformation; locate unrepresented field labor and disagreement.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Chapter's full sequence of samples, diagrams and inscriptions not inspected in this catalog; field records missing. [https://books.google.com/books/about/Pandora_s_Hope.html?id=pHf0AwAACAAJ](https://books.google.com/books/about/Pandora_s_Hope.html?id=pHf0AwAACAAJ)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Amazonian field site, scientific team, sampling instruments and publication.

**CHECKED — source account or excerpt (pass 3):** Book and case description, not field specimens. [https://books.google.com/books/about/Pandora_s_Hope.html?id=pHf0AwAACAAJ](https://books.google.com/books/about/Pandora_s_Hope.html?id=pHf0AwAACAAJ)

## Historical

**NOT RETRIEVED — chronological record targets:** Fieldwork record, 1999 chapter and related laboratory studies.

**CHECKED — source account or excerpt (pass 3):** 1999 publication; chapter boundary distinguished from whole book. [https://books.google.com/books/about/Pandora_s_Hope.html?id=pHf0AwAACAAJ](https://books.google.com/books/about/Pandora_s_Hope.html?id=pHf0AwAACAAJ)


---

# S216 — Of the Mode of Existence of the Work to-be-made

## Public

**Coordinates:** Étienne Souriau; 1956.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** An unfinished work is discussed as posing demands on its maker.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Souriau chapter Of the Mode of Existence of the Work to-be-made, pp.219–240 in English collected volume 2015. [https://www.jstor.org/stable/10.5749/j.ctt1b9x2qq.8](https://www.jstor.org/stable/10.5749/j.ctt1b9x2qq.8)

## Operational

**NOT RETRIEVED — operational record targets:** Original essay, translation, examples of unfinished creation and terminology

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Chapter opening presents ideas for discussion and testing rather than unilateral affirmation. [https://www.jstor.org/stable/10.5749/j.ctt1b9x2qq.8](https://www.jstor.org/stable/10.5749/j.ctt1b9x2qq.8)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare translations of instauration and distinguish philosophical examples from recorded production.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Partial opening and metadata only; original 1956 lecture and full argument not retrieved. [https://www.jstor.org/stable/10.5749/j.ctt1b9x2qq.8](https://www.jstor.org/stable/10.5749/j.ctt1b9x2qq.8)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Philosophical publishing, artistic practices and translation.

**CHECKED — source account or excerpt (pass 3):** Univocal/Minnesota Press, translation by Beranek and Howles. [https://www.jstor.org/stable/10.5749/j.ctt1b9x2qq.8](https://www.jstor.org/stable/10.5749/j.ctt1b9x2qq.8)

## Historical

**NOT RETRIEVED — chronological record targets:** 1956 essay and later collected editions.

**CHECKED — source account or excerpt (pass 3):** 1956 lecture in 2015 English compilation. [https://www.jstor.org/stable/10.5749/j.ctt1b9x2qq.8](https://www.jstor.org/stable/10.5749/j.ctt1b9x2qq.8)


---

# S217 — The Possible and the Real

## Public

**Coordinates:** Henri Bergson; 1930.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** The priority of pre-existing possibility is challenged in accounts of creation.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** 37-minute A Theory Reader episode identifies chapter III of Creative Mind, Andison translation 1949. [https://podcasts.apple.com/gb/podcast/henri-bergson-the-possible-and-the-real-1930/id1646173892?i=1000580143864](https://podcasts.apple.com/gb/podcast/henri-bergson-the-possible-and-the-real-1930/id1646173892?i=1000580143864)

## Operational

**NOT RETRIEVED — operational record targets:** Essay, editions, musical/artistic examples and translations

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Episode description dates earlier modified Oxford lecture September 24 1920, Swedish publication 1930 and French collection 1934. [https://podcasts.apple.com/gb/podcast/henri-bergson-the-possible-and-the-real-1930/id1646173892?i=1000580143864](https://podcasts.apple.com/gb/podcast/henri-bergson-the-possible-and-the-real-1930/id1646173892?i=1000580143864)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate differences between metaphysical possibility and predictable alternatives in a formal system.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Podcast metadata only; no listening or full reading conducted, chronology requires bibliographic confirmation. [https://podcasts.apple.com/gb/podcast/henri-bergson-the-possible-and-the-real-1930/id1646173892?i=1000580143864](https://podcasts.apple.com/gb/podcast/henri-bergson-the-possible-and-the-real-1930/id1646173892?i=1000580143864)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Lecture/publication context, French and translated editions.

**CHECKED — source account or excerpt (pass 3):** Audio reading, translated text and platform dependency. [https://podcasts.apple.com/gb/podcast/henri-bergson-the-possible-and-the-real-1930/id1646173892?i=1000580143864](https://podcasts.apple.com/gb/podcast/henri-bergson-the-possible-and-the-real-1930/id1646173892?i=1000580143864)

## Historical

**NOT RETRIEVED — chronological record targets:** 1930 text, 1934 collection and later reception.

**CHECKED — source account or excerpt (pass 3):** 1920 lecture, 1930 publication, 1934 collection, 1949 translation, later podcast. [https://podcasts.apple.com/gb/podcast/henri-bergson-the-possible-and-the-real-1930/id1646173892?i=1000580143864](https://podcasts.apple.com/gb/podcast/henri-bergson-the-possible-and-the-real-1930/id1646173892?i=1000580143864)


---

# S218 — The Birth of Physics

## Public

**Coordinates:** Michel Serres; 1977.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Lucretian deviation and fluid dynamics are read together.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Stanford publication record for Michel Serres, Clinamen Press 2000. [https://dlcl.stanford.edu/publications/birth-physics](https://dlcl.stanford.edu/publications/birth-physics)

## Operational

**NOT RETRIEVED — operational record targets:** French text, diagrams, passages on clinamen and Lucretius citations

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Book examines Lucretius and ancient fluid/turbulence model, relating it to later chaos and complexity. [https://dlcl.stanford.edu/publications/birth-physics](https://dlcl.stanford.edu/publications/birth-physics)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish historical reconstruction, philosophical analogy and modern physical claims.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher summary is not a verification of ancient physics or direct reading of French original. [https://dlcl.stanford.edu/publications/birth-physics](https://dlcl.stanford.edu/publications/birth-physics)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Classical textual editions, mathematical references and publication.

**CHECKED — source account or excerpt (pass 3):** Translated edition and philosophical publication context. [https://dlcl.stanford.edu/publications/birth-physics](https://dlcl.stanford.edu/publications/birth-physics)

## Historical

**NOT RETRIEVED — chronological record targets:** 1977 book, translation history and criticism.

**CHECKED — source account or excerpt (pass 3):** 2000 English edition of 1977 French work. [https://dlcl.stanford.edu/publications/birth-physics](https://dlcl.stanford.edu/publications/birth-physics)


---

# S219 — The Fold: Leibniz and the Baroque

## Public

**Coordinates:** Gilles Deleuze; 1988.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Folds organize a philosophical account of matter, perception and multiplicity.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Minnesota Press The Fold: Leibniz and the Baroque, ISBN 9780816616015, 192 pp., December 18 1992. [https://www.upress.umn.edu/9780816616015/the-fold/](https://www.upress.umn.edu/9780816616015/the-fold/)

## Operational

**NOT RETRIEVED — operational record targets:** French edition, architectural figures, Leibniz passages and translation

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Bibliographic identification of English translation; specific fold operations and diagrams remain retrieval targets. [https://www.upress.umn.edu/9780816616015/the-fold/](https://www.upress.umn.edu/9780816616015/the-fold/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate differences between mathematical, material and philosophical senses of folding.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog only, not evidence of the interpretation or experimental application of the fold. [https://www.upress.umn.edu/9780816616015/the-fold/](https://www.upress.umn.edu/9780816616015/the-fold/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publication, illustration sources and translation.

**CHECKED — source account or excerpt (pass 3):** Paperback, 6 by 9 inches. [https://www.upress.umn.edu/9780816616015/the-fold/](https://www.upress.umn.edu/9780816616015/the-fold/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1988 original, 1993 English edition and reception.

**CHECKED — source account or excerpt (pass 3):** 1992 English edition of 1988 French work. [https://www.upress.umn.edu/9780816616015/the-fold/](https://www.upress.umn.edu/9780816616015/the-fold/)


---

# S220 — Cinema 2: The Time-Image

## Public

**Coordinates:** Gilles Deleuze; 1985; Godard and BETWEEN.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** The interval between images becomes an object of philosophical attention.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Minnesota Press Cinema 2, August 1 1989, 362 pp., ISBN 9780816616770. [https://www.upress.umn.edu/9780816616770/cinema-2/](https://www.upress.umn.edu/9780816616770/cinema-2/)

## Operational

**NOT RETRIEVED — operational record targets:** French/English editions, Godard examples, referenced film sequences

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Publisher describes postwar shifts toward fragments and images organized by time; names Godard, Resnais, Rossellini and others. [https://www.upress.umn.edu/9780816616770/cinema-2/](https://www.upress.umn.edu/9780816616770/cinema-2/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare cited sequences with actual cuts; distinguish Deleuze's terms from later extensions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Specific method-of-BETWEEN passage not retrieved through catalog; film examples not screened here. [https://www.upress.umn.edu/9780816616770/cinema-2/](https://www.upress.umn.edu/9780816616770/cinema-2/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Film availability, subtitle/print editions and philosophical publication.

**CHECKED — source account or excerpt (pass 3):** English print edition, postwar European cinematic cases. [https://www.upress.umn.edu/9780816616770/cinema-2/](https://www.upress.umn.edu/9780816616770/cinema-2/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1985 original, 1989 English edition and Cinema 1 relation.

**CHECKED — source account or excerpt (pass 3):** 1985 French work, 1989 English edition. [https://www.upress.umn.edu/9780816616770/cinema-2/](https://www.upress.umn.edu/9780816616770/cinema-2/)


---

# S221 — A Deleuzian Cineosis

## Public

**Coordinates:** David Deamer; 2011.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** A cinematic semiotics is developed through Peirce, Bergson and Deleuze.

**Source leads (not all inspected):** [https://doi.org/10.3366/dls.2011.0026](https://doi.org/10.3366/dls.2011.0026)

**CHECKED — source account (pass 2):** David Deamer, Deleuze Studies 5.3 (2011), pp. 358–382. The hosted author extract's first page was inspected visually. [https://doi.org/10.3366/dls.2011.0026](https://doi.org/10.3366/dls.2011.0026)

## Operational

**NOT RETRIEVED — operational record targets:** Article, sign taxonomy, examples and 2016 book

**CHECKED — source account (pass 2):** The abstract links the movement-image taxonomy to Bergson and Peirce, then proposes nine aspects of three passive syntheses of time as the genesis of nine time-image signs. [https://doi.org/10.3366/dls.2011.0026](https://doi.org/10.3366/dls.2011.0026)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate category overlap, changed labels and differences between article and later exposition.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The opening explicitly acknowledges that imposing an underlying structure on Deleuze's taxonomy may be controversial. The full argument and its film examples remain to be checked against the journal edition. [https://doi.org/10.3366/dls.2011.0026](https://doi.org/10.3366/dls.2011.0026)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Journal access, film references and scholarly classification.

**CHECKED — source account (pass 2):** Edinburgh University Press, copyright 2011; Manchester Metropolitan University affiliation on the article. [https://doi.org/10.3366/dls.2011.0026](https://doi.org/10.3366/dls.2011.0026)

## Historical

**NOT RETRIEVED — chronological record targets:** 2011 article and Deleuze's Cinema Books (2016).

**CHECKED — source account (pass 2):** Difference and Repetition and the two Cinema volumes are separately invoked; record their editions before aligning categories. [https://doi.org/10.3366/dls.2011.0026](https://doi.org/10.3366/dls.2011.0026)


---

# S222 — The Nature of Computer Games: Play as Semiosis

## Public

**Coordinates:** David Myers; 2003.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Play is investigated through semiotic processes.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** David Myers, Play as Semiosis, 2003, Digital Formations 16, xiv + 202 pp., seven figures. [https://www.peterlang.com/document/1096637](https://www.peterlang.com/document/1096637)

## Operational

**NOT RETRIEVED — operational record targets:** Book, game examples and analytical vocabulary

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Publisher describes gameplay, rather than game text, as a self-reflexive semiotic process. [https://www.peterlang.com/document/1096637](https://www.peterlang.com/document/1096637)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate claims grounded in particular games versus broader generalization; compare later Myers writings.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Author's opposition to preexisting social-context accounts requires full-text comparison; empirical cases not inspected. [https://www.peterlang.com/document/1096637](https://www.peterlang.com/document/1096637)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Game access, historical platform versions and publication.

**CHECKED — source account or excerpt (pass 3):** Peter Lang multinational publication; Loyola author affiliation. [https://www.peterlang.com/document/1096637](https://www.peterlang.com/document/1096637)

## Historical

**NOT RETRIEVED — chronological record targets:** 2003 book, later research and semiotic game studies.

**CHECKED — source account or excerpt (pass 3):** 2003 first edition. [https://www.peterlang.com/document/1096637](https://www.peterlang.com/document/1096637)


---

# S223 — Gaming: Essays on Algorithmic Culture

## Public

**Coordinates:** Alexander R. Galloway; 2006.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Machine and operator actions provide categories for game analysis.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Alexander Galloway, Gaming, May 27 2006, 160 pp., Electronic Mediations. [https://www.upress.umn.edu/9780816648511/gaming/](https://www.upress.umn.edu/9780816648511/gaming/)

## Operational

**NOT RETRIEVED — operational record targets:** Opening essay, action taxonomy, cited games and code/visual examples

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Five chapters use examples from more than fifty games; action classification includes crashes, lag, cheats and hacks. [https://www.upress.umn.edu/9780816648511/gaming/](https://www.upress.umn.edu/9780816648511/gaming/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate ambiguities between diegetic/non-diegetic actions and categories in hybrid systems.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher frames games as actions; full taxonomy and individual examples remain uninspected. [https://www.upress.umn.edu/9780816648511/gaming/](https://www.upress.umn.edu/9780816648511/gaming/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Console/computer access, game versions and publication.

**CHECKED — source account or excerpt (pass 3):** NYU author affiliation, software and network cases, paperback/ebook. [https://www.upress.umn.edu/9780816648511/gaming/](https://www.upress.umn.edu/9780816648511/gaming/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2006 book, earlier essays and later reception.

**CHECKED — source account or excerpt (pass 3):** 2006 publication. [https://www.upress.umn.edu/9780816648511/gaming/](https://www.upress.umn.edu/9780816648511/gaming/)


---

# S224 — Defining Game Mechanics

## Public

**Coordinates:** Miguel Sicart; Game Studies; 2008.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Mechanics are described through agents, methods and game state.

**Source leads (not all inspected):** [https://gamestudies.org/0802/articles/sicart/](https://gamestudies.org/0802/articles/sicart/)

**CHECKED — source account (pass 2):** Miguel Sicart, Game Studies 8(2), December 2008, ISSN 1604-7982. [https://www.gamestudies.org/0802/articles/sicart/](https://www.gamestudies.org/0802/articles/sicart/)

## Operational

**NOT RETRIEVED — operational record targets:** Article, game examples, definitions and references

**CHECKED — source account (pass 2):** Mechanics are defined as methods used by agents to interact with game state; object-oriented programming supplies a conceptual vocabulary. Examples include Rez and Every Extend Extra. [https://www.gamestudies.org/0802/articles/sicart/](https://www.gamestudies.org/0802/articles/sicart/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate distinction between mechanic and rule, and between available and actually invoked methods.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The definition does not require a particular programming paradigm; rules and mechanics remain contested terms. The article distinguishes normative rules from performed mechanics. [https://www.gamestudies.org/0802/articles/sicart/](https://www.gamestudies.org/0802/articles/sicart/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Game versions, journal access and design terminology.

**CHECKED — source account (pass 2):** Open web journal; examples depend on game implementations, which were not executed here. [https://www.gamestudies.org/0802/articles/sicart/](https://www.gamestudies.org/0802/articles/sicart/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2008 publication and later mechanics research.

**CHECKED — source account (pass 2):** Article's references and cited game editions provide distinct chronological leads. [https://www.gamestudies.org/0802/articles/sicart/](https://www.gamestudies.org/0802/articles/sicart/)


---

# S225 — Virtuality and Depiction in Video Game Representation

## Public

**Coordinates:** Rune Klevjer; 2017/2019 publication record.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Virtual environments and interactive depiction are treated as distinct categories.

**Source leads (not all inspected):** [https://doi.org/10.1177/1555412017727688](https://doi.org/10.1177/1555412017727688)

**CHECKED — source account (pass 2):** Rune Klevjer, Games and Culture, first published online October 30, 2017; volume 14, issues 7–8. [https://journals.sagepub.com/doi/10.1177/1555412017727688](https://journals.sagepub.com/doi/10.1177/1555412017727688)

## Operational

**NOT RETRIEVED — operational record targets:** Article, examples, online-first versus issue dates and cited theory

**CHECKED — source account (pass 2):** The publisher abstract distinguishes virtuality and depiction, addressing Walton and Husserl, physical models and virtual things. [https://journals.sagepub.com/doi/10.1177/1555412017727688](https://journals.sagepub.com/doi/10.1177/1555412017727688)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate border cases and distinguish conceptual claim from measured user experience.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Only the abstract and metadata were available. Claims about their incompatibility require inspection of the complete argument and its examples. [https://journals.sagepub.com/doi/10.1177/1555412017727688](https://journals.sagepub.com/doi/10.1177/1555412017727688)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Journal access, game examples and terminology.

**CHECKED — source account (pass 2):** SAGE journal access restrictions; no full-text acquisition in this pass. [https://journals.sagepub.com/doi/10.1177/1555412017727688](https://journals.sagepub.com/doi/10.1177/1555412017727688)

## Historical

**NOT RETRIEVED — chronological record targets:** Online publication, issue publication and later discussion.

**CHECKED — source account (pass 2):** Publication online precedes volume assignment; retain both dates. [https://journals.sagepub.com/doi/10.1177/1555412017727688](https://journals.sagepub.com/doi/10.1177/1555412017727688)


---

# S226 — Film Live: An Excursion into Machinima

## Public

**Coordinates:** Michael Nitsche; 2005.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Linear video, recorded event-worlds and live performance are differentiated.

**Source leads (not all inspected):** [https://homes.lmc.gatech.edu/~nitsche/download/Nitsche_machinima_DRAFT4.pdf](https://homes.lmc.gatech.edu/~nitsche/download/Nitsche_machinima_DRAFT4.pdf)

**CHECKED — source account (pass 2):** Michael Nitsche, Film Live: An Excursion into Machinima, in Developing Interactive Narrative Content, ed. Brunhild Bushoff, High Text, 2005, pp. 210–243; author-hosted draft first page visually inspected. [https://homes.lmc.gatech.edu/~nitsche/download/Nitsche_machinima_DRAFT4.pdf](https://homes.lmc.gatech.edu/~nitsche/download/Nitsche_machinima_DRAFT4.pdf)

## Operational

**NOT RETRIEVED — operational record targets:** Draft/article, Doom demo examples, event recordings and replay formats

**CHECKED — source account (pass 2):** Three modes are distinguished: linear video, a replayable event-world, and live performance. Game engines provide virtual staging, lighting, camera and actors. [https://homes.lmc.gatech.edu/~nitsche/download/Nitsche_machinima_DRAFT4.pdf](https://homes.lmc.gatech.edu/~nitsche/download/Nitsche_machinima_DRAFT4.pdf)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate distinctions between recorded input, game state and captured pixels; compare draft with final version.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Author identifies actor control and animation limitations alongside expressive strengths; event recording and video recording are not interchangeable. Historical licensing discussion is not a current rights determination. [https://homes.lmc.gatech.edu/~nitsche/download/Nitsche_machinima_DRAFT4.pdf](https://homes.lmc.gatech.edu/~nitsche/download/Nitsche_machinima_DRAFT4.pdf)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Game engines, virtual cameras, recorded demos and publication.

**CHECKED — source account (pass 2):** Engine availability, recordings and virtual performance instruments condition the practice. [https://homes.lmc.gatech.edu/~nitsche/download/Nitsche_machinima_DRAFT4.pdf](https://homes.lmc.gatech.edu/~nitsche/download/Nitsche_machinima_DRAFT4.pdf)

## Historical

**NOT RETRIEVED — chronological record targets:** Machinima practice, 2005 paper and later game-space research.

**CHECKED — source account (pass 2):** The paper discusses 1993 Doom event logging and demoscene antecedents; the draft should be collated with the published chapter. [https://homes.lmc.gatech.edu/~nitsche/download/Nitsche_machinima_DRAFT4.pdf](https://homes.lmc.gatech.edu/~nitsche/download/Nitsche_machinima_DRAFT4.pdf)


---

# S227 — Simulation versus Narrative

## Public

**Coordinates:** Gonzalo Frasca; 2003.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Simulation is distinguished from sequences of represented signs.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Author draft labeled complete and in press, Routledge 2003; pages 1–2 inspected as rendered pages. [https://www.cs.oswego.edu/~alex/teaching/csc430/readings/VGT_final.pdf](https://www.cs.oswego.edu/~alex/teaching/csc430/readings/VGT_final.pdf)

## Operational

**NOT RETRIEVED — operational record targets:** Chapter, examples, definitions and surrounding anthology

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Frasca distinguishes simulation's mechanics and rhetorical possibilities from narrative; recognizes toys and I Ching as non-electronic simulations, cites Aarseth's cybertexts. [https://www.cs.oswego.edu/~alex/teaching/csc430/readings/VGT_final.pdf](https://www.cs.oswego.edu/~alex/teaching/csc430/readings/VGT_final.pdf)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate cases where narrative and simulation overlap rather than exclude one another.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Frasca explicitly regards formalism as limited and a first step, rejects caricature of ludologists as denying story elements; draft not final pagination. [https://www.cs.oswego.edu/~alex/teaching/csc430/readings/VGT_final.pdf](https://www.cs.oswego.edu/~alex/teaching/csc430/readings/VGT_final.pdf)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Game access, book publication and ludology debates.

**CHECKED — source account or excerpt (pass 3):** University-hosted teaching copy; early Game Studies conferences and journal in 2001 cited. [https://www.cs.oswego.edu/~alex/teaching/csc430/readings/VGT_final.pdf](https://www.cs.oswego.edu/~alex/teaching/csc430/readings/VGT_final.pdf)

## Historical

**NOT RETRIEVED — chronological record targets:** 2003 chapter, earlier Frasca writing and responses.

**CHECKED — source account or excerpt (pass 3):** 2003 draft reflecting debates of 1999–2003. [https://www.cs.oswego.edu/~alex/teaching/csc430/readings/VGT_final.pdf](https://www.cs.oswego.edu/~alex/teaching/csc430/readings/VGT_final.pdf)


---

# S228 — Cybertext: Perspectives on Ergodic Literature

## Public

**Coordinates:** Espen Aarseth; 1997.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Traversal and textual machinery are considered in the constitution of texts.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Aarseth, Cybertext, September 11 1997, 216 pp., 21 monochrome illustrations. [https://www.press.jhu.edu/books/title/1398/cybertext](https://www.press.jhu.edu/books/title/1398/cybertext)

## Operational

**NOT RETRIEVED — operational record targets:** Book, typology, texton/scripton examples and analyzed works

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Publisher connects computer-generated text, games, MUDs, I Ching and calligrams via actions needed to generate a sequence. [https://www.press.jhu.edu/books/title/1398/cybertext](https://www.press.jhu.edu/books/title/1398/cybertext)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate differences between reader interpretation and nontrivial traversal, plus contested classifications.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Ergodic account explicitly resists electronic exceptionalism; actual taxonomy and traversal examples pending. [https://www.press.jhu.edu/books/title/1398/cybertext](https://www.press.jhu.edu/books/title/1398/cybertext)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Access to early electronic literature, software and print editions.

**CHECKED — source account or excerpt (pass 3):** Paper and electronic textual apparatuses; Johns Hopkins Press. [https://www.press.jhu.edu/books/title/1398/cybertext](https://www.press.jhu.edu/books/title/1398/cybertext)

## Historical

**NOT RETRIEVED — chronological record targets:** 1997 book and subsequent cybertext/game studies.

**CHECKED — source account or excerpt (pass 3):** 1997 edition. [https://www.press.jhu.edu/books/title/1398/cybertext](https://www.press.jhu.edu/books/title/1398/cybertext)


---

# S229 — Intermedia

## Public

**Coordinates:** Dick Higgins; 1965–66.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Works between established categories are considered against medium-specific divisions.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Dick Higgins, 1965 essay, first printed in Something Else Newsletter 1(1), 1966; site also includes his 1981 retrospective. [https://www.artesonoro.net/artesonoroglobal/intermedia.html](https://www.artesonoro.net/artesonoroglobal/intermedia.html)

## Operational

**NOT RETRIEVED — operational record targets:** Essay versions, Something Else Press publication and named works

**CHECKED — source account (pass 2):** Discusses mixed media versus works whose media are conceptually fused. Stacked Deck (1958) provides a concrete performance example involving colored light signals and audience reactions. [https://www.artesonoro.net/artesonoroglobal/intermedia.html](https://www.artesonoro.net/artesonoroglobal/intermedia.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Verify composition/publication dates; preserve distinctions between mixed media and intermedia.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Retrospective rejects intermedia as a guarantee of aesthetic worth and acknowledges that once-unfamiliar forms may become conventional media. [https://www.artesonoro.net/artesonoroglobal/intermedia.html](https://www.artesonoro.net/artesonoroglobal/intermedia.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Fluxus network, small press, performances and art institutions.

**CHECKED — source account (pass 2):** Higgins recalls approximately 10,000 freely distributed copies and multiple reprintings; these are his recollections, not audited circulation figures. [https://www.artesonoro.net/artesonoroglobal/intermedia.html](https://www.artesonoro.net/artesonoroglobal/intermedia.html)

## Historical

**NOT RETRIEVED — chronological record targets:** 1965 text, 1966 publication and later diagram/essay versions.

**CHECKED — source account (pass 2):** The 1965 writing, 1966 publication and 1981 afterword are separate historical layers. [https://www.artesonoro.net/artesonoroglobal/intermedia.html](https://www.artesonoro.net/artesonoroglobal/intermedia.html)


---

# S230 — Hybrid Energy: Les Liaisons Dangereuses

## Public

**Coordinates:** Marshall McLuhan; Understanding Media ch. 5; 1964.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Encounters between media are proposed to reveal properties and produce forms.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Online transcription of Understanding Media, chapter 5, Hybrid Energy, printed p.49 marker. [https://www.hannemyr.com/links_mcluhan/um.html](https://www.hannemyr.com/links_mcluhan/um.html)

## Operational

**NOT RETRIEVED — operational record targets:** Chapter, specific examples and editions

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** McLuhan uses crossings of film, radio and recordings as examples; invokes Donald McWhinnie on conflict among media. [https://www.hannemyr.com/links_mcluhan/um.html](https://www.hannemyr.com/links_mcluhan/um.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate historical evidence versus aphoristic analogy; compare rival accounts of media convergence.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Text transcription not original facsimile; analogy to fission/fusion is rhetorical, not measured energy. [https://www.hannemyr.com/links_mcluhan/um.html](https://www.hannemyr.com/links_mcluhan/um.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publishing, broadcasting and technological examples.

**CHECKED — source account or excerpt (pass 3):** Online reproduction, 1964 publication context. [https://www.hannemyr.com/links_mcluhan/um.html](https://www.hannemyr.com/links_mcluhan/um.html)

## Historical

**NOT RETRIEVED — chronological record targets:** 1964 book and subsequent reception.

**CHECKED — source account or excerpt (pass 3):** Chapter-level textual evidence, edition provenance open. [https://www.hannemyr.com/links_mcluhan/um.html](https://www.hannemyr.com/links_mcluhan/um.html)


---

# S231 — Ways of Worldmaking

## Public

**Coordinates:** Nelson Goodman; 1978; ch. 1.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** World versions are made through composition, weighting, ordering and other operations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Open Library identifies Nelson Goodman, Ways of Worldmaking, Hackett, 1978. [https://openlibrary.org/books/OL4743089M/Ways_of_worldmaking](https://openlibrary.org/books/OL4743089M/Ways_of_worldmaking)

## Operational

**NOT RETRIEVED — operational record targets:** Chapter text, examples, symbol-system references and editions

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Book record confirms named work; exact first-chapter operations still to retrieve. [https://openlibrary.org/books/OL4743089M/Ways_of_worldmaking](https://openlibrary.org/books/OL4743089M/Ways_of_worldmaking)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate criteria of rightness and disagreements over realism versus construction.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog only; no textual claims about the five operations established by this record. [https://openlibrary.org/books/OL4743089M/Ways_of_worldmaking](https://openlibrary.org/books/OL4743089M/Ways_of_worldmaking)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Philosophical publication and artistic/scientific examples.

**CHECKED — source account or excerpt (pass 3):** Internet Archive/Open Library catalog and original print publisher. [https://openlibrary.org/books/OL4743089M/Ways_of_worldmaking](https://openlibrary.org/books/OL4743089M/Ways_of_worldmaking)

## Historical

**NOT RETRIEVED — chronological record targets:** 1978 book, earlier Languages of Art and subsequent critiques.

**CHECKED — source account or excerpt (pass 3):** 1978 edition. [https://openlibrary.org/books/OL4743089M/Ways_of_worldmaking](https://openlibrary.org/books/OL4743089M/Ways_of_worldmaking)


---

# S232 — Deep Time of the Media

## Public

**Coordinates:** Siegfried Zielinski; English edition 2006.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Discontinuous technical histories and neglected experiments are excavated.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Zielinski, Deep Time of the Media, Gloria Custance translation, January 6 2006, 390 pp., 86 illustrations. [https://mitpress.mit.edu/9780262240499/deep-time-of-the-media/](https://mitpress.mit.edu/9780262240499/deep-time-of-the-media/)

## Operational

**NOT RETRIEVED — operational record targets:** German/English editions, case chapters and cited artifacts

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Publisher identifies Naples mirror theater, Kircher's music automaton and Mazzolari's electrical tele-writing machine as cases. [https://mitpress.mit.edu/9780262240499/deep-time-of-the-media/](https://mitpress.mit.edu/9780262240499/deep-time-of-the-media/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate different selection criteria and chronological/translation differences; check cited primary archives.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Rejects predictable progression in publisher description; named historical artifacts and counterrecords not independently inspected here. [https://mitpress.mit.edu/9780262240499/deep-time-of-the-media/](https://mitpress.mit.edu/9780262240499/deep-time-of-the-media/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Museum/archive access, multilingual scholarship and publication.

**CHECKED — source account or excerpt (pass 3):** MIT Press hardcover, 2008 paperback; Timothy Druckrey foreword. [https://mitpress.mit.edu/9780262240499/deep-time-of-the-media/](https://mitpress.mit.edu/9780262240499/deep-time-of-the-media/)

## Historical

**NOT RETRIEVED — chronological record targets:** German original, English translation and variantological projects.

**CHECKED — source account or excerpt (pass 3):** 2006 English edition. [https://mitpress.mit.edu/9780262240499/deep-time-of-the-media/](https://mitpress.mit.edu/9780262240499/deep-time-of-the-media/)


---

# S233 — Variantology 1

## Public

**Coordinates:** Siegfried Zielinski and Silvia M. Wagnermaier; 2005.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Relationships among arts, sciences and technologies become a comparative historical inquiry.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Variantology 1, editors Zielinski and Wagnermaier, König 2005, 384 pp., ISBN 3883759147. [https://books.google.com/books?id=eKhMAAAAYAAJ](https://books.google.com/books?id=eKhMAAAAYAAJ)

## Operational

**NOT RETRIEVED — operational record targets:** Volume contents, contributors, site-specific essays and references

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Edited collection identified as Deep Time Relations of Arts, Sciences and Technologies; contributions remain retrieval targets. [https://books.google.com/books?id=eKhMAAAAYAAJ](https://books.google.com/books?id=eKhMAAAAYAAJ)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate methodological divergences among contributors and geographically uneven archival coverage.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog not essay-level evidence; geographic range and selection method need full text. [https://books.google.com/books?id=eKhMAAAAYAAJ](https://books.google.com/books?id=eKhMAAAAYAAJ)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Research network, publishers, institutions and translation.

**CHECKED — source account or excerpt (pass 3):** University of Virginia copy digitized March 8 2010. [https://books.google.com/books?id=eKhMAAAAYAAJ](https://books.google.com/books?id=eKhMAAAAYAAJ)

## Historical

**NOT RETRIEVED — chronological record targets:** First volume, subsequent volumes and related events.

**CHECKED — source account or excerpt (pass 3):** 2005 volume one. [https://books.google.com/books?id=eKhMAAAAYAAJ](https://books.google.com/books?id=eKhMAAAAYAAJ)


---

# S234 — Operative Ekphrasis

## Public

**Coordinates:** Hannes Bajohr; 2024.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Text-to-image generation is examined as a productive computational relation.

**Source leads (not all inspected):** [https://doi.org/10.1080/02666286.2024.2330335](https://doi.org/10.1080/02666286.2024.2330335)

**CHECKED — source account (pass 2):** Hannes Bajohr, Word & Image 40(2), 2024, pp. 77–90; received July 24, 2023, accepted January 22, 2024, published online June 27, 2024. [https://www.tandfonline.com/doi/full/10.1080/02666286.2024.2330335](https://www.tandfonline.com/doi/full/10.1080/02666286.2024.2330335)

## Operational

**NOT RETRIEVED — operational record targets:** Article versions, model examples, distinction between algorithmic/connectionist computation

**CHECKED — source account (pass 2):** The article compares Franz Mon's non/tot III, a 2022 procedural work by Meerhoff and a 2022 DALL-E 2 example by Dave Orr. Sequential algorithms and connectionist networks constitute different means of producing linguistic and visual artifacts. [https://www.tandfonline.com/doi/full/10.1080/02666286.2024.2330335](https://www.tandfonline.com/doi/full/10.1080/02666286.2024.2330335)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate scope limits and whether operative description extends to audio, code and persistent worlds.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Visual resemblance alone does not demonstrate equivalent production histories; the historical and conceptual claims remain separate from any empirical test of the current tools. [https://www.tandfonline.com/doi/full/10.1080/02666286.2024.2330335](https://www.tandfonline.com/doi/full/10.1080/02666286.2024.2330335)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Journal/open-access versions, generative systems and historical corpus.

**CHECKED — source account (pass 2):** Open-access journal article; model and code examples belong to their documented historical versions. [https://www.tandfonline.com/doi/full/10.1080/02666286.2024.2330335](https://www.tandfonline.com/doi/full/10.1080/02666286.2024.2330335)

## Historical

**NOT RETRIEVED — chronological record targets:** 2024 publication and related works on multimodal AI.

**CHECKED — source account (pass 2):** The text links concrete works from 1964 and 2022, rather than simply projecting contemporary AI onto earlier artistic practices. [https://www.tandfonline.com/doi/full/10.1080/02666286.2024.2330335](https://www.tandfonline.com/doi/full/10.1080/02666286.2024.2330335)


---

# S235 — Operational Images: From the Visual to the Invisual

## Public

**Coordinates:** Jussi Parikka; 2023.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Images are examined through technical operations rather than visibility alone.

**Source leads (not all inspected):** [https://manifold.umn.edu/projects/operational-images](https://manifold.umn.edu/projects/operational-images)

**CHECKED — source account (pass 2):** Jussi Parikka, Operational Images: From the Visual to the Invisual, University of Minnesota Press, 2023; DOI 10.5749/9781452970929. [https://manifold.umn.edu/projects/operational-images](https://manifold.umn.edu/projects/operational-images)

## Operational

**NOT RETRIEVED — operational record targets:** Book chapters, visual examples, measurement and machine-vision cases

**CHECKED — source account (pass 2):** Online contents include Operations of Operations, Measurement-Image and What Is Not an Image? The publisher describes measurement, tracking and analysis as sites of image operations. [https://manifold.umn.edu/projects/operational-images](https://manifold.umn.edu/projects/operational-images)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate image practices inaccessible to direct viewing and distinction between representation and operation.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Catalog and contents checked; chapter-level evidence of particular historical claims must be retrieved separately. [https://manifold.umn.edu/projects/operational-images](https://manifold.umn.edu/projects/operational-images)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Scientific/technical instruments, repositories and publication.

**CHECKED — source account (pass 2):** Open online edition; CC BY-NC-ND. Acknowledgments identify Czech Science Foundation EXPRO grant 19-26865X. [https://manifold.umn.edu/projects/operational-images](https://manifold.umn.edu/projects/operational-images)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 book, Farocki antecedents and related research.

**CHECKED — source account (pass 2):** Publication 2023; references within the book provide separately bounded historical sites. [https://manifold.umn.edu/projects/operational-images](https://manifold.umn.edu/projects/operational-images)


---

# S236 — Eye/Machine I–III

## Public

**Coordinates:** Harun Farocki; 2001–03.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Machine-consumed imagery is assembled into cinematic inquiry.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Farocki institute artist record dates Eye/Machine 2000, II 2001, III 2003. [https://archiv.harun-farocki-institut.org/en/person/harun-farocki/](https://archiv.harun-farocki-institut.org/en/person/harun-farocki/)

## Operational

**NOT RETRIEVED — operational record targets:** Three installation/film versions, source-image records and exhibition documentation

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Credits list direction/script/production for first two and direction/script for third. [https://archiv.harun-farocki-institut.org/en/person/harun-farocki/](https://archiv.harun-farocki-institut.org/en/person/harun-farocki/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate original contexts and source rights; distinguish Farocki's montage from technical operations depicted.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Institute dates first two one year earlier than inherited 2001–03 span; version/exhibition dates require verification. Installations not viewed. [https://archiv.harun-farocki-institut.org/en/person/harun-farocki/](https://archiv.harun-farocki-institut.org/en/person/harun-farocki/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Video installation, screens, found footage and institutional access.

**CHECKED — source account or excerpt (pass 3):** Institute's production/credit archive. [https://archiv.harun-farocki-institut.org/en/person/harun-farocki/](https://archiv.harun-farocki-institut.org/en/person/harun-farocki/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2001–03 trilogy, exhibitions and catalogues.

**CHECKED — source account or excerpt (pass 3):** 2000, 2001, 2003 dates in this catalog. [https://archiv.harun-farocki-institut.org/en/person/harun-farocki/](https://archiv.harun-farocki-institut.org/en/person/harun-farocki/)


---

# S237 — Parallel I–IV

## Public

**Coordinates:** Harun Farocki; 2012–14.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Computer-generated game environments become material for examining representation and boundaries.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** HKW Berlin Documentary Forum 3 exhibition, 2014, curator Hila Peleg. [https://www.archiv.hkw.de/en/programm/projekte/2014/berlin_documentary_forum_3/programm_29/harun_farocki_parallel.php](https://www.archiv.hkw.de/en/programm/projekte/2014/berlin_documentary_forum_3/programm_29/harun_farocki_parallel.php)

**CHECKED — source account or excerpt (pass 3):** Pompidou inventory AM 2021-1036; 2018 donation; edition 8/8 + 4 AP. [https://www.centrepompidou.fr/en/ressources/oeuvre/eUz6e6f](https://www.centrepompidou.fr/en/ressources/oeuvre/eUz6e6f)

## Operational

**NOT RETRIEVED — operational record targets:** Four films, game footage, narration and source-game identifiers

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Four parts examine rendered nature, movement, game physics and animator labor; I/III two-channel, II/IV single-channel. [https://www.archiv.hkw.de/en/programm/projekte/2014/berlin_documentary_forum_3/programm_29/harun_farocki_parallel.php](https://www.archiv.hkw.de/en/programm/projekte/2014/berlin_documentary_forum_3/programm_29/harun_farocki_parallel.php)

**CHECKED — source account or excerpt (pass 3):** Six videos, including two diptychs; parts II/III explore boundaries of game space. [https://www.centrepompidou.fr/en/ressources/oeuvre/eUz6e6f](https://www.centrepompidou.fr/en/ressources/oeuvre/eUz6e6f)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare versions of games, visible limits and actual executable rules; recover omitted footage.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Exhibition summary frames computer imagery in contrast to indexical cinema; actual film excerpts not independently screened. [https://www.archiv.hkw.de/en/programm/projekte/2014/berlin_documentary_forum_3/programm_29/harun_farocki_parallel.php](https://www.archiv.hkw.de/en/programm/projekte/2014/berlin_documentary_forum_3/programm_29/harun_farocki_parallel.php)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Exact durations 15:54, 8:39, 7:20, 10:28 differ from HKW rounded timings; installation/channel layout to compare. [https://www.centrepompidou.fr/en/ressources/oeuvre/eUz6e6f](https://www.centrepompidou.fr/en/ressources/oeuvre/eUz6e6f)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Game platforms, recording, exhibition and rights.

**CHECKED — source account or excerpt (pass 3):** 16, 9, 7, 11 minute rounded durations; exhibition apparatus. [https://www.archiv.hkw.de/en/programm/projekte/2014/berlin_documentary_forum_3/programm_29/harun_farocki_parallel.php](https://www.archiv.hkw.de/en/programm/projekte/2014/berlin_documentary_forum_3/programm_29/harun_farocki_parallel.php)

**CHECKED — source account or excerpt (pass 3):** New media collection, donation and edition rights. [https://www.centrepompidou.fr/en/ressources/oeuvre/eUz6e6f](https://www.centrepompidou.fr/en/ressources/oeuvre/eUz6e6f)

## Historical

**NOT RETRIEVED — chronological record targets:** 2012–14 series and later screenings.

**CHECKED — source account or excerpt (pass 3):** 2012–14 installation series. [https://www.archiv.hkw.de/en/programm/projekte/2014/berlin_documentary_forum_3/programm_29/harun_farocki_parallel.php](https://www.archiv.hkw.de/en/programm/projekte/2014/berlin_documentary_forum_3/programm_29/harun_farocki_parallel.php)

**CHECKED — source account or excerpt (pass 3):** 2012–14 creation, 2018 acquisition, inventory record. [https://www.centrepompidou.fr/en/ressources/oeuvre/eUz6e6f](https://www.centrepompidou.fr/en/ressources/oeuvre/eUz6e6f)


---

# S238 — Signs and Machines

## Public

**Coordinates:** Maurizio Lazzarato; 2014 English edition.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Signs are discussed as components of technical and social operations.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account (pass 2):** Maurizio Lazzarato, Signs and Machines, Semiotext(e), May 2, 2014; translated by Joshua David Jordan, 280 pp., ISBN 9781584351306. [https://mitpress.mit.edu/9781584351306/signs-and-machines/](https://mitpress.mit.edu/9781584351306/signs-and-machines/)

## Operational

**NOT RETRIEVED — operational record targets:** Book, Guattari references, sign-operator passages and examples

**CHECKED — source account (pass 2):** Publisher description names money, equations and algorithms as sign-operators, alongside Guattari's semiotic and political accounts. [https://mitpress.mit.edu/9781584351306/signs-and-machines/](https://mitpress.mit.edu/9781584351306/signs-and-machines/)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate limits of applying social/technical semiotics to software; distinguish source concepts from later usage.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Publisher framing, not a full reading; the book's competing political theories and the conditions under which signs operate remain retrieval targets. [https://mitpress.mit.edu/9781584351306/signs-and-machines/](https://mitpress.mit.edu/9781584351306/signs-and-machines/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publication, translation and technical/economic examples.

**CHECKED — source account (pass 2):** Publication and translation are material mediation; access to the complete text not established in this pass. [https://mitpress.mit.edu/9781584351306/signs-and-machines/](https://mitpress.mit.edu/9781584351306/signs-and-machines/)

## Historical

**NOT RETRIEVED — chronological record targets:** French original, English edition and critical responses.

**CHECKED — source account (pass 2):** English edition 2014; identify original edition and translation differences before quoting. [https://mitpress.mit.edu/9781584351306/signs-and-machines/](https://mitpress.mit.edu/9781584351306/signs-and-machines/)


---

# S239 — The Postmodern Condition

## Public

**Coordinates:** Jean-François Lyotard; 1979; section 14.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Paralogy distinguishes new language-game moves from optimization of established rules.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Lyotard, English edition June 21 1984, 144 pp., Theory and History of Literature series. [https://www.upress.umn.edu/9780816611737/the-postmodern-condition/](https://www.upress.umn.edu/9780816611737/the-postmodern-condition/)

## Operational

**NOT RETRIEVED — operational record targets:** French/English editions, section 14 and science examples

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Publisher describes information control and language-games as social linkages. [https://www.upress.umn.edu/9780816611737/the-postmodern-condition/](https://www.upress.umn.edu/9780816611737/the-postmodern-condition/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate differences among invention, legitimization and performance metrics; avoid equating every deviation with paralogy.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Section 14 on paralogy not directly inspected here; publisher account does not settle interpretation of performativity. [https://www.upress.umn.edu/9780816611737/the-postmodern-condition/](https://www.upress.umn.edu/9780816611737/the-postmodern-condition/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Publication, knowledge policy and disciplinary debate.

**CHECKED — source account or excerpt (pass 3):** Minnesota Press paperback; knowledge production and technocracy named in description. [https://www.upress.umn.edu/9780816611737/the-postmodern-condition/](https://www.upress.umn.edu/9780816611737/the-postmodern-condition/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1979 report, 1984 English translation and reception.

**CHECKED — source account or excerpt (pass 3):** 1979 French report, 1984 English edition. [https://www.upress.umn.edu/9780816611737/the-postmodern-condition/](https://www.upress.umn.edu/9780816611737/the-postmodern-condition/)


---

# S240 — Plans and Situated Actions

## Public

**Coordinates:** Lucy Suchman; 1987.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Plans are distinguished from the situated organization of action.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Cambridge chapter Situated Actions, pp.69–84, DOI 10.1017/CBO9780511808418.008, from Human-Machine Reconfigurations. [https://www.cambridge.org/core/books/abs/humanmachine-reconfigurations/situated-actions/F4AA82303887FF0875BD656977661875](https://www.cambridge.org/core/books/abs/humanmachine-reconfigurations/situated-actions/F4AA82303887FF0875BD656977661875)

## Operational

**NOT RETRIEVED — operational record targets:** Photocopier observations, transcripts, figures and original text

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Later edition chapter located; original interaction transcripts not inspected in this record. [https://www.cambridge.org/core/books/abs/humanmachine-reconfigurations/situated-actions/F4AA82303887FF0875BD656977661875](https://www.cambridge.org/core/books/abs/humanmachine-reconfigurations/situated-actions/F4AA82303887FF0875BD656977661875)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate user-machine breakdowns and comparison with second-edition framing.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** This is the expanded 2006 edition, not the 1987 Plans and Situated Actions text; do not collapse revision history. [https://www.cambridge.org/core/books/abs/humanmachine-reconfigurations/situated-actions/F4AA82303887FF0875BD656977661875](https://www.cambridge.org/core/books/abs/humanmachine-reconfigurations/situated-actions/F4AA82303887FF0875BD656977661875)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Office machine, users, research observation and recording.

**CHECKED — source account or excerpt (pass 3):** Cambridge Core chapter access and print book. [https://www.cambridge.org/core/books/abs/humanmachine-reconfigurations/situated-actions/F4AA82303887FF0875BD656977661875](https://www.cambridge.org/core/books/abs/humanmachine-reconfigurations/situated-actions/F4AA82303887FF0875BD656977661875)

## Historical

**NOT RETRIEVED — chronological record targets:** 1987 book and Human-Machine Reconfigurations (2007).

**CHECKED — source account or excerpt (pass 3):** 2006 print, 2012 online listing; original 1987 work remains comparison target. [https://www.cambridge.org/core/books/abs/humanmachine-reconfigurations/situated-actions/F4AA82303887FF0875BD656977661875](https://www.cambridge.org/core/books/abs/humanmachine-reconfigurations/situated-actions/F4AA82303887FF0875BD656977661875)


---

# S241 — The Imagetext

## Public

**Coordinates:** W. J. T. Mitchell; Picture Theory; 1994.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Visual and verbal relationships, including ruptures, are distinguished.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Picture Theory, Mitchell, copyright 1994, 462 pp., 79 halftones. [https://press.uchicago.edu/ucp/books/book/chicago/P/bo3683962.html](https://press.uchicago.edu/ucp/books/book/chicago/P/bo3683962.html)

## Operational

**NOT RETRIEVED — operational record targets:** Book passages, typography of image/text and imagetext, examples

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Chapter 3 on picture/text/method, chapter 5 ekphrasis, chapter 9 photographic essay, chapter 11 after Goodman. [https://press.uchicago.edu/ucp/books/book/chicago/P/bo3683962.html](https://press.uchicago.edu/ucp/books/book/chicago/P/bo3683962.html)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Track terminological differences; locate limits of extending the terms to executable systems.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog does not supply exact distinctions among image/text, imagetext and image-text; passage-level evidence remains open. [https://press.uchicago.edu/ucp/books/book/chicago/P/bo3683962.html](https://press.uchicago.edu/ucp/books/book/chicago/P/bo3683962.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Book publication, reproduced images and cited artworks.

**CHECKED — source account or excerpt (pass 3):** Illustrated print, Chicago Press; multiple domains of representation. [https://press.uchicago.edu/ucp/books/book/chicago/P/bo3683962.html](https://press.uchicago.edu/ucp/books/book/chicago/P/bo3683962.html)

## Historical

**NOT RETRIEVED — chronological record targets:** 1994 text, earlier Iconology and later writings.

**CHECKED — source account or excerpt (pass 3):** 1994 edition. [https://press.uchicago.edu/ucp/books/book/chicago/P/bo3683962.html](https://press.uchicago.edu/ucp/books/book/chicago/P/bo3683962.html)


---

# S242 — Image–Music–Text

## Public

**Coordinates:** Roland Barthes; English collection 1977.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Heterogeneous signifying practices are examined through distinct essays.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** UNT library PN37 .B29, Hill and Wang 1977, Stephen Heath selector/translator, 220 pp. + four leaves. [https://discover.library.unt.edu/catalog/b1137044](https://discover.library.unt.edu/catalog/b1137044)

## Operational

**NOT RETRIEVED — operational record targets:** Essays, original French publication dates, translation and editorial ordering

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Contents include Rhetoric of the Image, Musica Practica, From Work to Text and Grain of the Voice. [https://discover.library.unt.edu/catalog/b1137044](https://discover.library.unt.edu/catalog/b1137044)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish titles of collection from unified argument; preserve divergent uses of sign and text.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Collection's arrangement mediated by translator/editor; individual essays originated at different dates. [https://discover.library.unt.edu/catalog/b1137044](https://discover.library.unt.edu/catalog/b1137044)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Translation, publishing, musical/visual examples.

**CHECKED — source account or excerpt (pass 3):** English/French materials, two library copies with circulation status recorded. [https://discover.library.unt.edu/catalog/b1137044](https://discover.library.unt.edu/catalog/b1137044)

## Historical

**NOT RETRIEVED — chronological record targets:** Original essays and Stephen Heath's 1977 collection.

**CHECKED — source account or excerpt (pass 3):** 1977 selected essays; not one contemporaneously authored monograph. [https://discover.library.unt.edu/catalog/b1137044](https://discover.library.unt.edu/catalog/b1137044)


---

# S243 — From Work to Text

## Public

**Coordinates:** Roland Barthes; 1971.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** The material work is distinguished from a field of textual activity.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** UNT catalog lists From Work to Text in Barthes's 1977 Image, Music, Text selection, translated by Stephen Heath. [https://discover.library.unt.edu/catalog/b1137044](https://discover.library.unt.edu/catalog/b1137044)

## Operational

**NOT RETRIEVED — operational record targets:** French essay, translation in Image–Music–Text and seven propositions

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Essay-level title verified within collection; full 1971 text and original journal version not retrieved in this pass. [https://discover.library.unt.edu/catalog/b1137044](https://discover.library.unt.edu/catalog/b1137044)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate textual claims and interpretive differences; distinguish conceptual Text from computer files.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** University-hosted PDF lead opened but returned no readable content; search excerpt alone not treated as full-text inspection. [https://discover.library.unt.edu/catalog/b1137044](https://discover.library.unt.edu/catalog/b1137044)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Periodical publication, translation and literary context.

**CHECKED — source account or excerpt (pass 3):** Print holdings PN37 .B29 and later course PDF lead. [https://discover.library.unt.edu/catalog/b1137044](https://discover.library.unt.edu/catalog/b1137044)

## Historical

**NOT RETRIEVED — chronological record targets:** 1971 publication, 1977 collection and subsequent readings.

**CHECKED — source account or excerpt (pass 3):** 1971 essay in 1977 translation, date of original inherited pending separate verification. [https://discover.library.unt.edu/catalog/b1137044](https://discover.library.unt.edu/catalog/b1137044)


---

# S244 — Towards a Philosophy of Photography

## Public

**Coordinates:** Vilém Flusser; 1983.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** The camera is investigated as a programmed apparatus and site of play.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Reaktion English edition October 1 2000, 96 pp., ISBN 9781861890764. [https://reaktionbooks.co.uk/work/towards-a-philosophy-of-photography](https://reaktionbooks.co.uk/work/towards-a-philosophy-of-photography)

## Operational

**NOT RETRIEVED — operational record targets:** German/English editions, apparatus/program passages and photographic examples

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Contents separate apparatus, gesture, photograph, distribution, reception and photographic universe. [https://reaktionbooks.co.uk/work/towards-a-philosophy-of-photography](https://reaktionbooks.co.uk/work/towards-a-philosophy-of-photography)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate differences among translations and limits of applying camera concepts to AI services.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher description links visual culture and post-industrial leisure; specific freedom/play passage not checked. [https://reaktionbooks.co.uk/work/towards-a-philosophy-of-photography](https://reaktionbooks.co.uk/work/towards-a-philosophy-of-photography)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Photographic hardware, publishing and technical-image culture.

**CHECKED — source account or excerpt (pass 3):** English-language rights Reaktion, world rights European Photography; 2013 ebook. [https://reaktionbooks.co.uk/work/towards-a-philosophy-of-photography](https://reaktionbooks.co.uk/work/towards-a-philosophy-of-photography)

## Historical

**NOT RETRIEVED — chronological record targets:** 1983 book, later translation and reception.

**CHECKED — source account or excerpt (pass 3):** 2000 edition of earlier German work. [https://reaktionbooks.co.uk/work/towards-a-philosophy-of-photography](https://reaktionbooks.co.uk/work/towards-a-philosophy-of-photography)


---

# S245 — Into the Universe of Technical Images

## Public

**Coordinates:** Vilém Flusser; 1985.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Technical imagery is situated in programmed production and cultural arrangements.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Nancy Ann Roth translation, February 24 2011, 224 pp. [https://www.upress.umn.edu/9780816670215/into-the-universe-of-technical-images/](https://www.upress.umn.edu/9780816670215/into-the-universe-of-technical-images/)

## Operational

**NOT RETRIEVED — operational record targets:** German text, English edition, network/apparatus passages

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Contents sequence abstraction, depiction, interaction, instruction, discussion, play, creation, decision and government. [https://www.upress.umn.edu/9780816670215/into-the-universe-of-technical-images/](https://www.upress.umn.edu/9780816670215/into-the-universe-of-technical-images/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate speculative projections versus actual media conditions and translation differences.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Publisher preserves both promise of creativity and risk of automation independent of people; not a claim that later AI fulfills either scenario. [https://www.upress.umn.edu/9780816670215/into-the-universe-of-technical-images/](https://www.upress.umn.edu/9780816670215/into-the-universe-of-technical-images/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Broadcast/media environment, publication and philosophy.

**CHECKED — source account or excerpt (pass 3):** Electronic Mediations series; Mark Poster introduction, translator notes. [https://www.upress.umn.edu/9780816670215/into-the-universe-of-technical-images/](https://www.upress.umn.edu/9780816670215/into-the-universe-of-technical-images/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1985 original and later translations.

**CHECKED — source account or excerpt (pass 3):** German first publication 1985, English edition 2011. [https://www.upress.umn.edu/9780816670215/into-the-universe-of-technical-images/](https://www.upress.umn.edu/9780816670215/into-the-universe-of-technical-images/)


---

# S246 — The New Vision

## Public

**Coordinates:** László Moholy-Nagy; English edition 1938.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Photography, typography, light and material experimentation are treated as related capacities.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Smithsonian Libraries catalog 1946, third revised edition of The New Vision and Abstract of an Artist, 80 pages. [https://www.si.edu/object/new-vision-and-abstract-artist-laszlo-moholy-nagy%3Asiris_sil_1061808](https://www.si.edu/object/new-vision-and-abstract-artist-laszlo-moholy-nagy%3Asiris_sil_1061808)

**CHECKED — source account or excerpt (pass 3):** Foundation chronology identifies new 1938 edition and reports over 1,000 copies sold by Christmas. [https://moholy-nagy.org/chronology/](https://moholy-nagy.org/chronology/)

## Operational

**NOT RETRIEVED — operational record targets:** Book editions, workshop exercises, diagrams and photographic examples

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Translation of Von Material zu Architektur; classified art technique, architecture, sculpture. [https://www.si.edu/object/new-vision-and-abstract-artist-laszlo-moholy-nagy%3Asiris_sil_1061808](https://www.si.edu/object/new-vision-and-abstract-artist-laszlo-moholy-nagy%3Asiris_sil_1061808)

**CHECKED — source account or excerpt (pass 3):** New Bauhaus photography survey and motion exhibition of Light Prop contextualize publication. [https://moholy-nagy.org/chronology/](https://moholy-nagy.org/chronology/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare edition revisions and institutional practice; locate technical limitations.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Catalog dates original to 1928; 1938 edition not identical to this 1946 object. Actual exercise plates pending. [https://www.si.edu/object/new-vision-and-abstract-artist-laszlo-moholy-nagy%3Asiris_sil_1061808](https://www.si.edu/object/new-vision-and-abstract-artist-laszlo-moholy-nagy%3Asiris_sil_1061808)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Chronology also records closure of New Bauhaus June 1938 and return to commercial work; sales did not guarantee institutional continuity. [https://moholy-nagy.org/chronology/](https://moholy-nagy.org/chronology/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Bauhaus/New Bauhaus, workshop equipment and publication.

**CHECKED — source account or excerpt (pass 3):** 26 cm illustrated book, CC0 metadata only. [https://www.si.edu/object/new-vision-and-abstract-artist-laszlo-moholy-nagy%3Asiris_sil_1061808](https://www.si.edu/object/new-vision-and-abstract-artist-laszlo-moholy-nagy%3Asiris_sil_1061808)

**CHECKED — source account or excerpt (pass 3):** Chicago school, MoMA exhibition and commercial employment. [https://moholy-nagy.org/chronology/](https://moholy-nagy.org/chronology/)

## Historical

**NOT RETRIEVED — chronological record targets:** 1920s antecedents, English editions and later educational practice.

**CHECKED — source account or excerpt (pass 3):** 1928 original and 1946 revised publication. [https://www.si.edu/object/new-vision-and-abstract-artist-laszlo-moholy-nagy%3Asiris_sil_1061808](https://www.si.edu/object/new-vision-and-abstract-artist-laszlo-moholy-nagy%3Asiris_sil_1061808)

**CHECKED — source account or excerpt (pass 3):** 1938 edition and institutional changes. [https://moholy-nagy.org/chronology/](https://moholy-nagy.org/chronology/)


---

# S247 — Light Prop for an Electric Stage

## Public

**Coordinates:** László Moholy-Nagy; 1930.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Moving material and light generate variable projected performances.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Met object 2023.386, 1930 gelatin silver print, 18.8 x 16.2 cm, shows two technicians installing Light Prop. [https://www.metmuseum.org/art/collection/search/899299](https://www.metmuseum.org/art/collection/search/899299)

## Operational

**NOT RETRIEVED — operational record targets:** Light-Space Modulator, drawings, motor system, film Light Play and museum records

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Engineer and metalsmith assisted fabrication; rotating reflective surfaces generate light effects; companion film Light Display in Black and White (1930). [https://www.metmuseum.org/art/collection/search/899299](https://www.metmuseum.org/art/collection/search/899299)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate operational versus filmed appearance and restoration changes.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Met object is photograph, not sculpture. Sculpture in Harvard Busch-Reisinger collection; no operation verified. [https://www.metmuseum.org/art/collection/search/899299](https://www.metmuseum.org/art/collection/search/899299)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Motors, materials, projection light, exhibition conditions.

**CHECKED — source account or excerpt (pass 3):** Electric motor/rotating apparatus, technicians, light beam; photograph acquired 2023. [https://www.metmuseum.org/art/collection/search/899299](https://www.metmuseum.org/art/collection/search/899299)

## Historical

**NOT RETRIEVED — chronological record targets:** 1920s development, 1930 presentation and later reconstructions.

**CHECKED — source account or excerpt (pass 3):** 1930 sculpture and its photographic/film records. [https://www.metmuseum.org/art/collection/search/899299](https://www.metmuseum.org/art/collection/search/899299)


---

# S248 — The Algiers' Sections of a Happy Moment

## Public

**Coordinates:** David Claerbout; 2008.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** An apparently suspended event becomes a long sequence of changing viewpoints.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Artist's page identifies 2008, single-channel monochrome projection, stereo audio, 37-minute loop. [https://davidclaerbout.com/The-Algiers-Sections-of-a-Happy-Moment-2008](https://davidclaerbout.com/The-Algiers-Sections-of-a-Happy-Moment-2008)

## Operational

**NOT RETRIEVED — operational record targets:** Work recording, still-image sources, installation parameters and artist accounts

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Artist reports more than 50,000 photographs captured and 600 selected; moment of seagull feeding on Casbah rooftop. [https://davidclaerbout.com/The-Algiers-Sections-of-a-Happy-Moment-2008](https://davidclaerbout.com/The-Algiers-Sections-of-a-Happy-Moment-2008)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate production of viewpoints and temporal discontinuities; distinguish event from reconstruction.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Artist describes aim of relaxing suspicious gaze; production figures and effect on viewers not independently verified. [https://davidclaerbout.com/The-Algiers-Sections-of-a-Happy-Moment-2008](https://davidclaerbout.com/The-Algiers-Sections-of-a-Happy-Moment-2008)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Image manipulation, projection, exhibition timing and rights.

**CHECKED — source account or excerpt (pass 3):** Large photographic corpus, selection labor, projection/audio apparatus. [https://davidclaerbout.com/The-Algiers-Sections-of-a-Happy-Moment-2008](https://davidclaerbout.com/The-Algiers-Sections-of-a-Happy-Moment-2008)

## Historical

**NOT RETRIEVED — chronological record targets:** 2008 work and installation history.

**CHECKED — source account or excerpt (pass 3):** 2008 work; current artist record. [https://davidclaerbout.com/The-Algiers-Sections-of-a-Happy-Moment-2008](https://davidclaerbout.com/The-Algiers-Sections-of-a-Happy-Moment-2008)


---

# S249 — Sunspring

## Public

**Coordinates:** Oscar Sharp, Ross Goodwin and Benjamin; 2016.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Machine-generated screenplay is interpreted through human film production.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Ars Technica publication June 9 2016 credits film by Oscar Sharp and Ross Goodwin, featuring Thomas Middleditch. [https://www.youtube.com/watch?v=LY7x2Ihqjmc](https://www.youtube.com/watch?v=LY7x2Ihqjmc)

## Operational

**NOT RETRIEVED — operational record targets:** Generated screenplay, training/model accounts, production film and credits

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Description reports hundreds of scripts as training material and a 48-hour shooting/editing window; early model called Jetson in description. [https://www.youtube.com/watch?v=LY7x2Ihqjmc](https://www.youtube.com/watch?v=LY7x2Ihqjmc)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate actor/director decisions absent from text; distinguish generated dialogue from performed film.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** The published film is human-staged from generated text, not wholly automated filmmaking; raw script, model configuration and naming history not checked. [https://www.youtube.com/watch?v=LY7x2Ihqjmc](https://www.youtube.com/watch?v=LY7x2Ihqjmc)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Sci-fi-London challenge, crew, training corpus and filming resources.

**CHECKED — source account or excerpt (pass 3):** End Cue production, performers and production deadline. [https://www.youtube.com/watch?v=LY7x2Ihqjmc](https://www.youtube.com/watch?v=LY7x2Ihqjmc)

## Historical

**NOT RETRIEVED — chronological record targets:** 2016 production and subsequent Benjamin projects.

**CHECKED — source account or excerpt (pass 3):** 2016 film release and video description. [https://www.youtube.com/watch?v=LY7x2Ihqjmc](https://www.youtube.com/watch?v=LY7x2Ihqjmc)


---

# S250 — 1 the Road

## Public

**Coordinates:** Ross Goodwin; published 2018.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Environmental sensing and travel become inputs to computational prose.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** JBE Books, 1 the Road by Ross Goodwin, first published 2018, 146 pp., bilingual English/French, ISBN 9782365680271. [https://www.jbe-books.com/products/1-the-road-by-an-artificial-neural](https://www.jbe-books.com/products/1-the-road-by-an-artificial-neural)

## Operational

**NOT RETRIEVED — operational record targets:** Sensor data descriptions, generated text, vehicle setup, manuscript and edition

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Publisher credits introduction by Kenric McDowell and design by Joanna Starck; hardware and data acquisition protocol remain retrieval targets. [https://www.jbe-books.com/products/1-the-road-by-an-artificial-neural](https://www.jbe-books.com/products/1-the-road-by-an-artificial-neural)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate editorial selection, sensor failures and differences between generated stream and published book.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Finished designed bilingual book is not unmediated model output; raw sensor logs and editing history missing. [https://www.jbe-books.com/products/1-the-road-by-an-artificial-neural](https://www.jbe-books.com/products/1-the-road-by-an-artificial-neural)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Vehicle, sensors, laptop, travel route and publishing.

**CHECKED — source account or excerpt (pass 3):** Google Artists and Machine Intelligence support; 16.5 x 23.6 cm print format. [https://www.jbe-books.com/products/1-the-road-by-an-artificial-neural](https://www.jbe-books.com/products/1-the-road-by-an-artificial-neural)

## Historical

**NOT RETRIEVED — chronological record targets:** Road trip, 2018 publication and related projects.

**CHECKED — source account or excerpt (pass 3):** 2018 first edition. [https://www.jbe-books.com/products/1-the-road-by-an-artificial-neural](https://www.jbe-books.com/products/1-the-road-by-an-artificial-neural)


---

# S251 — AI Dungeon

## Public

**Coordinates:** Nick Walton; 2019.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Language-model continuation becomes an interactive narrative environment.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Latitude team's retrospective dates original hackathon March 2019 and AI Dungeon 2 release December 2019. [https://aidungeon.medium.com/how-we-scaled-ai-dungeon-2-to-support-over-1-000-000-users-d207d5623de9](https://aidungeon.medium.com/how-we-scaled-ai-dungeon-2-to-support-over-1-000-000-users-d207d5623de9)

**CHECKED — source account or excerpt (pass 3):** Original AI Dungeon 2 Colab notebook page describes GPT-2 system. [https://colab.research.google.com/github/AIDungeon/AIDungeon/blob/master/AIDungeon_2.ipynb](https://colab.research.google.com/github/AIDungeon/AIDungeon/blob/master/AIDungeon_2.ipynb)

## Operational

**NOT RETRIEVED — operational record targets:** Early prototype, prompts, transcripts, model/version changes

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Classic used 355M GPT-2 with selected actions; later 1.5B model allowed free text. Reports 100,000 players and 500,000 playthroughs within week. [https://aidungeon.medium.com/how-we-scaled-ai-dungeon-2-to-support-over-1-000-000-users-d207d5623de9](https://aidungeon.medium.com/how-we-scaled-ai-dungeon-2-to-support-over-1-000-000-users-d207d5623de9)

**CHECKED — source account or excerpt (pass 3):** GPU notebook execution; temporary BitTorrent distribution of game files. [https://colab.research.google.com/github/AIDungeon/AIDungeon/blob/master/AIDungeon_2.ipynb](https://colab.research.google.com/github/AIDungeon/AIDungeon/blob/master/AIDungeon_2.ipynb)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate continuity failures, content governance, memory behavior and platform changes.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Initial game drifted into gibberish and restricted actions; user numbers author-reported; model release timing constrained design. [https://aidungeon.medium.com/how-we-scaled-ai-dungeon-2-to-support-over-1-000-000-users-d207d5623de9](https://aidungeon.medium.com/how-we-scaled-ai-dungeon-2-to-support-over-1-000-000-users-d207d5623de9)

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Notebook states mirrors down because of download costs and warns free GPU usage may not continue; current execution not attempted. [https://colab.research.google.com/github/AIDungeon/AIDungeon/blob/master/AIDungeon_2.ipynb](https://colab.research.google.com/github/AIDungeon/AIDungeon/blob/master/AIDungeon_2.ipynb)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Model hosting, user accounts, moderation and inference budget.

**CHECKED — source account or excerpt (pass 3):** GPT-2 release stages, hosting and scale costs. [https://aidungeon.medium.com/how-we-scaled-ai-dungeon-2-to-support-over-1-000-000-users-d207d5623de9](https://aidungeon.medium.com/how-we-scaled-ai-dungeon-2-to-support-over-1-000-000-users-d207d5623de9)

**CHECKED — source account or excerpt (pass 3):** Google Colab GPUs, volunteer seeding, download bandwidth. [https://colab.research.google.com/github/AIDungeon/AIDungeon/blob/master/AIDungeon_2.ipynb](https://colab.research.google.com/github/AIDungeon/AIDungeon/blob/master/AIDungeon_2.ipynb)

## Historical

**NOT RETRIEVED — chronological record targets:** 2019 prototype, product launch and subsequent versions.

**CHECKED — source account or excerpt (pass 3):** March 2019 prototype, November full model, December launch. [https://aidungeon.medium.com/how-we-scaled-ai-dungeon-2-to-support-over-1-000-000-users-d207d5623de9](https://aidungeon.medium.com/how-we-scaled-ai-dungeon-2-to-support-over-1-000-000-users-d207d5623de9)

**CHECKED — source account or excerpt (pass 3):** Early launch distribution layer. [https://colab.research.google.com/github/AIDungeon/AIDungeon/blob/master/AIDungeon_2.ipynb](https://colab.research.google.com/github/AIDungeon/AIDungeon/blob/master/AIDungeon_2.ipynb)


---

# S252 — AIDreams / GPT-2 interactive-fiction experiments

## Public

**Coordinates:** 2019–20; exact AIDreams identity unresolved.  
**Evidence status:** Identity unresolved — contextual sources inspected in pass 03; no exact project attribution. Evidence pass: 0.

**REGISTER ONLY — inherited site statement:** Early language-model continuation was explored as interactive fiction; specific title attribution requires verification.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No exact-title record has been located. Contextual source records below are not attributed to the named project.

**CONTEXT ONLY — identity unresolved (pass 3):** A released HTML5 adventure called Ai Dreams, credited to HugBug, is documented on itch.io. [https://hugbug.itch.io/ai-dreams](https://hugbug.itch.io/ai-dreams)

**CONTEXT ONLY — identity unresolved (pass 3):** Hua and Raley, Playing With Unicorns: AI Dungeon and Citizen NLP, 2020. [https://escholarship.org/uc/item/83m0m08x](https://escholarship.org/uc/item/83m0m08x)

**CONTEXT ONLY — identity unresolved (pass 3):** January 15, 2020 account of The Squire, a short film by Josh Johr and Dominick Todero using AI Dungeon 2. [https://www.deeplearning.ai/the-batch/here-be-dragons](https://www.deeplearning.ai/the-batch/here-be-dragons)

## Operational

**NOT RETRIEVED — operational record targets:** Candidate repositories, archived project pages, prompts and transcripts

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CONTEXT ONLY — identity unresolved (pass 3):** Creator identifies Aiva, Davinci and DreamStudio as collaborators, with human editing and assembly. [https://hugbug.itch.io/ai-dreams](https://hugbug.itch.io/ai-dreams)

**CONTEXT ONLY — identity unresolved (pass 3):** Article abstract describes AI Dungeon 2 and GPT-2 1.5B parameter interaction as incremental language-model gameplay. [https://escholarship.org/uc/item/83m0m08x](https://escholarship.org/uc/item/83m0m08x)

**CONTEXT ONLY — identity unresolved (pass 3):** Game-generated narrative became screenplay material for a subsequent human film production. [https://www.deeplearning.ai/the-batch/here-be-dragons](https://www.deeplearning.ai/the-batch/here-be-dragons)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Establish exact identity before attributing any artifact or claim; preserve unrelated similarly named projects.

**CONTEXT ONLY — identity unresolved (pass 3):** Name similarity alone does not establish that this is the 2019–20 GPT-2 project intended by S252. No attribution to the inherited title is made. [https://hugbug.itch.io/ai-dreams](https://hugbug.itch.io/ai-dreams)

**CONTEXT ONLY — identity unresolved (pass 3):** Contextual evidence for the period, not evidence of an independent AIDreams title. Authors acknowledge unpredictable linguistic results. [https://escholarship.org/uc/item/83m0m08x](https://escholarship.org/uc/item/83m0m08x)

**CONTEXT ONLY — identity unresolved (pass 3):** Distinct named work; not a recovered AIDreams project. The account notes nonsensical outcomes in the source game. [https://www.deeplearning.ai/the-batch/here-be-dragons](https://www.deeplearning.ai/the-batch/here-be-dragons)

**OPEN — retrieval log:** Exact and variant title searches (AIDreams, AI Dreams, GPT-2, interactive fiction, 2019–20) did not establish the inherited project identity. No substitution, title correction or merger is made.

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPT-2 availability, hosting and interaction interfaces.

**CONTEXT ONLY — identity unresolved (pass 3):** Adventure Game Challenge 106; mouse-based interaction; HTML5 distribution. [https://hugbug.itch.io/ai-dreams](https://hugbug.itch.io/ai-dreams)

**CONTEXT ONLY — identity unresolved (pass 3):** UC Santa Barbara authors; Digital Humanities Quarterly publication. [https://escholarship.org/uc/item/83m0m08x](https://escholarship.org/uc/item/83m0m08x)

**CONTEXT ONLY — identity unresolved (pass 3):** 2019 GPT-2-based game, human performers and production work; source is a retrospective news account. [https://www.deeplearning.ai/the-batch/here-be-dragons](https://www.deeplearning.ai/the-batch/here-be-dragons)

## Historical

**NOT RETRIEVED — chronological record targets:** Contemporaneous AI Dungeon and other identifiable experiments; date/name unresolved.

**CONTEXT ONLY — identity unresolved (pass 3):** Date of this project not established from the retrieved page; fictional setting of 2026 is not a release date. [https://hugbug.itch.io/ai-dreams](https://hugbug.itch.io/ai-dreams)

**CONTEXT ONLY — identity unresolved (pass 3):** 2020 study of the 2019-era AI Dungeon project; overlaps S251 but does not identify S252. [https://escholarship.org/uc/item/83m0m08x](https://escholarship.org/uc/item/83m0m08x)

**CONTEXT ONLY — identity unresolved (pass 3):** January 2020 report; adjacent experimental case rather than title resolution. [https://www.deeplearning.ai/the-batch/here-be-dragons](https://www.deeplearning.ai/the-batch/here-be-dragons)


---

# S253 — Artbreeder

## Public

**Coordinates:** Joel Simon; 2018 onward.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Generated images are recombined and manipulated as ancestors of other images.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Artbreeder's own account identifies predecessor Ganbreeder, inspiration from Picbreeder and Facebook Graffiti. [https://www.artbreeder.com/about](https://www.artbreeder.com/about)

## Operational

**NOT RETRIEVED — operational record targets:** Image lineage, slider controls, model versions and user-created images

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** BigGAN and StyleGAN, community contributors supply models and datasets; minimal open-source BigGAN version. [https://www.artbreeder.com/about](https://www.artbreeder.com/about)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate whether ancestry is preserved across versions; inspect loss of control and attribution issues.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Current account not original 2018 commit; contributor labor and model provenance are explicit, dataset rights not audited. [https://www.artbreeder.com/about](https://www.artbreeder.com/about)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Cloud inference, account access, model/data rights and platform policy.

**CHECKED — source account or excerpt (pass 3):** Joel and Studio Morphogen, Stochastic Labs, DeepAI, Tensorflow support. [https://www.artbreeder.com/about](https://www.artbreeder.com/about)

## Historical

**NOT RETRIEVED — chronological record targets:** Ganbreeder antecedent, Artbreeder launch and subsequent tools.

**CHECKED — source account or excerpt (pass 3):** 2018 origin and later platform expansion. [https://www.artbreeder.com/about](https://www.artbreeder.com/about)


---

# S254 — BigGAN latent interpolation demonstrations

## Public

**Coordinates:** DeepMind; 2018.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Interpolation between learned image representations produces intermediate forms.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** Brock, Donahue, Simonyan, September 28 2018, BigGAN paper. [https://arxiv.org/abs/1809.11096](https://arxiv.org/abs/1809.11096)

## Operational

**NOT RETRIEVED — operational record targets:** Paper, class embeddings, latent vectors and interpolation sequences

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Orthogonal regularization and truncation change input variance; ImageNet 128x128 reported IS 166.5 and FID 7.4. [https://arxiv.org/abs/1809.11096](https://arxiv.org/abs/1809.11096)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate truncation tradeoffs, invalid intermediates and difference between curated and typical samples.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Fidelity/diversity trade-off and large-scale training instabilities explicitly reported; metrics not replicated, specific interpolation video not retrieved. [https://arxiv.org/abs/1809.11096](https://arxiv.org/abs/1809.11096)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Training compute, ImageNet labels, checkpoint and inference hardware.

**CHECKED — source account or excerpt (pass 3):** ImageNet, large-scale GAN training and evaluation. [https://arxiv.org/abs/1809.11096](https://arxiv.org/abs/1809.11096)

## Historical

**NOT RETRIEVED — chronological record targets:** 2018 paper, releases and later applications.

**CHECKED — source account or excerpt (pass 3):** 2018 preprint. [https://arxiv.org/abs/1809.11096](https://arxiv.org/abs/1809.11096)


---

# S255 — Sora announcement and world-simulator research statement

## Public

**Coordinates:** OpenAI; February 15, 2024.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Generated video is framed as an approach to world simulation.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** OpenAI research statement February 15 2024, Brooks, Peebles and colleagues. [https://openai.com/index/video-generation-models-as-world-simulators/](https://openai.com/index/video-generation-models-as-world-simulators/)

## Operational

**NOT RETRIEVED — operational record targets:** Announcement, research report, examples and stated limitations

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Joint image/video diffusion on compressed spacetime patches; recaptioning, video continuation, interpolation and Minecraft-conditioned examples; up to minute video. [https://openai.com/index/video-generation-models-as-world-simulators/](https://openai.com/index/video-generation-models-as-world-simulators/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare promotional demonstrations with physics/temporal failure cases and later access conditions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Report explicitly excludes implementation details, describes qualitative evaluation and only intermittent permanence/interaction success; not proof of executable game rules. [https://openai.com/index/video-generation-models-as-world-simulators/](https://openai.com/index/video-generation-models-as-world-simulators/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Training/inference infrastructure, content policies and model access.

**CHECKED — source account or excerpt (pass 3):** Large-scale video data, captioner and prompt expansion; author demonstrations. [https://openai.com/index/video-generation-models-as-world-simulators/](https://openai.com/index/video-generation-models-as-world-simulators/)

## Historical

**NOT RETRIEVED — chronological record targets:** 2024 research release and subsequent product/model evolution.

**CHECKED — source account or excerpt (pass 3):** 2024 research announcement, not later Sora release. [https://openai.com/index/video-generation-models-as-world-simulators/](https://openai.com/index/video-generation-models-as-world-simulators/)


---

# S256 — Veo audiovisual generation experiments

## Public

**Coordinates:** Google DeepMind; 2025.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Moving imagery, speech and environmental sound become jointly synthesized outputs.

**Source leads:** The named artifact, creator, institution and publication in the coordinates and record targets below. No URL is asserted without a located record.

**CHECKED — source account or excerpt (pass 3):** DeepMind Veo 3.1 model page, benchmark update October 2025. [https://deepmind.google/models/veo/](https://deepmind.google/models/veo/)

## Operational

**NOT RETRIEVED — operational record targets:** Veo model documentation, prompts, sample clips and audio examples

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Joint audio-video generation, image conditioning and scene extension; 1,003 text-video and 527 audio-video prompt comparisons reported. [https://deepmind.google/models/veo/](https://deepmind.google/models/veo/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate audio/video mismatch, dialogue errors, continuity and supported controls.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Authors acknowledge short speech consistency and synchronization limitations; preference tests do not prove causal simulation; some model comparisons excluded. [https://deepmind.google/models/veo/](https://deepmind.google/models/veo/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Service access, compute, training data and safety/rights policies.

**CHECKED — source account or excerpt (pass 3):** MovieGenBench, VBench and internal comparisons, SynthID watermark. [https://deepmind.google/models/veo/](https://deepmind.google/models/veo/)

## Historical

**NOT RETRIEVED — chronological record targets:** Veo 2024/2025 versions and later releases.

**CHECKED — source account or excerpt (pass 3):** 2025 audiovisual generation model and subsequent 3.1 release evidence. [https://deepmind.google/models/veo/](https://deepmind.google/models/veo/)


---

# S257 — ImageBind

## Public

**Coordinates:** Meta AI; 2023.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Six modalities are mapped into a shared learned embedding space.

**Source leads (not all inspected):** [https://github.com/facebookresearch/ImageBind](https://github.com/facebookresearch/ImageBind)

**CHECKED — source account (pass 2):** PyTorch implementation binds image, text, audio, depth, thermal and IMU in a joint embedding. [https://github.com/facebookresearch/ImageBind/blob/main/README.md](https://github.com/facebookresearch/ImageBind/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Paper, checkpoints, multimodal retrieval examples and training relations

**CHECKED — source account (pass 2):** Feature extraction example loads text, vision and audio and compares representations across modalities. [https://github.com/facebookresearch/ImageBind/blob/main/README.md](https://github.com/facebookresearch/ImageBind/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate cross-modal retrieval failures and difference between embedding proximity and causal equivalence.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Shared embedding is not lossless translation or a complete representation of all modalities; retrieval/generation quality requires separate tests. [https://github.com/facebookresearch/ImageBind/blob/main/README.md](https://github.com/facebookresearch/ImageBind/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** GPU, paired datasets, preprocessing and model license.

**CHECKED — source account (pass 2):** PyTorch; example chooses CUDA if available; Windows audio may need soundfile. [https://github.com/facebookresearch/ImageBind/blob/main/README.md](https://github.com/facebookresearch/ImageBind/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 release, later multimodal model use.

**CHECKED — source account (pass 2):** README blob b18ea4d8af72b4ca0f2e66d89453505fc2698b90; associated 2023 paper. [https://github.com/facebookresearch/ImageBind/blob/main/README.md](https://github.com/facebookresearch/ImageBind/blob/main/README.md)


---

# S258 — NExT-GPT

## Public

**Coordinates:** 2023–24.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Any-to-any multimodal generation is organized through a language model and specialized decoders.

**Source leads (not all inspected):** [https://github.com/NExT-GPT/NExT-GPT](https://github.com/NExT-GPT/NExT-GPT)

**CHECKED — source account (pass 2):** NExT++ Research Center at NUS describes NExT-GPT as an any-to-any multimodal language model for text, images, video and audio. [https://github.com/NExT-GPT/NExT-GPT/blob/main/README.md](https://github.com/NExT-GPT/NExT-GPT/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Model diagram, adapters, training data, demos and code

**CHECKED — source account (pass 2):** 7b_tiva_v0 code, modality-blended batch sampler, instruction data, checkpoints and later data construction methods are listed. [https://github.com/NExT-GPT/NExT-GPT/blob/main/README.md](https://github.com/NExT-GPT/NExT-GPT/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate unsupported combinations, lossy conditioning and model dependency/version changes.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** README leaves expanding modalities unchecked on its roadmap; the stated arbitrary combinations do not establish universal translation or perfect control. [https://github.com/NExT-GPT/NExT-GPT/blob/main/README.md](https://github.com/NExT-GPT/NExT-GPT/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** LLM, image/audio/video decoders, GPU and licenses.

**CHECKED — source account (pass 2):** Released code, datasets and model weights; actual training resources not inspected. [https://github.com/NExT-GPT/NExT-GPT/blob/main/README.md](https://github.com/NExT-GPT/NExT-GPT/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** 2023 preprint, 2024 publication and implementation updates.

**CHECKED — source account (pass 2):** September 15, 2023 initial code, October 4 checkpoint, October 7, 2024 data/method release; blob eebb1d37c8a6241d6e4ecd13b99fc9b249eddf72. [https://github.com/NExT-GPT/NExT-GPT/blob/main/README.md](https://github.com/NExT-GPT/NExT-GPT/blob/main/README.md)


---

# S259 — Cosmos 3

## Public

**Coordinates:** NVIDIA; 2026 (prior register date).  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Omnimodal world modeling is described through perception, prediction and action.

**Source leads (not all inspected):** [https://research.nvidia.com/labs/cosmos-lab/cosmos3/](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)

**CHECKED — source account or excerpt (pass 3):** NVIDIA Cosmos 3 project identifies arXiv 2606.02800, 2026. [https://research.nvidia.com/labs/cosmos-lab/cosmos3/](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)

## Operational

**NOT RETRIEVED — operational record targets:** Technical description, model cards, evaluation and released weights if present

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** Shared multimodal architecture supports perception, generation, robot policy, forward dynamics from observations/controls and inverse dynamics from observed changes. [https://research.nvidia.com/labs/cosmos-lab/cosmos3/](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Verify actual release/date, availability and distinction between reported inverse dynamics and executable intervention.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Benchmark rankings developer-reported; generated future video and inferred actions do not establish actual physical execution. [https://research.nvidia.com/labs/cosmos-lab/cosmos3/](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Compute, robotics/simulation data, models and licensing.

**CHECKED — source account or excerpt (pass 3):** Model cards, code and technical report linked; hardware and deployment not tested. [https://research.nvidia.com/labs/cosmos-lab/cosmos3/](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)

## Historical

**NOT RETRIEVED — chronological record targets:** Cosmos model lineage and Cosmos 3 documentation.

**CHECKED — source account or excerpt (pass 3):** 2026 project record. [https://research.nvidia.com/labs/cosmos-lab/cosmos3/](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)


---

# S260 — Code-as-World

## Public

**Coordinates:** MirroS-Lab; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Observed sequences condition executable hypotheses about world behavior.

**Source leads (not all inspected):** [https://github.com/MirroS-Lab/Code-as-World](https://github.com/MirroS-Lab/Code-as-World)

**CHECKED — source account (pass 2):** README distinguishes pixel observations from the structures governing a physical world. [https://github.com/MirroS-Lab/Code-as-World/blob/main/README.md](https://github.com/MirroS-Lab/Code-as-World/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** README, world-code generation, execution/rendering loop and evaluation

**CHECKED — source account (pass 2):** Agentic simulation/verification yields executable physical representations; local inference and QuantiPhy evaluation instructions are supplied. [https://github.com/MirroS-Lab/Code-as-World/blob/main/README.md](https://github.com/MirroS-Lab/Code-as-World/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate underdetermined hypotheses, failed executions and judge access; compare equivalent observations under interventions.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** A model capable of reproducing observations may not uniquely identify underlying mechanisms; reported reasoning gains not independently reproduced. [https://github.com/MirroS-Lab/Code-as-World/blob/main/README.md](https://github.com/MirroS-Lab/Code-as-World/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Agent tools, simulation engine, model calls and benchmark data.

**CHECKED — source account (pass 2):** Separate 4B and 9B model weights and QuantiPhy dataset paths are documented. [https://github.com/MirroS-Lab/Code-as-World/blob/main/README.md](https://github.com/MirroS-Lab/Code-as-World/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Paper, repository revisions and related code-world-model approaches.

**CHECKED — source account (pass 2):** August 27, 2026 project announcement; README blob b07ce13033f8fa744baf2d5242a6a7b893272840. [https://github.com/MirroS-Lab/Code-as-World/blob/main/README.md](https://github.com/MirroS-Lab/Code-as-World/blob/main/README.md)


---

# S261 — GameReplica

## Public

**Coordinates:** September 2026 (prior register date).  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 3.

**REGISTER ONLY — inherited site statement:** Observation and intervention are proposed as evidence for hidden game mechanics.

**Source leads (not all inspected):** [https://arxiv.org/abs/2609.22308](https://arxiv.org/abs/2609.22308)

**CHECKED — source account or excerpt (pass 3):** Qiao, Tang, Li, Hao, She and Cao, GameReplica, submitted September 15 2026, revised November 16 2026 v2. [https://arxiv.org/abs/2609.22308](https://arxiv.org/abs/2609.22308)

## Operational

**NOT RETRIEVED — operational record targets:** Paper, tasks, environment observations, recovered programs and evaluation

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

**CHECKED — source account or excerpt (pass 3):** 125 instances from 25 games, five mechanism families and difficulty levels; isolated action/screenshot access, runnable replica and rule checklist; evaluation separates rules, implementation and visuals. [https://arxiv.org/abs/2609.22308](https://arxiv.org/abs/2609.22308)

## Subterranean

**OPEN — unresolved record / counter-record targets:** Verify release/date and inspect visual fidelity versus rule fidelity, intervention coverage and failed replicas.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 3):** Authors report best overall 71.6%, others 4–43%; all tested models score best on visual fidelity and lowest on rule consistency. Failure often arises during exploration, before coding; no independent replication. [https://arxiv.org/abs/2609.22308](https://arxiv.org/abs/2609.22308)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Game access, instrumented state, model compute and benchmark design.

**CHECKED — source account or excerpt (pass 3):** Container isolation, six models, five agent runtimes. [https://arxiv.org/abs/2609.22308](https://arxiv.org/abs/2609.22308)

## Historical

**NOT RETRIEVED — chronological record targets:** Paper versions, released artifacts if present and replication reports.

**CHECKED — source account or excerpt (pass 3):** September v1, November v2; retain revision distinction. [https://arxiv.org/abs/2609.22308](https://arxiv.org/abs/2609.22308)


---

# S262 — Apex GP

## Public

**Coordinates:** jolbol1/apex-gp; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** An agentic production repository is a site for reconstructing an iterative game-building run.

**Source leads (not all inspected):** [https://github.com/jolbol1/apex-gp](https://github.com/jolbol1/apex-gp)

**CHECKED — source account (pass 2):** Apex GP describes a Three.js F1-style racing game with code-generated content. [https://github.com/jolbol1/apex-gp/blob/main/README.md](https://github.com/jolbol1/apex-gp/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** README, agent logs, workbench, commits, cost/resource records and game captures

**CHECKED — source account (pass 2):** Builder subagents implement game; separate critics compare frames with reference games; PROCESS.md contains round-by-round account. [https://github.com/jolbol1/apex-gp/blob/main/README.md](https://github.com/jolbol1/apex-gp/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Verify dispatch counts, failed runs, human steering and attribution; distinguish claimed quality from played results.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Author reports final score 67.3/100 despite quality target 90; the score stopped improving. No independent critic replication or gameplay judgment here. [https://github.com/jolbol1/apex-gp/blob/main/README.md](https://github.com/jolbol1/apex-gp/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Agent harness, model budgets, browser tooling and hardware.

**CHECKED — source account (pass 2):** Reported 137 agents, 22 million tokens, 19.3 hours wall-clock, ten rounds. No network assets, models, textures or audio samples per README. [https://github.com/jolbol1/apex-gp/blob/main/README.md](https://github.com/jolbol1/apex-gp/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Initial prompt, successive production versions and final repository snapshot.

**CHECKED — source account (pass 2):** README blob 5ceabeb465c1e25fe299e2f7f76bc13473698316; PROCESS.md remains to inspect. [https://github.com/jolbol1/apex-gp/blob/main/README.md](https://github.com/jolbol1/apex-gp/blob/main/README.md)


---

# S263 — Contaminant Drifts

## Public

**Coordinates:** PAELEO; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Eleven source-video relationships are associated with playable encounters.

**Source leads (not all inspected):** [https://hartswf0.github.io/contaminant-jelly/current/drift/](https://hartswf0.github.io/contaminant-jelly/current/drift/) · [https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/DRIFTS.md](https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/DRIFTS.md)

**CHECKED — source account (pass 1):** DRIFTS.md reports eleven translations of cinematic references and a shared audiovisual archive. [https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/DRIFTS.md](https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/DRIFTS.md)

## Operational

**NOT RETRIEVED — operational record targets:** DRIFTS.md, levels.js, source/recorded gameplay pairs and player reel

**CHECKED — source account (pass 1):** The documentation describes a gesture-only bot at 640×360 reaching each end card without page errors, source-time retention for film frames, and a change from splat-only rendering to visible footage. [https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/DRIFTS.md](https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/DRIFTS.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate differences between design footage and actual game; distinguish unique mechanics from visual variants.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** The audit records 86 earlier levels, 70 playing substantially the same game. No page errors establish a functional check, not meaningful mechanical diversity or human enjoyment. [https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/DRIFTS.md](https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/DRIFTS.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Browser/WebGL, media loading, mobile controls and archival footage rights.

**CHECKED — source account (pass 1):** Browser media loading, shared texture atlas and gesture interaction are recorded production constraints. [https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/DRIFTS.md](https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/DRIFTS.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Historical versions, audit of repetitive levels and taxonomy revisions.

**CHECKED — source account (pass 1):** Blob SHA 36601ece13296fa169765f6de409cac57abb2280 (read during this turn). It documents historical version changes, not independently repeated playtests. [https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/DRIFTS.md](https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/DRIFTS.md)


---

# S264 — Contaminant Cineosis taxonomy

## Public

**Coordinates:** PAELEO; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** A provisional vocabulary of cinematic signs guides classification and proposed mechanics.

**Source leads (not all inspected):** [https://hartswf0.github.io/contaminant-jelly/](https://hartswf0.github.io/contaminant-jelly/)

## Operational

**NOT RETRIEVED — operational record targets:** taxa.js, source clips, taxonomy interface and level associations

**CHECKED — source account (pass 1):** The file separates body parameters (speed, reach, arms, sting, color) from a named mechanic and its steps. Species selection is related to the mechanic or cineosis type. [https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/taxa.js](https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/taxa.js)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate ambiguous labels, multi-sign footage and classification/mechanical mismatch.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** A distinct type label or changed body parameter does not alone establish a distinct played mechanic; comparison requires actual transitions and recordings. [https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/taxa.js](https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/taxa.js)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Media archive, indexing, browser presentation and production context.

## Historical

**NOT RETRIEVED — chronological record targets:** Taxonomy revisions, earlier levels and relationship to Deamer.

**CHECKED — source account (pass 1):** Blob SHA 3dd922a0d929e1f1308e2ccaaa529b15baa6898a. DRIFTS.md separately reports 45 signs, 16 type jars and 809 shots in the cineosis data. [https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/taxa.js](https://github.com/hartswf0/contaminant-jelly/blob/main/current/drift/taxa.js)


---

# S265 — Contaminant Film Matter

## Public

**Coordinates:** PAELEO; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Film samples are transformed into computational material behaviors.

**Source leads (not all inspected):** [https://hartswf0.github.io/contaminant-jelly/bonus/filmmatter.html](https://hartswf0.github.io/contaminant-jelly/bonus/filmmatter.html)

**CHECKED — source account (pass 2):** Film Matter, source blob df3323e17f20a2c6cc079b959d987843d8d125ee; page describes film as a sheet, water and sand. [https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/filmmatter.html](https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/filmmatter.html)

## Operational

**NOT RETRIEVED — operational record targets:** filmmatter.html, shader/simulation code, source media and interaction records

**CHECKED — source account (pass 2):** Source comments specify sampling each clip frame into a particle grid, with each particle retaining its pixel; a front-view tank and jelly movement supply the interaction. [https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/filmmatter.html](https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/filmmatter.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Test whether source-pixel lineage survives transformations; compare visual material metaphor with simulated behavior.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Pixel identity and material simulation are documented design choices, not evidence that the scene behaves as real fluid or granular matter. Runtime not independently tested. [https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/filmmatter.html](https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/filmmatter.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Browser/GPU, video sampling, input controls and source rights.

**CHECKED — source account (pass 2):** Touch steering in the tank plane and a tap pulse are described in source; browser graphics and clip availability condition operation. [https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/filmmatter.html](https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/filmmatter.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Experiment versions, SCION_FILMMATTER.md and related renderers.

**CHECKED — source account (pass 2):** Preserve this particular source revision and separate it from prior gallery versions. [https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/filmmatter.html](https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/filmmatter.html)


---

# S266 — Contaminant Jelly Orchestra

## Public

**Coordinates:** PAELEO; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Musical relationships are represented through creature performance.

**Source leads (not all inspected):** [https://hartswf0.github.io/contaminant-jelly/bonus/jellyorchestra.html](https://hartswf0.github.io/contaminant-jelly/bonus/jellyorchestra.html)

**CHECKED — source account (pass 2):** Jelly Orchestra, source blob 3cf4d3931b61611fae83b44a4ea33a53ee6ca241; the page identifies each animal with a sampled sound. [https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/jellyorchestra.html](https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/jellyorchestra.html)

## Operational

**NOT RETRIEVED — operational record targets:** jellyorchestra.html, sample manifests, timing and choreography definitions

**CHECKED — source account (pass 2):** Animals pulse with sound; archive film appears as particles and strips, with twelve visual treatments and a per-song constraint exception that can be disabled. [https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/jellyorchestra.html](https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/jellyorchestra.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare actual audio timing with creature movement; locate missing/uncleared samples and control limits.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The control switch is a proposed comparison instrument; no independent test of musical synchronization or biological accuracy was performed. [https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/jellyorchestra.html](https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/jellyorchestra.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Web Audio, browser gesture requirements, samples and performance resources.

**CHECKED — source account (pass 2):** Sound samples, browser audio, archive footage and creature rendering are separate dependencies. [https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/jellyorchestra.html](https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/jellyorchestra.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Earlier studio experiments, artist-swarm instructions and versions.

**CHECKED — source account (pass 2):** The code names earlier Bolas experiments as visual antecedents; the exact source revision identifies the present implementation. [https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/jellyorchestra.html](https://github.com/hartswf0/contaminant-jelly/blob/main/bonus/jellyorchestra.html)


---

# S267 — Donkey Water scene studies / Make Photo

## Public

**Coordinates:** PAELEO; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Cinematic references and executable scene reconstructions are compared.

**Source leads (not all inspected):** [https://hartswf0.github.io/make-photo/](https://hartswf0.github.io/make-photo/)

**CHECKED — source account (pass 2):** Field Expeditions index, source blob d1afed9ec378396cde37f316ff705387bd531771; lists Donkey Water, 2086 and the v5.2 character workbench. [https://github.com/hartswf0/make-photo/blob/main/index.html](https://github.com/hartswf0/make-photo/blob/main/index.html)

## Operational

**NOT RETRIEVED — operational record targets:** Scene videos, playable builds, geometry and photographic captures

**CHECKED — source account (pass 2):** The index describes playable water allocation, a 15-shader music-video audition, character close-ups and a screening room with synchronized lyrics and local media. [https://github.com/hartswf0/make-photo/blob/main/index.html](https://github.com/hartswf0/make-photo/blob/main/index.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate discrepancies between source/recording, character consistency, and repeatability of reconstructed camera paths.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Index statements about motion, skin continuity and water circuits are project claims; the six individual scene-study records and comparative gameplay captures still need retrieval. [https://github.com/hartswf0/make-photo/blob/main/index.html](https://github.com/hartswf0/make-photo/blob/main/index.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** WebGL, asset generation, terrain reconstruction and browser performance.

**CHECKED — source account (pass 2):** Terrain data, media assets and browser rendering are dependencies; the index advertises OGG, MP4/MOV and HLS delivery. [https://github.com/hartswf0/make-photo/blob/main/index.html](https://github.com/hartswf0/make-photo/blob/main/index.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Scene-study sequence, source prompts and repository revisions.

**CHECKED — source account (pass 2):** Keep the workbench v5.2, screening room and Donkey Water build as distinct artifacts rather than assuming their current versions are contemporaneous. [https://github.com/hartswf0/make-photo/blob/main/index.html](https://github.com/hartswf0/make-photo/blob/main/index.html)


---

# S268 — Abominable House deed bank

## Public

**Coordinates:** PAELEO; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Twelve deed modules are available through alternative ordered character assignments.

**Source leads (not all inspected):** [https://hartswf0.github.io/bolas/paeleo/abominable-house/live/player.html](https://hartswf0.github.io/bolas/paeleo/abominable-house/live/player.html)

**CHECKED — source account (pass 1):** The deed-bank page labels itself as a separate view of the Abominable House. [https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/player.html](https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/player.html)

## Operational

**NOT RETRIEVED — operational record targets:** live/player.html, deed definitions, cast selectors, audio and performance renders

**CHECKED — source account (pass 1):** The source contains a `drawShot(k,A,V,lt)` routine referring to a selected deed through DEEDS and ORDER, resetting a 1920×1080 drawing context. A link carries the same assignment to the film bank. [https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/player.html](https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/player.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish raw casting combinations from story constraints; identify missing performances and reusable modules.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** Inspectable rendering code establishes a production mechanism, not that every ordered pair was watched or independently evaluated. [https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/player.html](https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/player.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Browser execution, assets, animation systems and fictional-content conventions.

## Historical

**NOT RETRIEVED — chronological record targets:** Calvino source, SCION deed operations and version history.

**CHECKED — source account (pass 1):** Blob SHA 6c75d74356b402d93a822aa5bfec1dbfc3dda752. The parent index separately documents the twelve ordered pairs per deed. [https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/player.html](https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/player.html)


---

# S269 — Abominable House film bank

## Public

**Coordinates:** PAELEO; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** Combinatorial assignments become cinematic assemblies of deeds, memories and consequences.

**Source leads (not all inspected):** [https://hartswf0.github.io/bolas/paeleo/abominable-house/live/film.html](https://hartswf0.github.io/bolas/paeleo/abominable-house/live/film.html)

**CHECKED — source account (pass 1):** The index reports 12^12 = 8,916,100,448,256 raw assignments. It lists a 2:54 example with ID 5,885,051,002,576 and a 3:23 MCTS-selected example with ID 1,541,585,241,617. [https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/index.html](https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/index.html)

## Operational

**NOT RETRIEVED — operational record targets:** live/film.html, film-number mapping, ledger, MCTS settings and film records

**CHECKED — source account (pass 1):** The described assembly includes memory, transition, deed and consequence modules. The index reports an atlas of 6,030 films and an archive named Six Memos. [https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/index.html](https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/index.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Separate raw assignment count from admissible histories and actual rendered/inspected films; inspect selection criteria.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** Raw combinatorial assignments are not a count of separately produced films or validated stories. The page also distinguishes the constrained story space and search-selected examples. [https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/index.html](https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/index.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Browser, rendering modules, search compute and media assets.

## Historical

**NOT RETRIEVED — chronological record targets:** Calvino source, reconstruction desk, film bank revisions.

**CHECKED — source account (pass 1):** Index blob SHA e042b6b471212ef0fb48ee8508b05e33a9a9b6ed. Live film-page blob SHA ca2afae50ba3347baed8a418d336ade667e94cc8. [https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/index.html](https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/index.html)


---

# S270 — T ZERO

## Public

**Coordinates:** Abominable House; PAELEO; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 1.

**REGISTER ONLY — inherited site statement:** A deed can be held constant while alternative castings are inspected.

**Source leads (not all inspected):** [https://hartswf0.github.io/bolas/paeleo/abominable-house/live/film.html](https://hartswf0.github.io/bolas/paeleo/abominable-house/live/film.html)

## Operational

**NOT RETRIEVED — operational record targets:** T ZERO controls, deed bank, character assignments and underlying rules

**CHECKED — source account (pass 1):** The live source exposes a T ZERO control. Its embedded description says the current deed can be paused, the twelve assignments compared with probability/believability values, and a selection used to rewrite that deed. [https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/film.html](https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/film.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish alternate displays from actual branched histories and invalid canonical castings.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 1):** A changed assignment is not necessarily an admissible canonical story; record the original selection, rewritten state and any validation separately. [https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/film.html](https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/film.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Browser interaction, shared performance assets and state representation.

## Historical

**NOT RETRIEVED — chronological record targets:** Film-bank versions, deed enumeration and T ZERO documentation.

**CHECKED — source account (pass 1):** Blob SHA ca2afae50ba3347baed8a418d336ade667e94cc8; embedded references connect T ZERO with Calvino’s t zero and Castle of Crossed Destinies. The controls were read, not operated. [https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/film.html](https://github.com/hartswf0/bolas/blob/main/paeleo/abominable-house/live/film.html)


---

# S271 — By What Light

## Public

**Coordinates:** PAELEO; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Room, illumination and material traces are used to investigate situated knowledge.

**Source leads (not all inspected):** [https://hartswf0.github.io/2700-fa26/LAB%207%20-%20CLASSES/by-what-light/index.html](https://hartswf0.github.io/2700-fa26/LAB%207%20-%20CLASSES/by-what-light/index.html)

**CHECKED — source account (pass 2):** By What Light, source blob 1bcd44637f2e8f33e03084ce906e5f37d2fd6c6a; page extends the twelve-deed house with four parts derived from Knowles and Tenney. [https://github.com/hartswf0/2700-fa26/blob/main/LAB%207%20-%20CLASSES/by-what-light/index.html](https://github.com/hartswf0/2700-fa26/blob/main/LAB%207%20-%20CLASSES/by-what-light/index.html)

## Operational

**NOT RETRIEVED — operational record targets:** Film, scene definitions, visibility/ledger rules and observation examples

**CHECKED — source account (pass 2):** Documentation points to film-src/engine.js, dynamic programming with BigInt state counts and a MAP-Elites-style grid using exactitude, multiplicity and visibility axes. [https://github.com/hartswf0/2700-fa26/blob/main/LAB%207%20-%20CLASSES/by-what-light/index.html](https://github.com/hartswf0/2700-fa26/blob/main/LAB%207%20-%20CLASSES/by-what-light/index.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish cinematographic legibility from agent knowledge and actual player perception.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The page reports 5,462,981,741,978,763,773,743,437,712,768,106,496 unrestricted combinations and 3,790,040,669,283,834,371,506,176 after constraints. These are reported totals, not independently recalculated here. The million-film sampling account is distinct from exact counting. [https://github.com/hartswf0/2700-fa26/blob/main/LAB%207%20-%20CLASSES/by-what-light/index.html](https://github.com/hartswf0/2700-fa26/blob/main/LAB%207%20-%20CLASSES/by-what-light/index.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Light rig, room topology, character placement, browser/media playback.

**CHECKED — source account (pass 2):** Browser engine and recorded audiovisual film are separately addressable; lighting and witness visibility are represented in the design. [https://github.com/hartswf0/2700-fa26/blob/main/LAB%207%20-%20CLASSES/by-what-light/index.html](https://github.com/hartswf0/2700-fa26/blob/main/LAB%207%20-%20CLASSES/by-what-light/index.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Lab 7 films, House of Dust reference and House ledger.

**CHECKED — source account (pass 2):** The page explicitly links the earlier Abominable House counting apparatus and Calvino's Six Memos. Engine revision and test vectors remain retrieval targets. [https://github.com/hartswf0/2700-fa26/blob/main/LAB%207%20-%20CLASSES/by-what-light/index.html](https://github.com/hartswf0/2700-fa26/blob/main/LAB%207%20-%20CLASSES/by-what-light/index.html)


---

# S272 — Terrarium

## Public

**Coordinates:** PAELEO; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Conversational descriptions become proposed changes to persistent spatial arrangements.

**Source leads (not all inspected):** [https://hartswf0.github.io/terrarium/](https://hartswf0.github.io/terrarium/)

**CHECKED — source account (pass 2):** Terrarium index, source blob 68f2b9e715ec46e3e3003655dbddae140cf6e9be, describes language acquiring consequences. [https://github.com/hartswf0/terrarium/blob/main/index.html](https://github.com/hartswf0/terrarium/blob/main/index.html)

## Operational

**NOT RETRIEVED — operational record targets:** Scene state, prompt/action records, interface and intervention controls

**CHECKED — source account (pass 2):** Landing page specifies real-scale geographical terrain, interventions interrogated by world constraints, and normalization pressure from repeated driving trajectories. [https://github.com/hartswf0/terrarium/blob/main/index.html](https://github.com/hartswf0/terrarium/blob/main/index.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate failures of state persistence, normalization, reversibility and unsupported action.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Interface claims do not establish that the language interpreter, spatial constraints or reversal mechanisms operate in all cases; underlying implementations and execution traces need inspection. [https://github.com/hartswf0/terrarium/blob/main/index.html](https://github.com/hartswf0/terrarium/blob/main/index.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Browser, language-model access, world data and authorization.

**CHECKED — source account (pass 2):** Geographical data, scene rendering and interaction mechanisms condition the claimed world behavior. [https://github.com/hartswf0/terrarium/blob/main/index.html](https://github.com/hartswf0/terrarium/blob/main/index.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Prototype versions and implementation notes.

**CHECKED — source account (pass 2):** Index uses one list to publish work cards; this page revision is distinct from the actual state-transition implementations. [https://github.com/hartswf0/terrarium/blob/main/index.html](https://github.com/hartswf0/terrarium/blob/main/index.html)


---

# S273 — Oulipo Screening Room

## Public

**Coordinates:** PAELEO; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Formal constraints are used to organize computational cinema experiments.

**Source leads (not all inspected):** [https://hartswf0.github.io/bolas/paeleo/scion/oulipo/screening/](https://hartswf0.github.io/bolas/paeleo/scion/oulipo/screening/)

**CHECKED — source account (pass 2):** Oulipo Screening Room, source blob 019170fe7f42c66199b1eb1cb9474d9d04a9710e; identifies Oulipo, seventeen Ouxpo workshops, SCION and studio as distinct terms. [https://github.com/hartswf0/bolas/blob/main/paeleo/scion/oulipo/screening/index.html](https://github.com/hartswf0/bolas/blob/main/paeleo/scion/oulipo/screening/index.html)

## Operational

**NOT RETRIEVED — operational record targets:** Screening entries, constraints, operative prompts and film artifacts

**CHECKED — source account (pass 2):** A constraint is expressed as a crew instruction with a proof scene, acceptance procedure and independent roles. The page names Boucle-là as a reverse-order comic using a Daumier lithograph. [https://github.com/hartswf0/bolas/blob/main/paeleo/scion/oulipo/screening/index.html](https://github.com/hartswf0/bolas/blob/main/paeleo/scion/oulipo/screening/index.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Compare declared rule to visible execution; locate exceptions, failures and derivative references.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** The page reports two blind readers identified the hinge on the first round; underlying reader records are not independently inspected. A passed and failed work are presented side by side. [https://github.com/hartswf0/bolas/blob/main/paeleo/scion/oulipo/screening/index.html](https://github.com/hartswf0/bolas/blob/main/paeleo/scion/oulipo/screening/index.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Browser/player, media storage, generation/animation tools and rights.

**CHECKED — source account (pass 2):** Source material is credited to Rijksmuseum, CC0 according to page; verification of original accession and rights is a separate task. [https://github.com/hartswf0/bolas/blob/main/paeleo/scion/oulipo/screening/index.html](https://github.com/hartswf0/bolas/blob/main/paeleo/scion/oulipo/screening/index.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Oulipo source works, screening-room versions and related SCION experiments.

**CHECKED — source account (pass 2):** The website associates this programme with the Burning House and Threshold; distinguish author-stated artistic lineage from independently established archival history. [https://github.com/hartswf0/bolas/blob/main/paeleo/scion/oulipo/screening/index.html](https://github.com/hartswf0/bolas/blob/main/paeleo/scion/oulipo/screening/index.html)


---

# S274 — SCION operator library

## Public

**Coordinates:** PAELEO; 2026.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Creative procedures are represented as reusable instructions for organizing production.

**Source leads (not all inspected):** [https://hartswf0.github.io/bolas/paeleo/scion/operator.html](https://hartswf0.github.io/bolas/paeleo/scion/operator.html)

**CHECKED — source account (pass 2):** Animation Swarms, source blob c557bd5aa9647d4c55a8ab1f17eac26cd0649c4c; the page embeds an indexed array of standalone studio prompts. [https://github.com/hartswf0/bolas/blob/main/paeleo/scion/operator.html](https://github.com/hartswf0/bolas/blob/main/paeleo/scion/operator.html)

## Operational

**NOT RETRIEVED — operational record targets:** Operator cards, system prompts, outputs, critique loops and revision records

**CHECKED — source account (pass 2):** The searchable library includes titles, family, lineage and prompt text; the first entry refers to Terry Gilliam and a 1974 BBC cutout demonstration. [https://github.com/hartswf0/bolas/blob/main/paeleo/scion/operator.html](https://github.com/hartswf0/bolas/blob/main/paeleo/scion/operator.html)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Distinguish an available textual instruction from an executed capability; locate contradictory or duplicated operators.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** A reusable written instruction is not evidence that every named swarm has been independently executed. Historical lineage, actual proof scenes and evaluation records must be checked separately. [https://github.com/hartswf0/bolas/blob/main/paeleo/scion/operator.html](https://github.com/hartswf0/bolas/blob/main/paeleo/scion/operator.html)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Agent harnesses, context, external tools, budgets and repository permissions.

**CHECKED — source account (pass 2):** HTML and embedded JSON provide a distribution substrate; tool and model availability govern possible execution. [https://github.com/hartswf0/bolas/blob/main/paeleo/scion/operator.html](https://github.com/hartswf0/bolas/blob/main/paeleo/scion/operator.html)

## Historical

**NOT RETRIEVED — chronological record targets:** Early SCION prompts, operator library and subsequent experiments.

**CHECKED — source account (pass 2):** Preserve the prompt library's particular source revision; later screen and operator updates may change the collection. [https://github.com/hartswf0/bolas/blob/main/paeleo/scion/operator.html](https://github.com/hartswf0/bolas/blob/main/paeleo/scion/operator.html)
