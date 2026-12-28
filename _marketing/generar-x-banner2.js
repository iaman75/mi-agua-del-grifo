const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.setViewportSize({width:1500,height:500});
const svg=`<svg width="520" height="500" viewBox="0 0 520 500" xmlns="http://www.w3.org/2000/svg">
<defs>
 <radialGradient id="oc" cx="38%" cy="35%" r="70%"><stop offset="0" stop-color="#6fd0f2"/><stop offset=".55" stop-color="#1f8fc4"/><stop offset="1" stop-color="#0a4f78"/></radialGradient>
 <radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset=".6" stop-color="#7fd6f5" stop-opacity=".35"/><stop offset="1" stop-color="#7fd6f5" stop-opacity="0"/></radialGradient>
 <linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#c9d6df"/><stop offset="1" stop-color="#7b8f9c"/></linearGradient>
 <linearGradient id="metalh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8aa0ad"/><stop offset=".5" stop-color="#f4f8fb"/><stop offset="1" stop-color="#8aa0ad"/></linearGradient>
 <linearGradient id="drop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9f9ff"/><stop offset="1" stop-color="#5cc6ee"/></linearGradient>
 <clipPath id="g"><circle cx="300" cy="320" r="150"/></clipPath>
</defs>
<circle cx="300" cy="320" r="200" fill="url(#glow)"/>
<circle cx="300" cy="320" r="150" fill="url(#oc)"/>
<g clip-path="url(#g)" fill="#3fbf7f" opacity=".95">
 <path d="M170 230c30-25 70-30 95-15 20 12 15 35-5 45-25 12-20 35 5 45 25 10 20 40-10 50-35 12-70-5-85-35-15-30-25-65 0-90z"/>
 <path d="M300 200c40-10 85 0 110 25 15 15 5 35-20 35-30 0-40 20-25 40 20 25 5 55-30 60-30 5-45-20-40-45 5-30-25-35-30-60-5-25 10-50 35-55z"/>
 <path d="M330 400c30-10 70 0 85 20 10 15-10 30-40 30-30 0-60-10-60-25 0-10 5-20 15-25z"/>
 <path d="M200 420c20-5 40 5 40 20s-25 25-45 15c-15-8-10-30 5-35z"/>
</g>
<g clip-path="url(#g)" fill="none" stroke="#ffffff" stroke-opacity=".22" stroke-width="2">
 <ellipse cx="300" cy="320" rx="150" ry="50"/><ellipse cx="300" cy="320" rx="150" ry="105"/>
 <ellipse cx="300" cy="320" rx="55" ry="150"/><ellipse cx="300" cy="320" rx="110" ry="150"/>
 <line x1="150" y1="320" x2="450" y2="320"/>
</g>
<circle cx="300" cy="320" r="150" fill="none" stroke="#bfefff" stroke-opacity=".5" stroke-width="3"/>
<ellipse cx="245" cy="250" rx="45" ry="22" fill="#fff" opacity=".18" transform="rotate(-30 245 250)"/>
<!-- grifo -->
<rect x="60" y="40" width="40" height="70" rx="6" fill="url(#metalh)"/>
<rect x="30" y="30" width="100" height="20" rx="8" fill="url(#metal)"/>
<rect x="66" y="10" width="28" height="24" rx="6" fill="url(#metal)"/>
<rect x="20" y="16" width="120" height="14" rx="7" fill="url(#metal)"/>
<path d="M90 70 H250 a50 50 0 0 1 50 50 V150 H262 V125 a18 18 0 0 0 -18 -18 H90 z" fill="url(#metal)" stroke="#6f8593" stroke-width="2"/>
<rect x="256" y="148" width="50" height="16" rx="5" fill="url(#metalh)"/>
<path d="M281 172 C281 172 262 196 262 210 a19 19 0 0 0 38 0 C300 196 281 172 281 172z" fill="url(#drop)" stroke="#ffffff" stroke-opacity=".7" stroke-width="2"/>
<ellipse cx="274" cy="205" rx="4" ry="7" fill="#fff" opacity=".8"/>
</svg>`;
const chips=[['Madrid','4,7 ºf','#2ecc71'],['Sevilla','12,3 ºf','#2ecc71'],['Barcelona','26,7 ºf','#f0a33a'],['Valencia','42 ºf','#e05555']].map(([c,v,col])=>`<div style="background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.22);border-radius:16px;padding:10px 16px"><div style="font-size:20px;opacity:.9">${c}</div><div style="font-size:26px;font-weight:800;white-space:nowrap"><span style="display:inline-block;width:13px;height:13px;border-radius:50%;background:${col};margin-right:8px;vertical-align:middle"></span>${v}</div></div>`).join('');
await p.setContent(`<body style="margin:0;width:1500px;height:500px;overflow:hidden;background:radial-gradient(circle at 82% 60%,#1c9fd0 0,#0b5d8c 38%,#062f4a 100%);font-family:'DejaVu Sans',Arial;color:#fff;position:relative">
<div style="position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.5) 1px,transparent 1.5px);background-size:46px 46px;opacity:.12"></div>
<div style="position:absolute;left:410px;top:64px;width:700px">
 <div style="font-size:22px;letter-spacing:3px;font-weight:700;color:#bfe6f5">DATOS OFICIALES · 31 CIUDADES</div>
 <div style="font-size:54px;font-weight:800;margin-top:10px;line-height:1.1">¿Cuánta cal tiene<br>el agua de tu ciudad?</div>
 <div style="display:flex;gap:14px;margin-top:26px">${chips}</div>
 <div style="font-size:30px;font-weight:700;margin-top:24px;color:#e8f3fa">💧 miaguadelgrifo.es</div>
</div>
<div style="position:absolute;right:10px;top:8px;transform:scale(.92);transform-origin:top right">${svg}</div>
</body>`);
await p.screenshot({path:'x/x-banner.png'});await b.close();})();
