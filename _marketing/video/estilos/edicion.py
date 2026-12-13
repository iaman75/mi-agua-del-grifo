# Edición de vídeo: va intercalando las tres en cada vídeo (pedido por Ismael el 13 dic 2026).
# Uso: python3 edicion.py [clave]   (la clave de ciudades.json o temas.json del vídeo que se va a hacer)
# Cuenta los vídeos ya publicados en TikTok (las dos colas); el vídeo de ciudad toma la siguiente
# edición y el de tema la de después, para que los dos vídeos de un mismo día no salgan iguales.
# Se puede forzar con la variable EDICION=mapa|kinetic|provincia|clasica
import json, os, sys
EDICIONES = ['mapa', 'kinetic', 'provincia']
e = os.environ.get('EDICION')
if not e:
    base = os.path.join(os.path.dirname(__file__), '..')
    c = json.load(open(os.path.join(base, 'ciudades.json')))
    t = json.load(open(os.path.join(base, 'temas.json')))
    n = sum(1 for d in (c, t) for v in d.values() if v.get('tiktok_publicado'))
    clave = sys.argv[1] if len(sys.argv) > 1 else ''
    extra = 1 if clave in t and clave not in c else 0
    e = EDICIONES[(n + 1 + extra) % len(EDICIONES)]  # +1: el 13 dic los dos vídeos salieron con mapa
print(e)
