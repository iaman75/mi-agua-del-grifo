// uso: node vista.js <escena.html> <ciudades|temas> <clave> <salida.jpg> <t1,t2,...>   (servidor en :8765)
const { chromium } = require('playwright'); const fs = require('fs'); const { execSync } = require('child_process');
(async () => {
  const [html, cola, clave, out, ts] = process.argv.slice(2);
  const D = JSON.parse(fs.readFileSync(__dirname + '/../' + cola + '.json'))[clave]; D.clave = clave; if (!D.tipo) D.tipo = 'ciudad';
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('http://localhost:8765/_marketing/video/estilos/' + html + '#' + encodeURIComponent(JSON.stringify(D)));
  await p.waitForFunction(() => window.listo === true, null, { timeout: 20000 });
  const T = ts.split(','); const fs2 = [];
  for (const t of T) { await p.evaluate(t => render(t), +t); const f = `/tmp/claude-0/fr/v_${t}.jpg`; await p.screenshot({ path: f, type: 'jpeg', quality: 55 }); fs2.push(f); }
  await b.close();
  execSync(`ffmpeg -loglevel error -y ${fs2.map(f => '-i ' + f).join(' ')} -filter_complex "${fs2.map((_, i) => `[${i}]scale=216:-1[v${i}];`).join('')}${fs2.map((_, i) => `[v${i}]`).join('')}hstack=${fs2.length}" ${out}`);
})();
