#!/bin/bash
# uso: bash _marketing/video/hacer-video.sh <ciudad>   (desde la raíz del repo; clave de ciudades.json)
# genera _marketing/video/tiktok-<ciudad>.mp4 y portada-<ciudad>.jpg con la edición que toca (se intercalan en cada vídeo)
# (rotan kinetic -> provincia -> mapa -> duelo; en duelo imprime RIVAL=<ciudad>; EDICION=clasica fuerza la plantilla antigua)
set -e
cd "$(dirname "$0")/../.."
ED=$(python3 _marketing/video/estilos/edicion.py "$1")
echo "EDICION=$ED"
if [ "$ED" = clasica ]; then
  PORT=$((8800 + RANDOM % 900)); python3 -m http.server $PORT >/dev/null 2>&1 & S=$!; sleep 1
  [ -f _marketing/video/musica.wav ] || python3 _marketing/video/musica.py
  sed "s#localhost:8765#localhost:$PORT#" _marketing/video/render2.js > /tmp/render2-$PORT.js
  ESCENA=escena3 DURACION=13 node /tmp/render2-$PORT.js "$1"; kill $S
  ffmpeg -v error -y -ss 2.6 -i _marketing/video/tiktok-$1.mp4 -frames:v 1 -q:v 2 _marketing/video/portada-$1.jpg; echo OK; exit 0
fi
RIVAL=""; if [ "$ED" = duelo ]; then RIVAL=$(python3 _marketing/video/estilos/rival.py "$1"); echo "RIVAL=$RIVAL"; fi
export ITEM=$(python3 -c "import json,sys;d=json.load(open('_marketing/video/ciudades.json'))[sys.argv[1]];d['clave']=sys.argv[1];d.setdefault('tipo','ciudad');r=sys.argv[2];d.update({'rival':r} if r else {});print(json.dumps(d,ensure_ascii=False))" "$1" "$RIVAL")
bash _marketing/video/estilos/hacer.sh ed-$ED _marketing/video/tiktok-$1.mp4 $ED
ffmpeg -v error -y -ss 0.5 -i _marketing/video/tiktok-$1.mp4 -frames:v 1 -q:v 2 _marketing/video/portada-$1.jpg
echo OK
