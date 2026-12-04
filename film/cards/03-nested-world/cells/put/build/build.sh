#!/bin/sh
# rebuild cell 'put' from the archive cache. Run from anywhere.
set -e
B="$(cd "$(dirname "$0")" && pwd)"; CELL="$(dirname "$B")"; SRC="$CELL/../../sources/put"
L=/home/user/hartswf0/cineosis-lab/lab/clips
mkdir -p "$SRC/pot" "$SRC/wal"
[ -f "$SRC/pot/0001.png" ] || ffmpeg -v error -y -i $L/163bcd54-60f8-5249-82bc-90869592c7fe.mp4 "$SRC/pot/%04d.png"
[ -f "$SRC/wal/0598.png" ] || ffmpeg -v error -y -i $L/e617813e-f798-5784-a19e-9a059065911a.mp4 "$SRC/wal/%04d.png"
cd "$B"
python3 cut_hand.py
python3 render.py > "$CELL/logs/render.txt"
python3 sound.py
ffmpeg -v error -y -framerate 24 -i "$CELL/frames-render/%04d.png" -i "$SRC/put.wav" -c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p -r 24 -c:a aac -b:a 128k -shortest -movflags +faststart "$CELL/clip.mp4"
python3 tests.py
python3 export_history.py > "$CELL/logs/history.txt"
