# MIGRANT — ecology swarm (independent stepping stone)

**Hypothesis:** an executable unit is not merely portable. It lives because three different habitats feed it, each providing something the others cannot produce. A single physical seed travels between a game, film, and information-rich 3D field. Rearrangement of its habitat can repair a broken relationship, not merely change aesthetics.

Launch `swarm-ecology.html` on the swarm hub; no iframe, React, or unverified portfolio-wide conversion claims. World is a single canvas with native buttons embedded as plates. Tap seed/causeway then destination, or drag them; click and drag film strip to directly seek; Run/Pause controls railway. The animation is the active simulation, not a recorded interface.

## Three verified source specimens

| Source file (fetched exact) | Source behavior preserved/adapted |
|---|---|
| [Railway Full Integration](https://hartswf0.github.io/the-fork/RAILWAY%20GAME/railway-full-integration.html) – blob `a582d6315dda8b706211e719e3b3f85d26286ea8` | Lines 1769–1813 map a 45m × 45m world to 9×9 cells and check current train location. Lines 2053–2124 store occupancy and trigger a junction only on a first contact. Lines 2129–2163 pause at collision and record observer context. Lines 2186–2207 switch track and release/resume. Adaptation: original world-space-to-grid math and collision gate; rectangular rail route is an independent specimen rather than the original circular game; field return permission resumes it. |
| [WYGWYL](https://hartswf0.github.io/cineosis-lab/lab/wygwyl.html) – blob `f8e9c727fa7eb80d8e51c7334e8a55a763f6153c` | Lines 119–133 define time, binary search over patches and source resolution; 168–199 position actual shots on a proportional strip and seek; 228–241 provide direct strip and keyboard controls. Includes all 169 actual suite patches with their id, time, chapter, film, title, text/codes, clip and thumb metadata extracted from [lab/wygwyl/cuts/suite/patches.json](https://github.com/hartswf0/cineosis-lab/blob/main/lab/wygwyl/cuts/suite/patches.json), blob `017471dd17c05f0f8ee7ebebb0055a4e8aceb7e4`. Strip is functional: selecting it sets binary-searched patch; carries the exact shot object only when a charged seed meets it. A 30×12 stud relief is constructed from the decoded video/thumbnail pixels via Canvas readback. Actual video path verified for P002 `https://hartswf0.github.io/cineosis-lab/lab/clips/1b7b7e74-43c1-5b79-99b5-f444fbaf6b58.mp4` HTTP 200, content-type video/mp4, CORS *; its matching thumbnail HTTP 200 JPEG. Other clip/thumb URLs directly follow the manifest, but were not all verified. |
| [Field of Unsettled Coordinates](https://hartswf0.github.io/unsettled-atlas/field-of-unsettled-coordinates-mobile-time-map.html) – blob `53af1c494720e4f8933e79738e60e46485c98402` | Lines 540–556 implement segment geometry and nearPath; lines 752–766 define 13 actual path segments, site creation and six sensors. These world points are mapped into a small field without substituting generic towers. Lines 825–839 implement elapsed time and bounded trace; 977–988 place a public annotation and record operation. Adaptation uses the actual segment projection/nearPath rule, adds one detachable causeway as a live edge, and places a source-identified observation with timestamp and shot ID. Not the full 3D game. |

## Play: test a genuine dependency, not a visual analogy

1. Run: blank `GROVE-01` seed occupies rail cell (1,7). When a train reaches the same cell, collision pauses the train and charges the seed (pulse).
2. Drag the golden seed to the film strip. It becomes shot-bearing (rose). A strip tap alone can seek but does not carry any metadata to the field. The film can play the actual clips as a stud mosaic; left-most playable shot P002 begins at 19.319 seconds.
3. Drag the seed to open ground in the field. If it is outside the source paths' nearPath, the annotation is not made, the train stays stopped and the same shot survives in the seed. **This is the counterexample:** a data-bearing brick has no public meaning without a substrate that can route it.
4. Drag the brass causeway from the lower-right dock onto the stranded seed. A connection to the nearest actual path (up to 20m) is computed, forming a new segment; coupling is evaluated again. If connected, the field creates an observation. A return runner moves the same seed to the junction and resumes the train. The next collision starts another circuit. If the path is beyond 20m, the causeway refuses, so there is no fake receipt.
5. Instead move a shot-bearing seed directly onto an existing path; it deposits without the causeway. Drag the blank seed off the track and collision will no longer occur, another non-visual consequence of assembly.

## Limits

Independent experimental topology, not full converted pages. The source 3D world is sampled in its actual paths and sensor coordinates, projected to a small 2D tactile map. Film shots with no local clip available remain meaningful metadata and thumbnail samples; full film remains available at its original viewer. Frames are physically quantized by the visual algorithm, not reconstructed as individually modeled objects in an LDraw library. The ecology state, topology, released train and annotated shot are actual executable data; not output of a hidden page. All 169 shot records come from one real cut, no source audit of the other 359 repositories. No restoration/upload to the original sites. No promise of cross-origin codecs beyond the tested clip; if the media request fails, source-linked metadata remains.

## Browser proof (headless Chromium, mobile-size viewport 420×880)

Test used actual pointer events on the canvas and native Run button, not direct mutation of state. The exact 856KB P002 MP4 and matching thumbnail were downloaded from the verified HTTP 200 source and served to the test's intercepted source URL with original MIME types/CORS to avoid flaky network in headless mode. Native video decoder reported readyState 4, paused=false, advancing currentTime (0.90 → 3.79s), and actual pixel readback available. Clip-relative exact in/out time positioning remains best-effort, while selection and transmitted `t0` are exact.

- Rail junction (1,7), `phase=pulse`, running=false.
- Actual strip pointer-drop selected P002, `phase=shot`, manifest shot at 19.319s.
- Field point (11,30): rejected, annotations=0, returns=0, seed unchanged; logged “Off-path deposit refused.”
- Moved causeway to the same point: computed distance 8.8m; network changed; annotations=1, phase=return (runner).
- 1.75 seconds later: seed at initial junction, phase=blank, returns=1, running=true, annotations=1. Zero pageerrors. Visual inspection of mobile screenshot showed the sampled moving film strip and actual terrain repaired by causeway.
