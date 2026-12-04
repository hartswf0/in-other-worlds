#!/bin/sh
# Rebuild cell look-in from the archive files. Needs python3 (numpy, cv2), ffmpeg.
cd "$(dirname "$0")" || exit 1
python3 make_index.py && python3 render.py && python3 sound.py && sh encode.sh && python3 proof_tests.py && python3 export_layers.py
