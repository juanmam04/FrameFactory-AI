#!/bin/bash
# bash subir.sh archivo.mp4 'URL tal como la da vidiq_video_upload en command (3er parámetro)'
U=$(printf '%b' "$2"); N=$(stat -c %s "$1"); T=$(mktemp)
curl -sS -m 60 -D $T -o /dev/null -X POST -H "x-goog-resumable: start" -H "x-upload-content-type: video/mp4" -H "x-upload-content-length: $N" -H "Content-Length: 0" "$U"
X=$(tr -d '\r' < $T | grep -i '^location:' | sed 's/^[^:]*: *//'); rm -f $T
[ -n "$X" ] || { echo "el almacenamiento no aceptó el enlace"; exit 1; }
curl -sS -o /dev/null -w "subida %{http_code} %{size_upload} de $N\n" -X PUT -T "$1" "$X"
