#!/bin/sh
# extract source frames from the archive cache (paths from allways-forage index.json) into sources/passage (git-ignored)
L=/home/user/hartswf0/cineosis-lab/lab/clips
S="$(cd "$(dirname "$0")/../../.." && pwd)/sources/passage"; mkdir -p $S/crane $S/sheet
ffmpeg -v error -y -i $L/ad58742c-4044-5fed-b962-e2d0c7143e3a.mp4 -vf fps=24 $S/crane/c%03d.png
ffmpeg -v error -y -ss 24 -t 11 -i $L/0f8a091e-f966-5adb-831a-d3ad8f0eea94.mp4 -vf fps=12 $S/sheet/s%03d.png
