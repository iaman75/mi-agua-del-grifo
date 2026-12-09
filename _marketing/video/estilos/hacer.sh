#!/bin/bash
# uso: bash _marketing/video/estilos/hacer.sh <estilo> [salida.mp4]   (estilo = mapa | kinetic | provincia)
set -e
cd "$(dirname "$0")/../../.."
E=_marketing/video/estilos; OUT=${2:-$E/prueba-$1.mp4}; TMP=$(mktemp -d)
python3 -m http.server 8765 >/dev/null 2>&1 & S=$!; trap "kill $S" EXIT; sleep 1
DUR=$(node $E/render.js $1.html $TMP/v.mp4 $TMP/ev.json | tail -1)
python3 $E/sonido.py $TMP/ev.json $DUR $TMP/a.wav $1 >/dev/null
ffmpeg -v error -y -i $TMP/v.mp4 -i $TMP/a.wav -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart $OUT
rm -rf $TMP; echo "OK $OUT"
