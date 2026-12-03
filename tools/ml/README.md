# Model runs

These scripts were run once, by hand, on CPU, with `@huggingface/transformers` 4.3 (ONNX Runtime) in Node 22.
The site build does not run them; it reads what they left behind.

| Script | Model | Output |
|---|---|---|
| `clip.mjs` | CLIP ViT-B/16 (`Xenova/clip-vit-base-patch16`) | image and prompt vectors, kept in `research/visual/clip.json` |
| `sam.mjs <part> <of>` | SAM 2.1 hiera-small (`onnx-community/sam2.1-hiera-small-ONNX`) | first-pass masks from a point grid, `seg/Vnnn.bin` + `.json` |
| `refine.mjs jobs.json <part> <of> [dir]` | same | second pass: one crop per mask, box + interior point |
| `clipseg.mjs` | CLIP ViT-B/16 | a vector for every segment crop, and for the word groups in `vocab.json` |

Order: `npm i @huggingface/transformers`, then `sam.mjs`, then `python3 tools/segment.py pack|jobs|crops`, `refine.mjs`, `clipseg.mjs`,
`python3 tools/segment.py cut|motifs|motifcut|atoms|check`. Work files (`seg/`, `ref/`, `crops/`) are large and are not kept in the repository.
Run the scripts from a working directory that holds `node_modules`; they write beside themselves.
