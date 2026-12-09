# cineosis/ — the archive films in the Cineosis Lab shape, and TEXAL as an editing operator

Language: STE-style controlled English (not certified ASD-STE100).

## What is here

| File | Content |
|---|---|
| `shots.json` | 101 shots from 10 Sound & Vision films. Shape: `cineosis-lab/lab/DATA_CONTRACT.md`, with added fields `rights`, `source_item`, `collections: ["archaive-nisv"]`. |
| `thumbs/`, `strips/` | One mid-shot frame and one 8-frame strip for each shot. Archival frames, not synthetic. |
| `clip.json` | CLIP image vectors (ViT-B/16) for the 101 mid-shot frames. |
| `signs.json` | Number, symbol and name of the 45 Cineosis signs. Copied from `cineosis-lab/lab/lab-data.json`. |
| `operator.js` | TEXAL and the PERMUTA candidate as operators over shots. Exports a `cineosis-edl/1` file. |
| `index.html` | The instrument: matrix, cuts, shot wall, playback from the archive server, EDL export. |
| `tests/run_tests.mjs`, `test_results.json` | 8 tests and 1 measurement. |

## Method (the same steps as the Cineosis Lab)

1. **Cut.** `tools/cineosis_ingest.py`: ffmpeg scene detection, threshold 0.30, minimum 0.8 s, black leader removed. No person checked the cuts.
2. **Look.** One frame at the middle of each shot. Palette, luminance, saturation.
3. **Label.** `tools/clip_shots.mjs`: CLIP gives the top three of the 20 Cineosis subjects, and a scale. Prompts are the same as in `cineosis-lab/lab/analyze.py`.
4. **Point to signs.** For each of the 45 signs, a text prototype from the grounding files (`shot_criteria` and `queries`). Affinity = softmax(100 · cosine). No read exemplars. This is a pointer. It is not a reading.
5. **Operate.** A TEXAL section takes a class of shots as its list of alternatives. The 1976 rule chooses. The result is an EDL.

Differences from the Cineosis Lab: CLIP ViT-B/16 (ONNX) here, ViT-B/32 (OpenCLIP, LAION) there. The vectors are not comparable between the two sets. No person has read a shot here.

## How to load this into the Cineosis Lab

The lab was not changed. To add the collection: append `shots.json → shots` to `lab-data.json → shots`, copy `thumbs/` and `strips/`, and run `lab/analyze.py` and `lab/affinity.py` again so that all vectors come from one model. The EDL from this page uses the lab's `cineosis-edl/1` format, with one added block `operator`.

## Rights

63 shots come from films that the archive marks "Free of known copyright restrictions". 38 shots come from films under CC BY-SA. Each shot keeps its licence and attribution. A rendered cut that uses a CC BY-SA film is CC BY-SA. The page stores no film. It plays from `peertube.beeldengeluid.nl`.

## Run

```bash
node tests/run_tests.mjs
```

The page imports modules. It needs a static HTTP server at `archive-lab/`.
