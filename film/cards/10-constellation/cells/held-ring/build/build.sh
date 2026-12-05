#!/bin/sh
# rebuilds the cell from sources: cut-outs, package, frames, sound, proofs, clip, sheet. Run from anywhere.
set -e; cd "$(dirname "$0")/.."; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
S=../../sources/held-ring
[ -d $S/fr_ant ] || { mkdir -p $S/fr_ant; ffmpeg -v error -y -i /home/user/hartswf0/cineosis-lab/lab/clips/34d15d69-16f4-51f9-8166-c99985c123cf.mp4 -start_number 0 $S/fr_ant/%04d.png; }
[ -f $S/haul.wav ] || ffmpeg -v error -y -i /home/user/hartswf0/cineosis-lab/lab/clips/34d15d69-16f4-51f9-8166-c99985c123cf.mp4 -vn -ac 1 -ar 48000 $S/haul.wav
# layers/child, halt, mark were cut by build/cut.py in r0 (it needs cells/four-sheets and drawn-trail sources) and tightened once by build/cut_fix.py;
# they are kept as cut. Only the hauler is re-cut here.
python3 build/cut_haul.py
python3 build/render.py all
python3 build/sound.py
python3 build/proofs.py > build/proofs.log
ffmpeg -v error -y -framerate 24 -i $S/frames-out/%04d.png -i $S/sound.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -preset slow -c:a aac -b:a 128k -shortest clip.mp4
python3 build/sheet.py
