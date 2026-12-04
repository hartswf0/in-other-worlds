#!/bin/sh
# Rebuild cell 1 from the archive clip. Needs python3 (numpy, cv2, PIL) and ffmpeg.
set -e
cd "$(dirname "$0")"; CARD=../../..; S=$CARD/sources/as-it-was
mkdir -p $S/raw
[ -f $S/raw/0001.png ] || ffmpeg -v error -y -i /home/user/hartswf0/cineosis-lab/lab/clips/55c605ed-9ddd-563f-89b4-acf69aaed8f6.mp4 $S/raw/%04d.png
python3 01_cut_diver.py; python3 02_cut_rest.py; python3 03_kit.py; python3 03b_pack.py; python3 04_render.py; python3 05_sound.py
ffmpeg -v error -y -framerate 24 -i $S/frames-out/%04d.png -i $S/sound.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -preset slow -c:a aac -b:a 128k -shortest ../scene.mp4
cp ../scene.mp4 ../clip.mp4
python3 06_proof.py
