#!/bin/bash
# bash corto.sh nombre desde hasta   (necesita vertical.html y mezcla.wav) -> nombre.mp4 1080x1920
export PAG=vertical.html V=1 Q=1.5; M=$(python3 -c "print(round(($2+$3)/2*24)/24)"); D=$(python3 -c "print($3-$2)"); F=$(python3 -c "print($3-$2-.4)")
printf "$1_a $2 $M\n$1_b $M $3\n" | xargs -P 2 -L1 sh -c 'python3 film.py video $1 $2 $0.mp4'
printf "file '$PWD/$1_a.mp4'\nfile '$PWD/$1_b.mp4'\n" > $1.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $1.txt -ss $2 -t $D -i mezcla.wav -map 0:v -map 1:a -af "afade=t=in:d=0.06,afade=t=out:st=$F:d=0.4,aresample=192000,alimiter=limit=0.78:level=disabled,aresample=48000" -c:v libx264 -crf 22 -preset veryfast -maxrate 8M -bufsize 16M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest $1.mp4 && echo listo > $1.fin
