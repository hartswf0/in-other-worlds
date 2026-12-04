#!/bin/sh
# extract 12 fps source frames from the archive cache (paths from allways-forage index.json)
L=/home/user/hartswf0/cineosis-lab/lab/clips
S="$(cd "$(dirname "$0")/../../.." && pwd)/sources/who-is-in-front"; mkdir -p $S/man $S/boy
ffmpeg -v error -y -ss 1 -t 12 -i $L/b51dad21-c55a-5eed-9e41-ddd50c11eba3.mp4 -vf fps=12 $S/man/m%03d.png
ffmpeg -v error -y -ss 16 -t 9 -i $L/0f8a091e-f966-5adb-831a-d3ad8f0eea94.mp4 -vf fps=12 $S/boy/b%03d.png
