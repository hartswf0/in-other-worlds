#!/bin/sh
# Rerun the cell. Needs sources/press/src/%04d.png (ffmpeg -i <clip> sources/press/src/%04d.png) and sources/press/cand{B,C,D}.json (the looked-at candidate lists).
# contract.json (r0) and contract-r1.json are frozen and is not rewritten (01_contract.py refuses if it exists).
cd "$(dirname "$0")" && python3 02_prints.py && python3 03_panels.py && python3 04_render.py && python3 05_sound_encode.py && python3 06_test.py && python3 08_b51_note.py && python3 07_ledger.py
