const { chromium } = require('playwright');
const C = [
 ['valencia','Valencia','42 ºf','Muy dura','#b83c3c','Por qué sale tanta cal y qué hacer'],
 ['madrid','Madrid','0–5 ºf','Muy blanda','#1f8a5b','Datos por distritos y qué significa en casa'],
 ['barcelona','Barcelona','20–43 ºf','Dura según la zona','#b83c3c','Dureza por zonas y si compensa descalcificar'],
 ['alicante','Alicante','16,6 ºf','Medianamente dura','#b7791f','Cambia mucho por barrios: mira el tuyo'],
 ['sevilla','Sevilla','12 ºf','Blanda','#1f8a5b','De dónde viene y qué hacer en casa'],
 ['malaga','Málaga','10 ºf','Blanda','#1f8a5b','Gracias a la ósmosis de El Atabal'],
 ['zaragoza','Zaragoza','15–21 ºf','Medianamente dura','#b7791f','Ya no es tan dura gracias a Yesa'],
 ['murcia','Murcia','27,8 ºf','Casi dura','#b7791f','Y en pedanías, hasta 40 ºf'],
 ['elche','Elche','34,4 ºf','Dura','#b83c3c','Consejos para lavavajillas y descalcificador'],
 ['benidorm','Benidorm','20,8 ºf','Medianamente dura','#b7791f','Qué hacer con la cal en casa o en el apartamento'],
 ['alcoy','Alcoy','24–33 ºf','Medianamente dura a dura','#b7791f','Dureza por redes y cómo ajustar el lavavajillas'],
];
const page = (city,val,lab,col,sub,url)=>`<html><head><style>
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:'DejaVu Sans',Arial,sans-serif;background:linear-gradient(170deg,#e8f3fa 0%,#ffffff 55%,#e8f3fa 100%);color:#1d2730;display:flex;flex-direction:column;padding:70px 80px}
.k{font-size:40px;color:#0b5d8c;font-weight:700;letter-spacing:2px;text-transform:uppercase}
h1{font-size:84px;line-height:1.05;color:#073b5a;margin-top:30px}
.card{margin-top:45px;background:#fff;border:3px solid #dbe5ec;border-radius:40px;padding:60px;text-align:center;box-shadow:0 20px 50px rgba(7,59,90,.12)}
.v{font-size:170px;font-weight:800;color:${col};line-height:1}
.l{display:inline-block;margin-top:30px;font-size:46px;font-weight:700;color:#fff;background:${col};padding:14px 40px;border-radius:999px}
.s{margin-top:40px;font-size:46px;line-height:1.25;color:#1d2730}
.f{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:34px;color:#5b6b78}
.b{font-size:44px;font-weight:800;color:#0b5d8c}
.drop{width:70px;height:70px;background:#2aa5c9;border-radius:0 50% 50% 50%;transform:rotate(45deg);display:inline-block;margin-right:20px;vertical-align:middle}
</style></head><body>
<div class="k">Datos oficiales SINAC 2026</div>
<h1>${city}</h1>
<div class="card"><div class="v">${val}</div><div class="l">${lab}</div></div>
<div class="s">${sub}</div>
<div class="f"><div><span class="drop"></span><span class="b">miaguadelgrifo.es</span></div><div>${url}</div></div>
</body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [s,c,v,l,col,sub] of C){await p.setContent(page('¿Qué dureza tiene el agua en '+c+'?',v,l,col,sub,''));await p.screenshot({path:`../_marketing/feed/feed-${s}.png`});}
await p.setContent(page('¿Cómo de dura es el agua de tu casa?','?','Calcúlalo gratis','#0b5d8c','Calculadora de dureza: cal, lavavajillas y descalcificador en 1 minuto',''));await p.screenshot({path:'../_marketing/feed/feed-calculadora.png'});
await b.close();})();
