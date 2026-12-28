# Voces grabadas por Ismael

Un audio por vídeo, con el nombre de la clave del vídeo (la de ciudades.json o temas.json):
`mito-zaragoza.ogg`, `sevilla.m4a`, `duelo-alicante-elche.mp3`… (vale cualquier formato de audio).

Cada audio tiene 3 partes separadas por una pausa de 1 segundo: gancho (máx. 3,5 s), dato (máx. 7 s) y web (máx. 2,5 s).
`estilos/voz.py` corta por las pausas, limpia el ruido, iguala el volumen y coloca cada parte en su escena.
Si un vídeo no tiene grabación, se usa la voz automática.
