#!/bin/bash
# uso: bash _marketing/video/hacer-video.sh <ciudad>   (desde la raíz del repo)
# genera _marketing/video/tiktok-<ciudad>.mp4 y portada-<ciudad>.jpg
set -e
cd "$(dirname "$0")/../.."
python3 -m http.server 8765 >/dev/null 2>&1 & S=$!
sleep 1
[ -f _marketing/video/musica.wav ] || python3 _marketing/video/musica.py
ESCENA=${ESCENA:-escena3} DURACION=${DURACION:-13} node _marketing/video/render2.js "$1"
kill $S
ffmpeg -v error -y -ss 2.6 -i _marketing/video/tiktok-$1.mp4 -frames:v 1 -q:v 2 _marketing/video/portada-$1.jpg
echo OK
