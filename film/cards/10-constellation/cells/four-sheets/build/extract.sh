#!/bin/bash
# extract.sh: makes the frames and wavs the build needs, from the Moving Image Archive cache clips.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; SRC="$HERE/../../../sources/four-sheets"; C=/home/user/hartswf0/cineosis-lab/lab/clips
mkdir -p "$SRC"
ex(){ # world clip-id
  mkdir -p "$SRC/fr_$1"; f=$(ls $C/$2*.mp4)
  ffmpeg -v error -y -i "$f" -start_number 1 "$SRC/fr_$1/%04d.png"
  ffmpeg -v error -y -i "$f" -vn -ac 1 -ar 48000 -c:a pcm_s16le "$SRC/$1.wav"
}
ex fire a1ae303e; ex mark 6022db06; ex child cd47717f; ex halt 814e3e9c
# sound only: a boy at a door, used under the child's images (the 1938 child clip has an empty track, -56 dB mean)
ffmpeg -v error -y -i "$(ls $C/46874a7c*.mp4)" -vn -ac 1 -ar 48000 -c:a pcm_s16le "$SRC/door.wav"
