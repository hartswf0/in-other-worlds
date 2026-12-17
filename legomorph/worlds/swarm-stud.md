# Executable Stud — live typed joints

## Collector diagnostic
- Abandoned objective: a universal skin for sites; a visually plausible brick whose function is fixed to its original document.
- Novelty bait: a train arrives, a film cuts, a field records. They all have time and events, but those are not the same kind of time. A connector should disclose causality and dimensional units.
- Deceptive step: a film clock of 20.26 seconds is numerically legal JavaScript, yet cannot mean a 0–1 railway phase. Identical electrical-looking studs shouldn't physically fit. Refusal is a positive part of the language. Two simple conversion pieces (milliseconds to seconds, seconds to normalized 24-minute-film phase) make the deformation explicit.
- Branch: the connector is the program. The stations remain independently playable. Move the wire, rather than re-rendering an entire page.

## Three specimen provenance
1. [The Fork railway](https://github.com/hartswf0/the-fork/blob/main/RAILWAY%20GAME/railway-full-integration.html) blob a582d6315dda8b706211e719e3b3f85d26286ea8. Track radius 15 at lines 1228–1234; 45m/9×9 5m grid conversion 1769–1785; grid integration 1787–1815; junction guard and collision pause 2119–2152, resume 2185–2203; wraparound moving train and car position 4842–4903. Adapted to top-down studs, one circle, user-placeable junction entities and a crank/run control. No API/LLM negotiation reproduced. A direct input is kept distinct from a native collision event.
2. [WYGWYL source](https://github.com/hartswf0/cineosis-lab/blob/main/lab/wygwyl.html) blob f8e9c727fa7eb80d8e51c7334e8a55a763f6153c. Film duration 1440.07 at line 127; video clock and selected patch lookup 129–133 and 185–199; preserved clock on cut change 200–221; transport 228–233. Actual [suite patch manifest](https://hartswf0.github.io/cineosis-lab/lab/wygwyl/cuts/suite/patches.json) supplies P002, P023, P035, P104 with real t0/t1 and clip in/out. The four source clips are actual MP4s, not simulated video:
   - P002: 19.319–29.750 / clip 1.8–12.231; clips/1b7b7e74-43c1-5b79-99b5-f444fbaf6b58.mp4
   - P023: 204.684–214.108 / clip .8–10.224; clips/95f7caf3-000b-507c-b163-c862aece09e2.mp4
   - P035: 304.089–313.638 / clip 19.8–29.349; clips/5359c639-069f-52aa-a83a-2e30767be26f.mp4
   - P104: 874.01–882.289 / clip 5.3–13.579; clips/575666be-a572-5c04-8c0f-74c559de2da7.mp4
   All four HEAD requests on https://hartswf0.github.io/cineosis-lab/lab/ returned 200 video/mp4 and access-control-allow-origin *. Actual P002 875,867 bytes, ffprobe duration 13.013013s. Browser decodes native video and samples moving 40×27 studs from the frame; actual cut and seek operations, not screenshots. Muted by default. The excerpts are discontinuous sources and omit the narrated finished film; the complete release is linked. No promise of network/media availability. Gaps seek to nearest available patch; errors show an explicit unavailable state and metadata clock, never present artificial pixels as archive footage.
3. [Unsettled Atlas Field](https://github.com/hartswf0/unsettled-atlas/blob/main/field-of-unsettled-coordinates-mobile-time-map.html) blob 53af1c494720e4f8933e79738e60e46485c98402. Seven threshold coordinates lines 416–424, zones 426–432, path and six sensor positions 752–766, active elapsed clock and event trace 825–850, questionArrangement 912–918, observation placement 983–988, spatial interaction 1039–1065. Actual positions rendered into 576 terrain studs (adapted visual and sampled field, not full 3D original). Observe records a location/time; questioning changes normalization by -18/+9; pause excludes halted time; input fraction changes normalization. No claim full terrain/agent or event log conversion.

## Four dimensional contracts
Pulse event · phase [0,1] · seconds · milliseconds. A cable has one source and one destination; currently one writer per input, one cable per source. Replugging removes old compatible cable; refusal retains current connections. Explicit converter bricks preserve dimensions. Same-transaction feedback revisits are arrested, and a bounded delivery budget prevents immediate runaway; this is an event graph, not a theorem about delayed cycles. Native media and clocks stay autonomous. The semantic data travels along cables, not by painting a switch over a website.

## Tested browser trace, local
Playwright headless Chromium actually decoded downloaded source clip bytes, routed from exact verified archive URL in browser; network routing used for repeatable verification, not a mock video. P002 native duration 13.013013, video readyState 4; source time advanced 19.319→20.066729 on Play.
- Film seconds directly into rail phase: refused, refusal count 1.
- Click film seconds → ÷1440.07 in, output phase → rail scrub: live rail phase 0.01406537043338174; clock-derived expected 0.014065370433381711.
- Detach that input; crank until actual grid junction: rail hit (7,4) → next actual patch P023 → question arrangement. Film index 0→1; field contested true.
- Physical pointer drag field observation stud to rail resume: connection formed; Observe places mark and resumes paused train.
- 390×844 mobile no horizontal overflow; no page errors. All four actual media HEAD verified. Local route only in test; published HTML uses absolute verified original media URLs.

## Divergent seeds
- Measurement as a brick: a conversion appears only where physically inserted. Wrong dimensionality is a tangible rejection.
- Event as transport: a rail arrival is not a frame time yet can cause a film cut; the cut is not a survey but can question a field.
- What if the direction of a stud could be reversed, but the data could only flow once?
- What if the cable's physical length were stateful latency, and a queue could be stacked out of smaller parts? 
- What if a paused field clock could be a portable instance rather than an integer?
- What if link failure were collectible physical residue, not an error to suppress?
