// uso: node render.js <ciudad>  -> tiktok-<ciudad>.mp4 (necesita servidor en :8765 sirviendo la raíz del repo)
const { chromium } = require('playwright'); const {spawn}=require('child_process'); const fs=require('fs');
const C=JSON.parse(fs.readFileSync(__dirname+'/ciudades.json'))[process.argv[2]];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('http://localhost:8765/_marketing/video/escena.html#'+encodeURIComponent(JSON.stringify(C)),{waitUntil:'load',timeout:30000});
await p.waitForTimeout(1500);
const out=`${__dirname}/tiktok-${process.argv[2]}.tmp.mp4`;
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate','30','-i','-','-f','lavfi','-i','aevalsrc=0.06*sin(2*PI*220*t)*(0.5+0.5*sin(2*PI*0.5*t))+0.05*sin(2*PI*277.2*t)+0.04*sin(2*PI*329.6*t):s=44100,volume=0.6,afade=t=in:d=1,afade=t=out:st=15:d=1.5','-shortest','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',out],{stdio:['pipe','ignore','inherit']});
const N=Math.round(16.5*30);
for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/30);const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end(); await new Promise(r=>ff.on('close',c=>{if(c===0)fs.renameSync(out,out.replace('.tmp',''));r();})); await b.close();})();
