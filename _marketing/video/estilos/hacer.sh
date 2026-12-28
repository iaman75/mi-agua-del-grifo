#!/bin/bash
# uso: bash _marketing/video/estilos/hacer.sh <escena> <salida.mp4> [estilo_sonido]   (ITEM = JSON del vídeo, opcional)
set -e
cd "$(dirname "$0")/../../.."
E=_marketing/video/estilos; OUT=${2:-$E/prueba-$1.mp4}; TMP=$(mktemp -d)
export PORT=$((8800 + RANDOM % 900))
python3 -m http.server $PORT >/dev/null 2>&1 & S=$!; trap "kill $S 2>/dev/null; rm -rf $TMP" EXIT; sleep 1
DUR=$(node $E/render.js $1.html $TMP/v.mp4 $TMP/ev.json | tail -1)
python3 $E/sonido.py $TMP/ev.json $DUR $TMP/a.wav ${3:-$1} >/dev/null
if [ -z "$SIN_VOZ" ]; then python3 $E/voz.py $TMP/a.wav $DUR $TMP/b.wav ${3:-$1}; else cp $TMP/a.wav $TMP/b.wav; fi
ffmpeg -v error -y -i $TMP/v.mp4 -i $TMP/b.wav -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart $OUT
echo "OK $OUT"
