#!/bin/sh
# usage: sh build/encode.sh
cd "$(dirname "$0")/.." || exit 1
ffmpeg -v error -y -framerate 24 -i frames-render/%04d.png -i ../../sources/look-in/mix.wav \
  -c:v libx264 -pix_fmt yuv420p -crf 14 -preset slow -force_key_frames 0.75,5.75,9.5834 -c:a aac -b:a 160k -ac 2 -shortest clip.mp4
ffmpeg -v error -y -i clip.mp4 -vf "select='not(mod(n\,6))',scale=192:192,tile=10x4" -frames:v 1 -q:v 3 sheet.jpg
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of json clip.mp4 > logs/ffprobe.json
