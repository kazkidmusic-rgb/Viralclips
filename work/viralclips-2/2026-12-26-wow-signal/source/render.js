const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const t=JSON.parse(fs.readFileSync('out/timing.json'));const times=process.argv[2]?process.argv[2].split(',').map(Number):null;const FPS=24,N=Math.round(t.dur*FPS),K=4;
(async()=>{const dir=times?'out/test':'out/fr';fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});
await Promise.all([...Array(K).keys()].map(async k=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+path.resolve('src/index.html'));await p.evaluate(t=>init(t),t);
const list=times||[...Array(N).keys()];for(let i=k;i<list.length;i+=K){const T=times?list[i]:i/FPS;const d=await p.evaluate(T=>{frame(T);return main.toDataURL('image/jpeg',.93)},T);fs.writeFileSync(`${dir}/${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}await b.close()}));console.log('ok',N)})()
