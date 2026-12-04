#!/bin/sh
# Rebuild cell world-otherwise from the cell-1 kit. Needs python3 (numpy, cv2, PIL) and ffmpeg. cells/as-it-was must be built first.
set -e
cd "$(dirname "$0")"; S=../../../sources/world-otherwise; mkdir -p $S
python3 01_render.py
python3 03_sound.py > /dev/null
ffmpeg -v error -y -framerate 24 -i $S/frames-out/%04d.png -i $S/sound.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -preset slow -c:a aac -b:a 128k -shortest ../clip.mp4
cp ../clip.mp4 ../scene.mp4
python3 02_strips.py > /dev/null
python3 04_proof.py
