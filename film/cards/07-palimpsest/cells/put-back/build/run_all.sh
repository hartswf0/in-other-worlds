#!/bin/sh
# Rerun the cell (r1). Needs sources/put-back/frames-src/%04d.png (ffmpeg -i <POTTERY clip> frames-src/%04d.png).
# measure.py only after predictions.json is frozen; measure_r2.py only after predictions-r2.json is frozen (S198). Neither rewrites state/miss.json.
cd "$(dirname "$0")" && python3 measure.py && python3 plate.py && python3 matte.py && python3 measure_r2.py && python3 render_r1.py && python3 sound_r1.py && \
ffmpeg -v error -y -framerate 24 -i ../../../sources/put-back/frames-out-r1/%04d.png -i ../../../sources/put-back/sound.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -preset slow -c:a aac -b:a 128k -shortest ../clip.mp4 && python3 proofs_r1.py
