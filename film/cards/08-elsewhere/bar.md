# Card 08: the frozen bar, run as scripts (S273)

Made by `build/bar.py` on `film.mp4` (repair r1). Nothing here was watched at speed or heard. No fresh reader was run by the editor.

| id | label | result | passes |
|---|---|---|---|
| B1 | unknown (reader part) / measured (type part) | No fresh reader was run by the editor (no tool to start one). Type: first seen in decoded frame 1248; planned from frame 1248 = 52.00 s; no cell or editor code draws type earlier (structurally verified). | not decided here |
| B2 | measured (i, iii by the cells, cited; ii by the editor on its own frames) | push 1 max 5.0 px, film ends at shutter 1.5, control max 0.0263; toddler stays at least 67.74 world px below the rim; hand tip 104.5 world px inside the rim; dot as cell drift. Reader: unknown. | True |
| B3 | measured | raw frames failing: 0 of 1195 stage frames; decoded H.264 frames with any non-paper pixel: 371 (max 15 px); least camera D 1000.0; dot radius values [15.568] | True |
| B4 | structurally verified | cuts only; exceptions listed in bar.json | not decided here |
| B5 | measured | raw last frame diff 4.013, decoded 4.245; dot centre [221.28, 113.11], radius 13.78 (card [221.3, 113.1], 13.9); type first seen at frame 1248 | True |
| B6 | measured (sizes) / unknown (reading) | toddler [367, 415] px high for 3.5 s; arm with earth [296, 324] px high (a third is 320); reading unknown | not decided here |
| A1 | measured (decoded AAC track; not heard) | lowest 100 ms level -52.6 dBFS; longest run below -50 dB 0.2 s; repeated 1 s stretches before the tones: 0 | True |
| A2 | measured | 15 shots; over 5 s besides the approach: [{'shot': '3 WIDE: four pushes carry the shelf down the rail;', 's': 6.58}, {'shot': 'H2: the hand goes into the opening and is cut wher', 's': 5.42}, {'shot': 'opening empty 36 frames, then one ochre dot, whole', 's': 5.25}] | False |
| A3 | measured | 960 x 960, 24/1 fps, 56.000000 s, 4733901 bytes; folder outside .gitignore 49.2 MB | True |
| A4 | measured by cell drift on its own frames, cited; the path and tones are unchanged in r1 | cited from cell drift: {'x': 0.4043, 'y': 0.6035, 'ratio': 1.4928, 'within_3_percent_of_1_5': True, 'how': 'dot centroid tracked in 252 rendered frames (frames-proof, CARD station); frame-to-frame velocity, Hann window, FFT, largest peak above 0.15 Hz', 'evidence': 'measured'} | not decided here |
