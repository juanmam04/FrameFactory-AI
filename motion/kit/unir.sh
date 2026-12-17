#!/bin/bash
# bash unir.sh salida.mp4  (une seg/*.mp4 + mezcla.wav)
for f in $(ls seg/[0-9][0-9].mp4); do echo "file '$PWD/$f'"; done > l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i mezcla.wav -map 0:v -map 1:a -c:v libx264 -crf 24 -preset fast -maxrate 4M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest $1
ffmpeg -hide_banner -i $1 -an -vf "scale=320:-1,blackdetect=d=0.7:pix_th=0.05" -f null - 2>&1 | tr '\r' '\n' | grep -o "black_start.*"
ffmpeg -hide_banner -i $1 -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"; ffprobe -v error -show_entries stream=width,height,duration -of csv=p=0 $1
