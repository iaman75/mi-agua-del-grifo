// uso: node render.js <escena.html> <salida_sin_audio.mp4> <eventos.json>   (servidor en :8765 sirviendo la raíz del repo)
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const fs = require('fs');
(async () => {
  const [html, out, evf] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => { console.error('ERROR en la página:', e.message); process.exit(1); });
  await p.goto('http://localhost:' + (process.env.PORT || 8765) + '/_marketing/video/estilos/' + html + (process.env.ITEM ? '#' + encodeURIComponent(process.env.ITEM) : ''), { waitUntil: 'load', timeout: 30000 });
  await p.waitForFunction(() => window.listo === true, null, { timeout: 30000 });
  await p.evaluate(() => document.fonts.ready);
  const DUR = await p.evaluate(() => window.DUR);
  fs.writeFileSync(evf, JSON.stringify(await p.evaluate(() => window.EVENTOS)));
  const ff = spawn('ffmpeg', ['-y', '-f', 'image2pipe', '-framerate', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-maxrate', '4500k', '-bufsize', '9000k', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'ignore', 'inherit'] });
  const N = Math.round(DUR * 30);
  for (let i = 0; i < N; i++) { await p.evaluate(t => render(t), i / 30); const buf = await p.screenshot({ type: 'jpeg', quality: 93 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log(DUR);
})();
