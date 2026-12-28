const { chromium } = require('playwright');
(async()=>{
  const [,, q, out, w, h] = process.argv;
  const b = await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--enable-webgl']});
  const p = await b.newPage({viewport:{width:+w,height:+h}, deviceScaleFactor:2});
  const logs=[]; p.on('console', m=>logs.push(m.type()+': '+m.text())); p.on('pageerror', e=>logs.push('ERR '+e.message));
  await p.goto('http://localhost:8765/banner.html?'+q);
  try { await p.waitForFunction('window.__done===true',null,{timeout:180000}); } catch(e){ logs.push('timeout'); }
  await p.waitForTimeout(500);
  await p.locator('#wrap').screenshot({path:out});
  console.log(logs.slice(0,20).join('\n'));
  await b.close();
})();
