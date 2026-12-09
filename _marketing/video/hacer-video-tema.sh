#!/bin/bash
# uso: bash _marketing/video/hacer-video-tema.sh <clave>   (desde la raíz del repo; clave de temas.json)
# genera _marketing/video/tiktok-<clave>.mp4 y portada-<clave>.jpg (mitos "¿verdad o mito?" y rankings top 5)
set -e
cd "$(dirname "$0")/../.."
python3 -m http.server 8765 >/dev/null 2>&1 & S=$!
sleep 1
[ -f _marketing/video/musica.wav ] || python3 _marketing/video/musica.py
DUR=13
SS=$(python3 -c "import json,sys;print(0.8 if json.load(open('_marketing/video/temas.json'))[sys.argv[1]]['tipo']=='top' else 2.6)" "$1")
ESCENA=escena4 DATOS=temas.json DURACION=$DUR node _marketing/video/render2.js "$1"
kill $S
ffmpeg -v error -y -ss $SS -i _marketing/video/tiktok-$1.mp4 -frames:v 1 -q:v 2 _marketing/video/portada-$1.jpg
echo OK
