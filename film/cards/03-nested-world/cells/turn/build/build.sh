#!/bin/sh
# Rebuild cell turn (r1) from the archive clip. Run from anywhere.
set -e
cd "$(dirname "$0")"
S=../../../sources/turn; C=/home/user/hartswf0/cineosis-lab/lab/clips/77a0080e-f3d9-5b73-9478-8673ddb3a392.mp4
mkdir -p $S/raw $S/chk ../layers ../world
[ -f $S/raw/f0001.png ] || ffmpeg -v error -y -i $C $S/raw/f%04d.png
[ -f $S/crank.wav ] || ffmpeg -v error -y -i $C -ac 1 -ar 48000 $S/crank.wav
python3 cut_hand.py            # grabCut arm per frame -> sources/turn/handcut/, layers/reel.png, layers/hand_track.json
python3 arm.py                 # layers/fist_XX.png, layers/sleeve.png, layers/arm_track.json
python3 world.py               # execution: world/run_{gentle,hard}.trace.json, retained world
python3 compose.py hard        # scene.json (+ scene_layers/)
python3 compose.py gentle      # world/scene_gentle.json (control)
python3 source_shot.py
rm -rf $S/frames-render; python3 render.py ../scene.json film $S/frames-render
python3 voicing.py             # world/voicing.json: where the clip's track is pitched (probable speech)
python3 sound.py
rm -rf $S/frames-all; mkdir -p $S/frames-all
i=0; for f in $S/frames-source/s*.png $S/frames-render/p*.png; do ln -sf "$(realpath $f)" $S/frames-all/$(printf a%04d.png $i); i=$((i+1)); done
ffmpeg -v error -y -framerate 24 -i $S/frames-all/a%04d.png -i $S/turn_mix.wav -c:v libx264 -pix_fmt yuv420p -crf 12 -preset slow -force_key_frames 2.5,8.75 -c:a aac -b:a 128k -shortest ../clip.mp4
rm -rf $S/frames-pil; python3 consumer_pil.py        # second consumer round trip
python3 tests.py               # proof_results.json (decodes clip.mp4)
python3 sheet.py               # sheet.jpg + silent textless strips for the reader (sources/turn/reader/)
