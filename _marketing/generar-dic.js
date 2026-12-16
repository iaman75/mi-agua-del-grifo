// Imágenes nuevas del 16 dic 2026: 10 de feed (mismo diseño que generar-feed.js) y 20 pines
// (15 duelos de ciudades + 5 de artículos). Uso: cd _marketing && node generar-dic.js /ruta/duelos.json
const { chromium } = require('playwright'); const fs = require('fs');
const V = '#1f8a5b', A = '#b7791f', R = '#b83c3c';
const col = v => v < 12 ? V : v < 30 ? A : R;
const f = x => (Math.abs(x - Math.round(x)) < .05 ? Math.round(x).toString() : x.toFixed(1)).replace('.', ',');
const FEED = [
  ['castellon', 'Castellón', '52,8 ºf', 'Muy dura', R, 'De las aguas más duras de España'],
  ['palma-de-mallorca', 'Palma', '25–31 ºf', 'Medianamente dura', A, 'Mezcla de pozos, embalses y agua desalada'],
  ['hospitalet-de-llobregat', "L'Hospitalet", '40 ºf', 'Dura', R, 'Mucha agua del río Llobregat'],
  ['bilbao', 'Bilbao', '6–10 ºf', 'Blanda', V, 'Agua de embalse con muy poca cal'],
  ['granada', 'Granada', '8–12 ºf', 'Blanda', V, 'Gracias al agua de Sierra Nevada'],
  ['cordoba', 'Córdoba', '6,1 ºf', 'Blanda', V, 'Agua de embalses de Sierra Morena'],
  ['valladolid', 'Valladolid', '10 ºf', 'Blanda', V, 'No te hace falta descalcificador'],
  ['vigo', 'Vigo', '1,5 ºf', 'Muy blanda', V, 'Agua del embalse de Eiras, sobre granito'],
  ['a-coruna', 'A Coruña', '3,3 ºf', 'Muy blanda', V, 'Agua del embalse de Cecebre'],
  ['santander', 'Santander', '20,4 ºf', 'Medianamente dura', A, 'Qué poner en el lavavajillas'],
];
const base = `*{margin:0;box-sizing:border-box}body{font-family:'DejaVu Sans',Arial,sans-serif;background:linear-gradient(170deg,#e8f3fa 0%,#ffffff 55%,#e8f3fa 100%);color:#1d2730;display:flex;flex-direction:column}
.k{font-size:40px;color:#0b5d8c;font-weight:700;letter-spacing:2px;text-transform:uppercase}
h1{line-height:1.05;color:#073b5a;margin-top:30px}
.f{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:34px;color:#5b6b78}
.b{font-size:44px;font-weight:800;color:#0b5d8c}
.drop{width:70px;height:70px;background:#2aa5c9;border-radius:0 50% 50% 50%;transform:rotate(45deg);display:inline-block;margin-right:20px;vertical-align:middle}
.card{background:#fff;border:3px solid #dbe5ec;border-radius:40px;box-shadow:0 20px 50px rgba(7,59,90,.12)}`;
const pie = `<div class="f"><div><span class="drop"></span><span class="b">miaguadelgrifo.es</span></div><div></div></div>`;
const feed = (city, val, lab, c, sub) => `<html><head><style>${base}
body{width:1080px;height:1350px;padding:70px 80px}h1{font-size:84px}
.card{margin-top:45px;padding:60px;text-align:center}.v{font-size:170px;font-weight:800;color:${c};line-height:1}
.l{display:inline-block;margin-top:30px;font-size:46px;font-weight:700;color:#fff;background:${c};padding:14px 40px;border-radius:999px}
.s{margin-top:40px;font-size:46px;line-height:1.25}</style></head><body>
<div class="k">Datos oficiales SINAC 2026</div><h1>¿Qué dureza tiene el agua en ${city}?</h1>
<div class="card"><div class="v">${val}</div><div class="l">${lab}</div></div><div class="s">${sub}</div>${pie}</body></html>`;
const duelo = d => { const ca = col(d.va), cb = col(d.vb), mx = Math.max(d.va, d.vb);
  const vaso = (n, v, c, w) => `<div class="vs"><div class="cr">${w ? '👑' : ''}</div><div class="num" style="color:${c}">${f(v)}<small> ºf</small></div>
  <div class="vaso"><div class="agua"></div><div class="cal" style="height:${Math.max(8, v / 55 * 62)}%"></div></div><div class="n">${n}</div></div>`;
  return `<html><head><style>${base}
body{width:1000px;height:1500px;padding:80px 70px}h1{font-size:${(d.a + d.b).length > 22 ? 70 : 82}px}
.duo{display:flex;justify-content:space-around;margin-top:20px}.cr{height:96px;font-size:80px;line-height:96px}.vs{width:360px;text-align:center}
.num{font-size:110px;font-weight:800;line-height:1}.num small{font-size:44px}
.vaso{position:relative;margin:24px auto 0;width:250px;height:400px;border:12px solid #073b5a;border-top:none;border-radius:0 0 40px 40px;overflow:visible;background:#fff}
.agua{position:absolute;left:0;right:0;bottom:0;height:86%;background:#bfe6f5;border-radius:0 0 28px 28px}
.cal{position:absolute;left:0;right:0;bottom:0;background:repeating-radial-gradient(circle at 30% 40%,#efe8da 0 10px,#e2d8c4 10px 16px);border-radius:0 0 28px 28px}
.cor{position:absolute;top:-120px;left:0;right:0;font-size:90px}
.n{margin-top:26px;font-size:52px;font-weight:800;color:#073b5a}
.g{margin-top:50px;text-align:center;font-size:44px;font-weight:800;color:#fff;background:#073b5a;padding:26px 30px;border-radius:30px}
.g span{color:#ffd23f}</style></head><body>
<div class="k">Duelo de dureza · SINAC 2026</div><h1>${d.a} o ${d.b}: ¿quién tiene más cal?</h1>
<div class="duo">${vaso(d.a, d.va, ca, d.w === d.a)}${vaso(d.b, d.vb, cb, d.w === d.b)}</div>
<div class="g">Gana <span>${d.w}</span>: ${d.gan.replace(/^un (\d+) % más de cal$/, '+$1 % de cal')}</div>${pie}</body></html>`; };
const art = (k, tit, big, c, lab, sub) => `<html><head><style>${base}
body{width:1000px;height:1500px;padding:90px 80px}h1{font-size:${tit.length > 46 ? 80 : 92}px}
.card{margin-top:70px;padding:60px;text-align:center}.v{font-size:${big.length > 7 ? 130 : 170}px;font-weight:800;color:${c};line-height:1}
.l{display:inline-block;margin-top:30px;font-size:44px;font-weight:700;color:#fff;background:${c};padding:14px 40px;border-radius:999px}
.s{margin-top:60px;font-size:50px;line-height:1.25}</style></head><body>
<div class="k">${k}</div><h1>${tit}</h1><div class="card"><div class="v">${big}</div><div class="l">${lab}</div></div><div class="s">${sub}</div>${pie}</body></html>`;
const ART = [
  ['ranking', 'Ranking SINAC 2026', 'Las 31 ciudades de España, de la más dura a la más blanda', '52,8 → 1,5', R, 'De Castellón a Vigo', 'Unas 35 veces más cal en la primera que en la última'],
  ['lavavajillas', 'Tabla por ciudad', '¿Qué dureza pongo en el lavavajillas?', 'ºf × 0,56', '#0b5d8c', '= grados alemanes (ºdH)', 'El ajuste ya calculado para 31 ciudades'],
  ['termo', 'Según la OCU', '¿Cuánto pierde el termo por la cal?', '−10 %', A, 'por cada milímetro de cal', 'Y no bajes de unos 60 ºC: evita la legionela'],
  ['embotellada', 'Grifo o botella', '¿Cuánto más cuesta el agua embotellada?', '×3.000', R, 'hasta 3.000 veces más', 'La del grifo cuesta unos 0,2 céntimos el litro'],
  ['nitratos-biberon', 'Normativa española', '¿Cuántos nitratos puede tener el agua del biberón?', '50 mg/L', V, 'como máximo', 'El mismo límite que la UE y la OMS'],
];
(async () => {
  const D = JSON.parse(fs.readFileSync(process.argv[2]));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const [s, c, v, l, k, sub] of FEED) { await p.setContent(feed(c, v, l, k, sub)); await p.screenshot({ path: `feed/feed-${s}.jpg`, type: 'jpeg', quality: 90 }); }
  await p.setViewportSize({ width: 1000, height: 1500 });
  for (const [k, d] of Object.entries(D)) { await p.setContent(duelo(d)); await p.screenshot({ path: `pins/pin-${k}.png` }); }
  for (const [s, ...a] of ART) { await p.setContent(art(...a)); await p.screenshot({ path: `pins/pin-${s}.png` }); }
  await b.close(); console.log('ok');
})();
