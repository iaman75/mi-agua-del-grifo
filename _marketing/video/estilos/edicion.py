# Edición de vídeo de la semana: rota cada lunes entre las tres (semana del 7 dic 2026 = mapa).
# Se puede forzar con la variable EDICION=mapa|kinetic|provincia|clasica
import datetime, os
EDICIONES = ['mapa', 'kinetic', 'provincia']
e = os.environ.get('EDICION')
if not e:
    dias = (datetime.date.today() - datetime.date(2026, 12, 7)).days
    e = EDICIONES[(dias // 7) % len(EDICIONES)]
print(e)
