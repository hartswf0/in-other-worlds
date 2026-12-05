#!/bin/sh
# rebuilds the cell from cell C's LIVE stage.py: cut-outs -> state -> frames -> sound -> clip.mp4, alt_selection.mp4, sheet.jpg, checks, ledger
set -e
cd "$(dirname "$0")"
OUT=../../../sources/four-views
mkdir -p $OUT
cp ../../held-ring/build/stage.py $OUT/stage_at_build.py     # one revision for all steps of this build; refreshed every build
export FOURVIEWS_PIN=$(cd $OUT && pwd)/stage_at_build.py
python3 cut.py
python3 views.py > $OUT/views_stdout.txt
python3 render.py main
python3 render.py alt
python3 sound.py
ffmpeg -v error -y -framerate 24 -i $OUT/frames-out/%04d.png -i $OUT/sound.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -preset slow -g 24 -c:a aac -b:a 128k -shortest ../clip.mp4
ffmpeg -v error -y -framerate 24 -i $OUT/frames-alt/%04d.png -c:v libx264 -pix_fmt yuv420p -crf 23 -preset slow -an ../alt_selection.mp4
python3 checks.py
python3 ledger.py
