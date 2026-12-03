const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.setViewportSize({width:720,height:720});
await p.setContent(`<body style="margin:0;width:720px;height:720px;background:#0b5d8c;display:flex;align-items:center;justify-content:center"><div style="width:300px;height:300px;background:#fff;border-radius:0 50% 50% 50%;transform:rotate(45deg);display:flex;align-items:center;justify-content:center"><div style="transform:rotate(-45deg);font:800 110px 'DejaVu Sans',Arial;color:#0b5d8c">ºf</div></div></body>`);
await p.screenshot({path:'marca/perfil.png'});
await p.setViewportSize({width:1640,height:624});
await p.setContent(`<body style="margin:0;width:1640px;height:624px;background:linear-gradient(120deg,#073b5a,#0b5d8c 60%,#2aa5c9);font-family:'DejaVu Sans',Arial;color:#fff;display:flex;flex-direction:column;justify-content:center;padding-left:420px;box-sizing:border-box"><div style="font-size:84px;font-weight:800">Mi Agua del Grifo</div><div style="font-size:40px;margin-top:20px;opacity:.95">Dureza del agua en tu ciudad, con datos oficiales</div><div style="font-size:34px;margin-top:30px;font-weight:700;color:#e8f3fa">miaguadelgrifo.es</div></body>`);
await p.screenshot({path:'marca/portada.png'});await b.close();})();
