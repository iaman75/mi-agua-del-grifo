// Utilidades comunes de los estilos de vídeo (1080x1920, render(t) por fotograma).
const W = 1080, H = 1920;
const cl = x => Math.min(1, Math.max(0, x));
const ease = x => 1 - Math.pow(1 - cl(x), 3);
const easeIO = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const back = x => { x = cl(x); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const lerp = (a, b, k) => a + (b - a) * k;
const fmt = v => (Math.round(v * 10) / 10).toString().replace('.', ',');
const $ = id => document.getElementById(id);
// Escala de color de dureza (ºf): azul (blanda) -> verde -> amarillo -> naranja -> rojo (muy dura)
const ESCALA = [[0, [42, 157, 244]], [10, [38, 194, 160]], [20, [245, 205, 60]], [30, [247, 140, 40]], [42, [230, 57, 70]]];
function colorDureza(v) {
  for (let i = 1; i < ESCALA.length; i++) if (v <= ESCALA[i][0]) {
    const [a, ca] = ESCALA[i - 1], [b, cb] = ESCALA[i]; const k = (v - a) / (b - a);
    return `rgb(${ca.map((c, j) => Math.round(lerp(c, cb[j], k))).join(',')})`;
  }
  return 'rgb(230,57,70)';
}
const clase = v => v < 12 ? 'BLANDA' : v < 30 ? 'MEDIA' : v <= 40 ? 'DURA' : 'MUY DURA';
// Efectos de sonido: el renderizador lee window.EVENTOS = [[t, 'hit'|'whoosh'|'pop'|'boom'|'ding'|'riser'|'tick'], ...]
window.EVENTOS = [];
const sfx = (t, s, v) => window.EVENTOS.push([t, s, v || 1]);
// Mapa: carga el JSON y monta provincias en un <g> con cámara (cx, cy, escala)
async function cargarMapa() { return (await fetch('mapa-es.json')).json(); }
function camara(g, cx, cy, s, ox, oy) { g.setAttribute('transform', `translate(${ox},${oy}) scale(${s}) translate(${-cx},${-cy})`); }
const aPantalla = (x, y, cx, cy, s, ox, oy) => [ox + (x - cx) * s, oy + (y - cy) * s];
// Ruido suave para movimiento "de cámara en mano"
const vaiven = (t, a) => [Math.sin(t * 1.3) * a + Math.sin(t * 2.9) * a * .4, Math.cos(t * 1.1) * a + Math.sin(t * 2.3) * a * .4];
// Grano de película: textura de ruido en mosaico
function grano(el){const cv=document.createElement('canvas');cv.width=cv.height=256;const g=cv.getContext('2d'),im=g.createImageData(256,256);let r=12345;for(let i=0;i<im.data.length;i+=4){r=(r*1103515245+12345)&0x7fffffff;const v=r%256;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255;}g.putImageData(im,0,0);el.style.backgroundImage=`url(${cv.toDataURL()})`;}
