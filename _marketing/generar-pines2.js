// Pines de las ciudades añadidas el 6 dic (mismo diseño que generar-pines.js). Uso: cd _marketing/pins && node ../generar-pines2.js
const { chromium } = require('playwright');
const V='#1f8a5b', A='#b7791f', R='#b83c3c';
const C = [
 ['castellon','Castellón','53 ºf','Muy dura',R,'De las aguas más duras de España'],
 ['palma-de-mallorca','Palma','25–31 ºf','Casi dura',A,'Lavavajillas y si compensa un descalcificador'],
 ['hospitalet-de-llobregat',"L'Hospitalet",'40 ºf','Muy dura',R,'Qué hacer con tanta cal en casa'],
 ['bilbao','Bilbao','6–10 ºf','Blanda',V,'Por qué no necesitas descalcificador'],
 ['granada','Granada','8–12 ºf','Blanda',V,'Gracias al agua de Sierra Nevada'],
 ['cordoba','Córdoba','6 ºf','Blanda',V,'Dureza por barriadas y qué hacer en casa'],
 ['valladolid','Valladolid','10 ºf','Blanda',V,'De dónde viene y qué hacer en casa'],
 ['vigo','Vigo','1,5 ºf','Muy blanda',V,'De las más blandas de España'],
 ['a-coruna','A Coruña','3,3 ºf','Muy blanda',V,'Por qué no necesitas descalcificador'],
 ['almeria','Almería','14–54 ºf','Depende del barrio',R,'En La Joya, hasta 54 ºf: mira el tuyo'],
 ['santander','Santander','20 ºf','Medianamente dura',A,'Lavavajillas y descalcificador'],
 ['oviedo','Oviedo','12–23 ºf','Medianamente dura',A,'Depende de la zona: mira la tuya'],
 ['cartagena','Cartagena','12–21 ºf','Medianamente dura',A,'Y en La Manga, más cal que en la ciudad'],
 ['pamplona','Pamplona','12,7 ºf','Poco dura',V,'Qué poner en el lavavajillas'],
 ['san-sebastian','San Sebastián','5–6 ºf','Muy blanda',V,'En todos los barrios'],
 ['burgos','Burgos','4,6 ºf','Muy blanda',V,'De dónde viene y por qué no tiene cal'],
 ['gijon','Gijón','8–12 ºf','Blanda',V,'Dureza por barrios'],
 ['albacete','Albacete','28 ºf','Casi dura',A,'Ciudad, pedanías y lavavajillas'],
 ['las-palmas-de-gran-canaria','Las Palmas','5–16 ºf','Blanda',V,'Casi toda la ciudad bebe agua desalada'],
 ['santa-cruz-de-tenerife','Santa Cruz','6–23 ºf','Depende del barrio',A,'De 6 a 22 ºf según el barrio'],
];
const page=(city,val,lab,col,sub)=>`<html><head><style>
*{margin:0;box-sizing:border-box}body{width:1000px;height:1500px;font-family:'DejaVu Sans',Arial,sans-serif;background:linear-gradient(170deg,#e8f3fa 0%,#ffffff 55%,#e8f3fa 100%);color:#1d2730;display:flex;flex-direction:column;padding:90px 80px}
.k{font-size:40px;color:#0b5d8c;font-weight:700;letter-spacing:2px;text-transform:uppercase}
h1{font-size:${city.length>40?84:96}px;line-height:1.05;color:#073b5a;margin-top:30px}
.card{margin-top:70px;background:#fff;border:3px solid #dbe5ec;border-radius:40px;padding:60px;text-align:center;box-shadow:0 20px 50px rgba(7,59,90,.12)}
.v{font-size:${val.length>7?150:170}px;font-weight:800;color:${col};line-height:1}
.l{display:inline-block;margin-top:30px;font-size:46px;font-weight:700;color:#fff;background:${col};padding:14px 40px;border-radius:999px}
.s{margin-top:60px;font-size:50px;line-height:1.25;color:#1d2730}
.f{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:34px;color:#5b6b78}
.b{font-size:44px;font-weight:800;color:#0b5d8c}
.drop{width:70px;height:70px;background:#2aa5c9;border-radius:0 50% 50% 50%;transform:rotate(45deg);display:inline-block;margin-right:20px;vertical-align:middle}
</style></head><body>
<div class="k">Datos oficiales SINAC 2026</div>
<h1>${city}</h1>
<div class="card"><div class="v">${val}</div><div class="l">${lab}</div></div>
<div class="s">${sub}</div>
<div class="f"><div><span class="drop"></span><span class="b">miaguadelgrifo.es</span></div><div></div></div>
</body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:1500}});
for(const [s,c,v,l,col,sub] of C){await p.setContent(page('¿Qué dureza tiene el agua en '+c+'?',v,l,col,sub));await p.screenshot({path:`pin-${s}.png`});}
await b.close();})();
