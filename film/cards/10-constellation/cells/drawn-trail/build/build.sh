#!/bin/sh
# Rebuild cell drawn-trail from decoded source frames (sources/drawn-trail/{mk,fire,child,cop}/ and *.wav; ledger derivation step 1).
set -e; cd "$(dirname "$0")"; S=../../../sources/drawn-trail
python3 cut_hand.py >/dev/null; python3 cut_pieces.py >/dev/null
python3 render.py; python3 trail.py; python3 trail.py --replay; python3 sound.py >/dev/null; python3 checks.py
ffmpeg -v error -y -framerate 24 -i $S/frames-out/f_%04d.png -i $S/sound.wav -c:v libx264 -pix_fmt yuv420p -crf 17 -preset slow -c:a aac -b:a 160k -shortest ../clip.mp4
