# Ciudad rival del vídeo «duelo»: la más cercana en el mapa con al menos un 20 % de diferencia de dureza
# (si no está a más de 3 veces la distancia de la más cercana, se usa la más cercana). Igual que rival() en ed-duelo.html.
# Uso: python3 rival.py <clave de ciudades.json>   -> imprime el nombre de la ciudad rival
import json, math, os, sys
base = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(base, '..', 'ciudades.json')))
M = json.load(open(os.path.join(base, 'mapa-es.json')))['cities']
NOMBRE_MAPA = {'Santa Cruz': 'Santa Cruz de Tenerife'}
RED_PRINCIPAL = {'Barcelona': 26.7, 'Zaragoza': 15.2, 'Sevilla': 12.3}
k = lambda n: NOMBRE_MAPA.get(n, n)
val = lambda n: RED_PRINCIPAL.get(n, next(v['num'] for v in C.values() if v['city'] == n))
c = C[sys.argv[1]]['city']; x0, y0 = M[k(c)]
otras = sorted(((math.hypot(M[k(v['city'])][0] - x0, M[k(v['city'])][1] - y0), v['city']) for v in C.values()
                if v['city'] != c and k(v['city']) in M))
va = val(c)
dif = next(((d, o) for d, o in otras if abs(va - val(o)) / max(va, val(o)) >= .2), None)
print((dif if dif and dif[0] < otras[0][0] * 3 else otras[0])[1])
