#!/bin/sh
# Rerun the whole cell. Needs sources/put-back/frames-src/%04d.png (ffmpeg -i <POTTERY clip> frames-src/%04d.png).
# measure.py must only ever be run after predictions.json is frozen (S198).
cd "$(dirname "$0")" && python3 measure.py && python3 plate.py && python3 matte.py && RING=min python3 render.py && python3 count_line.py && python3 proofs.py && python3 sound.py && \
ffmpeg -v error -y -framerate 24 -i ../../../sources/put-back/frames-out/%04d.png -i ../../../sources/put-back/sound.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -preset slow -c:a aac -b:a 128k -shortest ../clip.mp4
