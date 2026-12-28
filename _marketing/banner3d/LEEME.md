# Banner 3D (mundo, grifo y vaso con cal)

Escena 3D hecha con three.js y renderizada con Playwright (no es una imagen generada por IA).

Cómo regenerarla:

1. En esta carpeta: `npm i three world-atlas topojson-client d3-geo` y copia aquí las fuentes `../video/estilos/fuentes/poppins-*.woff2`.
2. Arranca un servidor: `python3 -m http.server 8765`.
3. Renderiza (a 2x) y reduce a la mitad:
   - X (2,5:1): `node shot.js "w=1500&h=600&glz=1.35&glx=0.55&look=2.05&cx=1165&tx=110&ty=150&ts=1.08" x.png 1500 600`
   - Facebook (portada): `node shot.js "w=1640&h=624&glz=1.35&glx=0.55&look=2.05&cx=1195&tx=285&ty=165&ts=1.0" fb.png 1640 624`
   - Post fijado de X (16:9): `node shot.js "w=1600&h=900&glz=1.35&glx=0.55&look=2.05&cx=1255&tx=100&ty=320&ts=1.15" post.png 1600 900`
