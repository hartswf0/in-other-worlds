#!/bin/sh
# rebuilds the cell from the archive cache: frames -> cut-outs -> trace -> picture -> control -> endings -> sound -> proof
cd "$(dirname "$0")" && sh extract.sh && python3 cut.py && python3 scene.py trace && python3 scene.py render && python3 scene.py control \
 && python3 scene.py endings && python3 sound.py && python3 verify.py && cp ../clip.mp4 ../scene.mp4
