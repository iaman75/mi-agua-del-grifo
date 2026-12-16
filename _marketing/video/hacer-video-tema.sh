#!/bin/bash
# uso: bash _marketing/video/hacer-video-tema.sh <clave>   (desde la raíz del repo; clave de temas.json)
# genera _marketing/video/tiktok-<clave>.mp4 y portada-<clave>.jpg (mitos y rankings) con la edición que toca (se intercalan en cada vídeo)
set -e
cd "$(dirname "$0")/../.."
ED=$(python3 _marketing/video/estilos/edicion.py "$1")
# los duelos de la cola de temas (tipo "duelo", con "city" y "rival") siempre van con la edición duelo
if python3 -c "import json,sys;sys.exit(0 if json.load(open('_marketing/video/temas.json'))[sys.argv[1]].get('tipo')=='duelo' else 1)" "$1"; then ED=duelo; fi
echo "EDICION=$ED"
if [ "$ED" = clasica ]; then
  PORT=$((8800 + RANDOM % 900)); python3 -m http.server $PORT >/dev/null 2>&1 & S=$!; sleep 1
  [ -f _marketing/video/musica.wav ] || python3 _marketing/video/musica.py
  sed "s#localhost:8765#localhost:$PORT#" _marketing/video/render2.js > /tmp/render2-$PORT.js
  ESCENA=escena4 DATOS=temas.json DURACION=13 node /tmp/render2-$PORT.js "$1"; kill $S
  ffmpeg -v error -y -ss 0.8 -i _marketing/video/tiktok-$1.mp4 -frames:v 1 -q:v 2 _marketing/video/portada-$1.jpg; echo OK; exit 0
fi
export ITEM=$(python3 -c "import json,sys;d=json.load(open('_marketing/video/temas.json'))[sys.argv[1]];d['clave']=sys.argv[1];print(json.dumps(d,ensure_ascii=False))" "$1")
bash _marketing/video/estilos/hacer.sh ed-$ED _marketing/video/tiktok-$1.mp4 $ED
ffmpeg -v error -y -ss 0.5 -i _marketing/video/tiktok-$1.mp4 -frames:v 1 -q:v 2 _marketing/video/portada-$1.jpg
echo OK
