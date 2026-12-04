#!/bin/sh
# rerun: needs sources/cover/src/NNNN.png (ffmpeg -i CLIP -vsync 0 src/%04d.png) and sources/cover/loc/02577u.tif (LoC master, see ledger)
set -e; cd "$(dirname "$0")"
python3 01_measure_contract.py && python3 02_render.py && python3 03_sound_encode.py && python3 04_proof_ledger.py && python3 05_sheet.py
