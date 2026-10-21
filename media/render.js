const {chromium}=require('/opt/node22/lib/node_modules/playwright');
const {spawn}=require('child_process');const fs=require('fs');const path=require('path');
(async()=>{
  const mode=process.argv[2]||'stills';
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
  p.on('pageerror',e=>console.error('PAGEERR',e));
  await p.goto('file://'+path.resolve(__dirname,'delegation-inspected.html')+'?capture');
  await p.evaluate(()=>document.fonts.load('700 40px Inter').then(()=>document.fonts.ready));
  const T=await p.evaluate(()=>TOTAL);console.log('total',T);
  const grab=async t=>Buffer.from((await p.evaluate(t=>{renderAt(t);return document.getElementById('c').toDataURL('image/png')},t)).split(',')[1],'base64');
  if(mode==='stills'){const ts=process.argv.slice(3).map(Number);fs.mkdirSync(path.join(__dirname,'stills'),{recursive:true});
    for(const t of ts)fs.writeFileSync(path.join(__dirname,'stills')+`/t${t}.png`,await grab(t));}
  else{const fps=30,N=Math.round((T+1.5)*fps);
    const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate',String(fps),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','slow','-movflags','+faststart',process.argv[3]],{stdio:['pipe','ignore','inherit']});
    for(let i=0;i<N;i++){const buf=await grab(Math.min(i/fps,T-0.001));if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%300===0)console.log(i,'/',N)}
    ff.stdin.end();await new Promise(r=>ff.on('close',r));}
  await b.close();
})();
