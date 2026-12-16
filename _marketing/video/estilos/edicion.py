# Edición de vídeo: va intercalando las ediciones en cada vídeo (pedido por Ismael el 13 dic 2026).
# Uso: python3 edicion.py [clave]   (la clave de ciudades.json o temas.json del vídeo que se va a hacer)
# Cada cola rota por separado según cuántos vídeos suyos se han publicado ya en TikTok:
#   ciudades: kinetic -> provincia -> mapa -> duelo (duelo = la ciudad contra la más cercana, desde el 16 dic)
#   temas (mitos y rankings): mapa -> provincia -> kinetic
# Se puede forzar con la variable EDICION=mapa|kinetic|provincia|duelo|clasica
import json, os, sys
ED_CIUDAD = ['kinetic', 'provincia', 'mapa', 'duelo']
ED_TEMA = ['mapa', 'provincia', 'kinetic']
e = os.environ.get('EDICION')
if not e:
    base = os.path.join(os.path.dirname(__file__), '..')
    c = json.load(open(os.path.join(base, 'ciudades.json')))
    t = json.load(open(os.path.join(base, 'temas.json')))
    clave = sys.argv[1] if len(sys.argv) > 1 else ''
    if clave in t and clave not in c:
        n = sum(1 for v in t.values() if v.get('tiktok_publicado'))
        e = ED_TEMA[n % len(ED_TEMA)]
    else:
        n = sum(1 for v in c.values() if v.get('tiktok_publicado'))
        e = ED_CIUDAD[n % len(ED_CIUDAD)]
print(e)
