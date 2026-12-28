const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.setViewportSize({width:400,height:400});
await p.setContent(`<body style="margin:0;width:400px;height:400px;background:#0b5d8c;display:flex;align-items:center;justify-content:center"><div style="width:170px;height:170px;background:#fff;border-radius:0 50% 50% 50%;transform:rotate(45deg);display:flex;align-items:center;justify-content:center"><div style="transform:rotate(-45deg);font:800 64px 'DejaVu Sans',Arial;color:#0b5d8c">ºf</div></div></body>`);
await p.screenshot({path:'x/x-perfil.png'});
await p.setViewportSize({width:1500,height:500});
const chips=[['Madrid','4,7 ºf','#1f8a5b'],['Sevilla','12,3 ºf','#1f8a5b'],['Barcelona','26,7 ºf','#c9822b'],['Valencia','42 ºf','#b83c3c'],['Castellón','52,8 ºf','#b83c3c']].map(([c,v,col])=>`<div style="background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.25);border-radius:18px;padding:12px 18px;min-width:140px"><div style="font-size:22px;opacity:.9">${c}</div><div style="font-size:28px;font-weight:800;color:#fff;white-space:nowrap"><span style="display:inline-block;width:14px;height:14px;border-radius:50%;background:${col};margin-right:8px;vertical-align:middle"></span>${v}</div></div>`).join('');
await p.setContent(`<body style="margin:0;width:1500px;height:500px;background:linear-gradient(120deg,#073b5a,#0b5d8c 60%,#2aa5c9);font-family:'DejaVu Sans',Arial;color:#fff;box-sizing:border-box;padding:70px 60px 0 430px;overflow:hidden">
<div style="font-size:24px;letter-spacing:3px;font-weight:700;color:#bfe6f5">DATOS OFICIALES · SINAC 2026</div>
<div style="font-size:58px;font-weight:800;margin-top:8px;line-height:1.08;white-space:nowrap">¿Cuánta cal tiene el agua<br>de tu ciudad?</div>
<div style="display:flex;gap:16px;margin-top:30px">${chips}</div>
<div style="font-size:32px;font-weight:700;margin-top:26px;color:#e8f3fa">miaguadelgrifo.es</div></body>`);
await p.screenshot({path:'x/x-banner.png'});await b.close();})();
