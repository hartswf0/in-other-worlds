#!/bin/sh
# Rebuild the house cell. Needs sources/house/tv/%04d.png (ffmpeg -i clip 5c34a4f6), sources/house/rooms/<id>/%04d.jpg (scale 320:240),
# sources/house/rooms/<id>.wav and sources/house/tv.wav (mono 48 kHz); see ledger.json derivations for the exact commands.
set -e; cd "$(dirname "$0")"
python3 score.py && python3 tour.py && python3 score.py --verify && python3 cutouts.py && python3 scene.py && python3 finish.py
