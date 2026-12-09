// Motor de datos e ilustraciones compartido por las tres ediciones.
// La escena recibe en location.hash el objeto de ciudades.json o temas.json (con "clave").
const D = JSON.parse(decodeURIComponent(location.hash.slice(1) || '{}'));
const NOMBRE_MAPA = { 'Santa Cruz': 'Santa Cruz de Tenerife' };
const kMapa = n => NOMBRE_MAPA[n] || n;
let CIUDADES = [];          // [{city, num, label, color}]
async function cargarDatos() {
  const c = await (await fetch('../ciudades.json')).json();
  CIUDADES = Object.values(c).map(x => ({ city: x.city, num: x.num, label: x.label, color: x.color }));
  CIUDADES.sort((a, b) => b.num - a.num);
}
const puesto = n => CIUDADES.findIndex(c => c.city === n) + 1;   // 1 = más cal
const NC = () => CIUDADES.length;
const RED_PRINCIPAL = { 'Barcelona': 26.7, 'Zaragoza': 15.2, 'Sevilla': 12.3 };  // valor de la red principal (el JSON guarda el máximo)
const valorDe = n => RED_PRINCIPAL[n] ?? (CIUDADES.find(c => c.city === n) || {}).num;
// tipo de vídeo
const TIPO = D.tipo || 'ciudad';
// ciudades del mapa que menciona un mito (para enseñar el mapa)
function ciudadesMencionadas(M) {
  const txt = [D.frase, D.explica, D.extra].join(' ');
  const L = 'a-zA-ZáéíóúüñÁÉÍÓÚÜÑ';
  return Object.keys(M.cities).filter(k => new RegExp('(^|[^' + L + '])' + k.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![' + L + '])').test(txt));
}
const VERED = { A: ['VERDAD', '#1f9d63'], B: ['MITO', '#e63946'], C: ['A MEDIAS', '#f08c1a'] };
const pregunta = f => '¿' + f.replace(/[.¿?]/g, '') + '?';
// gancho de ciudad: siempre verdadero, calculado con las 31 ciudades
function gancho(city, num) {
  const p = puesto(city), n = NC();
  if (p <= 5) return { t: `TOP ${p} EN CAL`, s: `de ${n} ciudades de España 😱`, c: '#e63946' };
  if (p <= 10) return { t: `PUESTO ${p} DE ${n}`, s: 'en cal de toda España 😳', c: '#f08c1a' };
  if (p > n - 6) return { t: `DE LAS ${n - p + 1 <= 3 ? '3' : '6'} MÁS BLANDAS`, s: `de ${n} ciudades de España 💧`, c: '#1592c4' };
  return { t: `PUESTO ${p} DE ${n}`, s: '¿Mucha o poca cal? 🤔', c: '#f08c1a' };
}
// ajusta el tamaño de letra para que quepa en su caja
function encajar(el, max, min, altoMax) {
  let s = max; el.style.fontSize = s + 'px';
  while (s > min && (el.scrollWidth > el.clientWidth + 2 || (altoMax && el.scrollHeight > altoMax))) { s -= 4; el.style.fontSize = s + 'px'; }
  return s;
}
// trocea un texto en golpes de 2-4 palabras para subtítulos
function trocear(txt, n = 3) {
  const w = txt.replace(/\s+/g, ' ').trim().split(' '); const out = []; let cur = [];
  w.forEach(x => { cur.push(x); if (cur.length >= n || /[,.:;]$/.test(x)) { out.push(cur.join(' ')); cur = []; } });
  if (cur.length) out.push(cur.join(' ')); return out;
}
// ---------- ilustraciones (SVG 600x600, trazo grueso, estilo plano)
const ILU = {
  grifo: `<g stroke="#131b24" stroke-width="12" stroke-linejoin="round" stroke-linecap="round">
    <rect x="120" y="120" width="70" height="200" rx="16" fill="#cfd8df"/><path d="M190 170 H380 Q440 170 440 230 V270 H380 V240 Q380 230 370 230 H190 Z" fill="#e9eef2"/>
    <rect x="230" y="100" width="90" height="40" rx="14" fill="#4cc3ef"/><rect x="265" y="130" width="20" height="45" fill="#cfd8df"/>
    <rect x="370" y="262" width="80" height="26" rx="8" fill="#cfd8df"/></g>
    <g id="gotas"><path class="go" d="M410 330 C395 360 390 372 410 385 C430 372 425 360 410 330Z" fill="#4cc3ef" stroke="#131b24" stroke-width="6"/></g>
    <path d="M300 560 Q300 470 410 470 Q520 470 520 560Z" fill="#bfe9fb" stroke="#131b24" stroke-width="10" opacity=".9"/>`,
  vaso: `<g stroke="#131b24" stroke-width="12" stroke-linejoin="round"><path d="M170 140 L430 140 L395 520 Q393 540 373 540 L227 540 Q207 540 205 520 Z" fill="#f6f8fa"/>
    <path id="agua" d="M183 260 L417 260 L397 515 L203 515 Z" fill="#7fd0f0" stroke="none"/></g>
    <g id="bur"></g><path d="M170 140 L430 140 L395 520 Q393 540 373 540 L227 540 Q207 540 205 520 Z" fill="none" stroke="#131b24" stroke-width="12" stroke-linejoin="round"/>`,
  limon: `<g stroke="#131b24" stroke-width="12" stroke-linejoin="round"><ellipse cx="300" cy="330" rx="200" ry="150" fill="#ffd23f"/><ellipse cx="300" cy="330" rx="150" ry="105" fill="#fff2a8"/>
    <g stroke-width="8">${[0, 45, 90, 135, 180, 225, 270, 315].map(a => `<line x1="300" y1="330" x2="${300 + 140 * Math.cos(a * Math.PI / 180)}" y2="${330 + 98 * Math.sin(a * Math.PI / 180)}"/>`).join('')}</g>
    <path d="M300 180 Q330 120 380 120" fill="none"/><path d="M330 150 Q390 100 430 150 Q380 175 330 150Z" fill="#5cc26b"/></g><g id="gotas"><path class="go" d="M300 490 C288 515 284 525 300 535 C316 525 312 515 300 490Z" fill="#ffd23f" stroke="#131b24" stroke-width="6"/></g>`,
  termo: `<g stroke="#131b24" stroke-width="12" stroke-linejoin="round"><rect x="190" y="70" width="220" height="430" rx="90" fill="#f6f8fa"/>
    <rect x="250" y="170" width="100" height="60" rx="14" fill="#2b3a4a"/><text x="300" y="214" text-anchor="middle" font-family="Anton" font-size="40" fill="#ff7a59" stroke="none">60º</text>
    <path d="M250 500 V560 M350 500 V560" /><circle cx="300" cy="380" r="46" fill="#ffe9e3"/></g><g id="cal"></g>
    <path id="rayo" d="M310 290 L270 390 L305 390 L285 470 L345 360 L310 360 L335 290Z" fill="#ffd23f" stroke="#131b24" stroke-width="8" stroke-linejoin="round"/>`,
  jabon: `<g stroke="#131b24" stroke-width="12" stroke-linejoin="round"><path d="M210 230 H390 V520 Q390 545 365 545 H235 Q210 545 210 520Z" fill="#b8f0d0"/><rect x="255" y="160" width="90" height="70" fill="#e9eef2"/>
    <path d="M275 160 V110 H385 V140" fill="none"/><rect x="240" y="320" width="120" height="120" rx="16" fill="#fff"/></g><g id="bur"></g>`,
  lavav: `<g stroke="#131b24" stroke-width="12" stroke-linejoin="round"><rect x="120" y="90" width="360" height="440" rx="30" fill="#f6f8fa"/><rect x="120" y="90" width="360" height="80" rx="30" fill="#2b3a4a"/>
    <circle cx="420" cy="130" r="16" fill="#4cc3ef"/><rect x="170" y="210" width="260" height="270" rx="20" fill="#d9f1fb"/>
    <g stroke-width="8"><path d="M200 300 H400 M200 400 H400"/></g><ellipse cx="250" cy="280" rx="38" ry="14" fill="#fff"/><ellipse cx="340" cy="380" rx="38" ry="14" fill="#fff"/></g><g id="bur"></g>`,
  hervidor: `<g id="vapor" stroke="#9fb3c4" stroke-width="16" stroke-linecap="round" fill="none"><path/><path/><path/></g>
    <path d="M425 205 Q530 215 515 335 Q500 440 440 445" stroke="#131b24" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M425 205 Q530 215 515 335 Q500 440 440 445" stroke="#e9eef2" stroke-width="22" fill="none" stroke-linecap="round"/>
    <path d="M178 236 L88 180 L74 206 L162 280 Z" fill="#e9eef2" stroke="#131b24" stroke-width="10" stroke-linejoin="round"/>
    <path d="M150 500 L175 192 Q180 160 212 160 L388 160 Q420 160 425 192 L450 500 Z" fill="#f6f8fa" stroke="#131b24" stroke-width="12" stroke-linejoin="round"/>
    <path d="M195 470 L212 214 L388 214 L405 470 Z" fill="#7fd0f0" stroke="#131b24" stroke-width="8"/><g id="bur"></g><path id="costra" fill="#fff" stroke="#b9c6d0" stroke-width="3"/>
    <rect x="198" y="128" width="204" height="38" rx="16" fill="#dfe6ec" stroke="#131b24" stroke-width="10"/><rect x="108" y="496" width="384" height="56" rx="20" fill="#2b3a4a" stroke="#131b24" stroke-width="10"/>`
};
function eligeIlu() {
  const t = [D.frase, D.explica, D.extra, D.clave].join(' ').toLowerCase();
  if (/herv|cazo/.test(t)) return 'hervidor';
  if (/termo|caldera|calentador/.test(t)) return 'termo';
  if (/cítrico|citrico|vinagre|limón/.test(t)) return 'limon';
  if (/jabón|jabon|espuma|ropa/.test(t)) return 'jabon';
  if (/lavavajillas/.test(t)) return 'lavav';
  if (/cloro|nitrat|embotell|beber|sabe/.test(t)) return 'vaso';
  return 'grifo';
}
// animación genérica de la ilustración (burbujas, gotas, vapor, costra)
let rs = 3; const rnd2 = () => (rs = (rs * 16807) % 2147483647) / 2147483647;
const BURB2 = Array.from({ length: 14 }, () => ({ x: 210 + rnd2() * 180, ph: rnd2(), r: 6 + rnd2() * 10, v: .5 + rnd2() * .6 }));
function animaIlu(svg, t) {
  const ns = 'http://www.w3.org/2000/svg'; const b = svg.querySelector('#bur');
  if (b && !b.children.length) BURB2.forEach(x => { const c = document.createElementNS(ns, 'circle'); c.setAttribute('r', x.r); c.setAttribute('fill', 'rgba(255,255,255,.7)'); c.setAttribute('stroke', '#131b24'); c.setAttribute('stroke-width', 3); b.appendChild(c); x.el = c; });
  if (b) BURB2.forEach(x => { if (!x.el) return; const ph = (t * x.v + x.ph) % 1; x.el.setAttribute('cx', x.x + Math.sin(ph * 10) * 8); x.el.setAttribute('cy', 500 - ph * (svg.querySelector('#costra') ? 260 : 420)); x.el.setAttribute('opacity', 1 - ph); });
  svg.querySelectorAll('.go').forEach(g => { const ph = (t * 1.4) % 1; g.setAttribute('transform', `translate(0,${ph * 120}) scale(1)`); g.setAttribute('opacity', 1 - ph * .8); });
  const v = svg.querySelector('#vapor'); if (v) [...v.children].forEach((p, i) => { const ph = (t * .8 + i / 3) % 1; p.setAttribute('d', `M${80 - i * 4} ${170 - ph * 120} q-26 -36 0 -72 q26 -36 0 -72`); p.setAttribute('opacity', (1 - ph) * .8); });
  const c = svg.querySelector('#costra'); if (c) { const hc = 22 * ease((t - 4) / 2); let d = 'M180 480'; for (let x = 180; x <= 420; x += 12) d += ` L${x} ${470 - hc + Math.sin(x * 1.7) * hc * .35}`; c.setAttribute('d', d + ' L420 480 Z'); }
  const r = svg.querySelector('#rayo'); if (r) r.setAttribute('opacity', .5 + .5 * Math.abs(Math.sin(t * 7)));
  const a = svg.querySelector('#agua'); if (a) a.setAttribute('transform', `translate(0,${Math.sin(t * 3) * 6})`);
}
// mini-mapa de España con chinchetas (para las ediciones sin mapa a pantalla completa)
function miniMapa(M, ciudades, col) {
  let h = M.prov.filter(p => p.id !== '54').map(p => `<path d="${p.d}" fill="#f4efe6" stroke="#b9aa90" stroke-width="1.5"/>`).join('');
  h += ciudades.map(c => { const [x, y] = M.cities[kMapa(c)]; return `<g class="mp" transform="translate(${x},${y})"><circle r="26" fill="${col || '#e63946'}" opacity=".25"/><circle r="13" fill="${col || '#e63946'}" stroke="#131b24" stroke-width="4"/></g>`; }).join('');
  return `<svg viewBox="0 0 1000 860">${h}</svg>`;
}
// dureza de la ciudad principal de cada provincia (ºf, red principal, SINAC 2026)
const VP = {'02':27.8,'03':16.6,'04':14.3,'07':26,'08':26.7,'09':4.6,'12':52.8,'14':6.1,'15':3.3,'18':12,'20':5.5,'28':4.7,'29':10,'30':27.8,'31':12.7,'33':18.7,'35':5.3,'36':1.5,'38':14.1,'39':20.4,'41':12.3,'46':42,'47':10,'48':8.8,'50':15.2};
