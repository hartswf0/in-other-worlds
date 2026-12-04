#!/bin/sh
# Rebuild the film. Needs: the twenty reference crops as r01.png..r20.png in $1, a static server on :8765 at the repo root, ffmpeg, node + playwright.
set -e; cd "$(dirname "$0")"
[ -n "$1" ] && python3 prep.py "$1" ..
node score.js > score.json
python3 audio.py score.json /tmp/two-worlds.wav
node render.js film /tmp/two-worlds-silent.mp4
ffmpeg -y -loglevel error -i /tmp/two-worlds-silent.mp4 -i /tmp/two-worlds.wav -c:v libx264 -pix_fmt yuv420p -crf 25 -preset slow -c:a aac -b:a 160k -movflags +faststart ../film.mp4
node check.js > ../invariants.json
