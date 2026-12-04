#!/bin/sh
# Rebuild cell let-go (needs cells/as-it-was built first: its kit.json, trace.json, layers and sources/as-it-was/frames-out).
cd "$(dirname "$0")" && python3 sweep.py && python3 render_scene.py && python3 sound.py && python3 proof.py && \
S=../../../sources/let-go && ffmpeg -v error -y -framerate 24 -i $S/frames-scene/f%04d.png -i $S/scene.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 128k -shortest ../clip.mp4 && cp ../clip.mp4 ../scene.mp4
