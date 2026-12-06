// uso: node render.js <ciudad>  -> tiktok-<ciudad>.mp4 (necesita servidor en :8765 sirviendo la raíz del repo)
const { chromium } = require('playwright'); const {spawn}=require('child_process'); const fs=require('fs');
const C=JSON.parse(fs.readFileSync(__dirname+'/'+(process.env.DATOS||'ciudades.json')))[process.argv[2]];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('http://localhost:8765/_marketing/video/'+(process.env.ESCENA||'escena2')+'.html#'+encodeURIComponent(JSON.stringify(C)),{waitUntil:'load',timeout:30000});
await p.waitForTimeout(3000);
const out=`${__dirname}/tiktok-${process.argv[2]}.tmp.mp4`;
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate','30','-i','-','-i',__dirname+'/musica.wav','-shortest','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',out],{stdio:['pipe','ignore','inherit']});let dead=false;ff.on('close',()=>{dead=true});
const N=Math.round((+process.env.DURACION||20.5)*30);
for(let i=0;i<N;i++){if(dead)throw new Error('ffmpeg terminó antes de tiempo');await p.evaluate(t=>render(t),i/30);const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end(); await new Promise(r=>ff.on('close',c=>{if(c===0)fs.renameSync(out,out.replace('.tmp',''));r();})); await b.close();})();
