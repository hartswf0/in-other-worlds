#!/bin/sh
# Rebuild cell chorus from the score. Needs cells/as-it-was (kit), cells/let-go/layers, cells/other-bodies/layers + engine.json.
set -e; cd "$(dirname "$0")"
python3 01_corpus.py && python3 02_seed_search.py && python3 03_render.py && python3 04_sound.py
ffmpeg -v error -y -framerate 24 -i ../../../sources/chorus/frames-out/%04d.png -i ../../../sources/chorus/sound.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -preset slow -c:a aac -b:a 128k -shortest ../scene.mp4
cp ../scene.mp4 ../clip.mp4
python3 05_proof.py && python3 06_pack.py
