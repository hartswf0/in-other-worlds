#!/bin/sh
# rerun the whole cell: frames and audio go to ../../sources/lift (git-ignored)
set -e; cd "$(dirname "$0")"
python3 01_measure.py && python3 02_segment.py && python3 03_measure_contours.py && python3 04_render.py && python3 05_sound_encode.py && python3 06_state_proof.py
