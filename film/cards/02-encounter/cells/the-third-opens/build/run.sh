#!/bin/sh
# rebuilds the cell from the archive cache and cell 2's mattes (../who-is-in-front/layers). About 5 minutes. r1 (repair): clip-r0.mp4 is the failed first version, kept.
cd "$(dirname "$0")/.." || exit 1
python3 build/scene.py cut && python3 build/scene.py trace && python3 build/scene.py render && python3 build/scene.py render --control-nolens \
 && python3 build/sound.py && python3 build/verify.py && cp clip.mp4 scene.mp4 && python3 build/ledger.py
