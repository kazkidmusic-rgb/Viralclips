const W=1080,H=1920,INK='#26262b',PAPER='#eee7d8',RED='#b3362c',YEL='#d9a520';
let ctx,seed=1,cnt=0,limit=1e9,tip=null,LW=1;
const rnd=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
const J=a=>(rnd()-.5)*2*a, cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), ease=x=>{x=cl(x);return x*x*(3-2*x)}, lerp=(a,b,t)=>a+(b-a)*t;
function smooth(p){if(p.length<3)return p;const o=[];for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],d=p[i+2]||c;for(let k=0;k<8;k++){const t=k/8,t2=t*t,t3=t2*t;o.push([0,1].map(j=>.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t2+(3*b[j]-a[j]-3*c[j]+d[j])*t3)))}}o.push(p[p.length-1]);return o}
// pencil stroke: a few loose passes
function P(p,o={}){const {w=4,a=.75,n=2,j=2.2,c=INK,s=true}=o;cnt++;if(cnt>limit)return;const q=s?smooth(p):p;ctx.strokeStyle=c;ctx.lineCap='round';ctx.lineJoin='round';
 for(let k=0;k<n;k++){const ox=J(j),oy=J(j);ctx.globalAlpha=a*(.7+rnd()*.3);ctx.lineWidth=w*LW*(.7+rnd()*.5);ctx.beginPath();q.forEach((v,i)=>{const x=v[0]+ox+J(j*.35),y=v[1]+oy+J(j*.35);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.stroke()}ctx.globalAlpha=1;tip=q[q.length-1]}
const L=(x1,y1,x2,y2,o)=>P([[x1,y1],[(x1+x2)/2+J(3),(y1+y2)/2+J(3)],[x2,y2]],{s:false,...o});
const ell=(x,y,rx,ry,a0=0,a1=6.6)=>{const r=[];for(let i=0;i<=16;i++){const t=a0+(a1-a0)*i/16;r.push([x+Math.cos(t)*rx,y+Math.sin(t)*ry])}return r};
function F(p,c=PAPER,a=1,sm=true){cnt++;if(cnt>limit)return;const q=sm?smooth(p):p;ctx.globalAlpha=a;ctx.fillStyle=c;ctx.beginPath();q.forEach((v,i)=>i?ctx.lineTo(...v):ctx.moveTo(...v));ctx.closePath();ctx.fill();ctx.globalAlpha=1}
// scribbled shading inside a shape
function Hh(p,o={}){const {ang=-.9,sp=13,w=4,a=.5,c=INK,sm=true}=o;const q=sm?smooth(p):p;const xs=q.map(v=>v[0]),ys=q.map(v=>v[1]);const x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys),cx=(x0+x1)/2,cy=(y0+y1)/2,R=Math.hypot(x1-x0,y1-y0)/2+10;
 ctx.save();ctx.beginPath();q.forEach((v,i)=>i?ctx.lineTo(...v):ctx.moveTo(...v));ctx.closePath();ctx.clip();const ca=Math.cos(ang),sa=Math.sin(ang);ctx.strokeStyle=c;ctx.lineCap='round';
 let k=0;for(let d=-R;d<R;d+=sp){if(k++%5==0){cnt++}if(cnt>limit)break;ctx.globalAlpha=a*(.6+rnd()*.5);ctx.lineWidth=w*LW*(.6+rnd()*.7);const e=d+J(sp*.5),f=d+J(sp*.5);const A=[cx-R*ca-e*sa,cy-R*sa+e*ca],B=[cx+R*ca-f*sa,cy+R*sa+f*ca];ctx.beginPath();ctx.moveTo(...A);ctx.quadraticCurveTo(cx-d*sa+J(8),cy+d*ca+J(8),...B);ctx.stroke();if(d*d<R*R/4)tip=[cx-d*sa,cy+d*ca]}ctx.restore();ctx.globalAlpha=1}
const box=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y]];
function dark(p,o={}){Hh(p,{sp:9,w:7,a:.8,...o});Hh(p,{sp:12,w:6,a:.7,ang:.8,...o,...(o.ang2?{ang:o.ang2}:{})})}

function manHead(x,y,r,o={}){const {eye=1,smile=.5,glow=false}=o;
 F(ell(x,y,r*.8,r*1.12),glow?'#f4eede':PAPER);P(ell(x,y,r*.8,r*1.12),{w:r*.07+1.5,n:3});
 for(const s of[-1,1]){const e=ell(x+s*r*.34,y-r*.12,r*.2,r*.3*eye);F(e,INK,.95);P(e,{w:r*.05+1.5,n:3,j:Math.max(1.5,r*.03)});if(r>55)F(ell(x+s*r*.34,y-r*.08,r*.035,r*.035),'#f4eede')}
 const m0=[x-r*.6,y+r*(.42-.1*smile)],m1=[x+r*.6,y+r*(.4-.12*smile)],my=y+r*(.6+.08*smile);const up=[m0,[x-r*.28,my-r*.04],[x,my],[x+r*.28,my-r*.04],m1];
 if(r>55){const lo=[m1,[x+r*.3,my+r*.13],[x,my+r*.2],[x-r*.3,my+r*.13],m0];const q=[...up,...lo];F(q,INK,.9);for(let i=-5;i<=5;i++){const tx=x+i*r*.095,ty=my-r*.02-Math.abs(i)*r*.017+r*.012;const th=r*(.15-Math.abs(i)*.018);F([[tx-r*.036,ty],[tx+r*.036,ty],[tx+J(r*.012),ty+th],[tx-r*.036,ty]],'#f4eede',1,false)}P(q,{w:r*.035+1.5})}else P(up,{w:r*.06+1.5});
 // hat
 const cr=[[x-r*.68,y-r*.72],[x-r*.6,y-r*1.75],[x,y-r*1.86],[x+r*.6,y-r*1.75],[x+r*.68,y-r*.72]];F(cr,PAPER);dark(cr,{sp:Math.max(5,r*.1),w:Math.max(3,r*.1)});
 const b=ell(x,y-r*.72,r*1.42,r*.17);F(b,INK,.75);P(b,{w:r*.08+2,n:3});if(o.rim){P(cr,{c:'#cfc7b6',w:4,a:.55});P(b,{c:'#cfc7b6',w:4,a:.55})}}
function hand(x,y,s,dir,spread=1){for(let i=0;i<4;i++){const a=(i-1.5)*.2*spread;const dx=Math.sin(a)+dir*.12,L1=s*(1+.12*(i%2));P([[x+(i-1.5)*s*.08,y],[x+dx*L1*.55+(i-1.5)*s*.07,y+L1*.5],[x+dx*L1,y+L1]],{w:Math.max(3,s*.13),a:.95,n:2});if(s>55)P([[x+(i-1.5)*s*.08+dx*L1*.12,y+L1*.12],[x+dx*L1*.55+(i-1.5)*s*.07,y+L1*.5],[x+dx*L1*.95,y+L1*.95]],{w:s*.05,a:.95,n:1,j:.6,c:'#e6decd'})}P([[x-dir*s*.1,y],[x-dir*s*.32,y+s*.35]],{w:Math.max(3,s*.09),a:.9})}
function man(x,y,h,o={}){const {sway=0,tilt=0}=o;const r=h*.085,ty=y-h+r*1.9,s=h/700,hx=x+sway;
 const co=[[hx-45*s,ty+r*1.2],[hx-88*s,ty+r*2],[x-80*s,y-h*.42],[x-104*s,y-20*s],[x-30*s,y-6*s],[x+30*s,y-6*s],[x+104*s,y-20*s],[x+80*s,y-h*.42],[hx+88*s,ty+r*2],[hx+45*s,ty+r*1.2]];
 if(o.headFirst)manHead(hx+tilt,ty,r,o);
 F([...co,co[0]]);dark([...co,co[0]],{sp:Math.max(5,10*s),w:Math.max(3,8*s)});P([...co,co[0]],{w:4*s+1.5,n:3});
 for(const d of[-1,1]){const up=d==1&&o.reach;const sh=[hx+d*78*s,ty+r*2.1],el=up?[hx+150*s,ty+r*4.2]:[x+d*125*s,y-h*.5],wr=up?o.reach:[x+d*118*s,y-h*.27];P([sh,el,wr],{w:24*s,a:.8,n:3,j:3*s});if(!up)hand(wr[0],wr[1],80*s,d);else hand(wr[0],wr[1],80*s,d,.8)}
 L(hx-10*s,ty+r*1.1,hx-10*s,ty+r*1.5,{w:9*s});if(!o.headFirst)manHead(hx+tilt,ty,r,o)}

function word(t,x,y,s,rot=-.05,a=.85){cnt+=3;if(cnt>limit)return;ctx.save();ctx.translate(x+J(1.5),y+J(1.5));ctx.rotate(rot+J(.006));ctx.font=s+'px Gochi';ctx.textAlign='center';ctx.fillStyle=RED;ctx.globalAlpha=a;ctx.fillText(t,0,0);ctx.strokeStyle=RED;ctx.lineWidth=2;ctx.strokeText(t,J(2),J(2));ctx.restore();ctx.globalAlpha=1}
function house(x,y,s,lit){const b=box(x,y-200*s,230*s,200*s);F(b,PAPER,1,false);P(b,{s:false,w:4});const r=[[x-25*s,y-195*s],[x+115*s,y-330*s],[x+255*s,y-195*s],[x-25*s,y-195*s]];F(r,PAPER,1,false);Hh(r,{sm:false,sp:11,a:.55});P(r,{s:false,w:4});const d=box(x+30*s,y-105*s,55*s,105*s);P(d,{s:false});Hh(d,{sm:false,sp:9});const w=box(x+130*s,y-140*s,65*s,60*s);if(lit)F(w,YEL,.75,false);P(w,{s:false});L(x+162*s,y-140*s,x+162*s,y-80*s);L(x+130*s,y-110*s,x+195*s,y-110*s)}
function tree(x,y,h,sw,k){const w=h*.05;const b=[[x-w,y],[x-w*.6,y-h*.5],[x+sw-w*.3,y-h],[x+sw+w*.3,y-h],[x+w*.6,y-h*.5],[x+w,y]];F(b);Hh(b,{ang:1.45,sp:7,w:4,a:.75});P(b,{w:4});for(let i=0;i<6;i++){const f=.4+i*.1,d=(i+k)%2?1:-1,bx=x+sw*f,by=y-h*f,l=h*(.27-.022*i);const ex=bx+d*l+sw*.6,ey=by-l*.6;P([[bx,by],[bx+d*l*.5,by-l*.2],[ex,ey]],{w:5-i*.4});P([[bx+d*l*.5,by-l*.2],[bx+d*l*.55+sw*.4,by-l*.65]],{w:3});P([[bx+d*l*.72,by-l*.36],[ex+d*l*.12,ey+l*.42]],{w:2.5})}}
function moon(x,y,r){Hh(ell(x,y,r*2.1,r*2.1),{sp:22,a:.13,w:5});F(ell(x,y,r,r),'#f8f3e6');P(ell(x,y,r,r),{w:4,n:2});P(ell(x-r*.3,y-r*.2,r*.2,r*.15),{w:2,a:.4});P(ell(x+r*.3,y+r*.35,r*.14,r*.1),{w:2,a:.4})}

function pencil(x,y,wob){ctx.save();ctx.translate(x,y);ctx.rotate(.55+wob);const save=limit;limit=1e9;
 const b=[[-20,-70],[-20,-560],[20,-560],[20,-70],[-20,-70]];F([[0,0],[-20,-70],[20,-70],[0,0]],'#e8cfa4',1,false);F([[0,0],[-7,-24],[7,-24],[0,0]],INK,1,false);F(b,RED,.9,false);L(-6,-72,-6,-558,{w:3,a:.4});P([[0,0],[-20,-70],[-20,-560],[20,-560],[20,-70],[0,0]],{s:false,w:4});
 // child's hand
 const h=[[-52,-120],[-70,-190],[-50,-270],[20,-320],[130,-330],[330,-260],[340,-120],[150,-110],[60,-90],[-10,-85],[-52,-120]];F(h,'#f4eee1');P(h,{w:5,n:2});P([[-52,-125],[10,-150],[60,-135]],{w:4});P([[-66,-185],[5,-205],[70,-185]],{w:4});P([[-52,-250],[10,-260],[80,-240]],{w:4});
 const sl=[[300,-300],[900,-420],[900,40],[300,-70],[300,-300]];F(sl);Hh(sl,{c:RED,sp:12,w:6,a:.62});P(sl,{w:5});limit=save;ctx.restore()}

const cam=(z,cx,cy,r=0)=>{ctx.translate(W/2,H/2);ctx.scale(z,z);ctx.rotate(r);ctx.translate(-cx,-cy)};
function count(f){const s=seed,l=limit;limit=1e9;cnt=0;ctx.save();ctx.beginPath();ctx.rect(0,0,0,0);ctx.clip();f();ctx.restore();const n=cnt;seed=s;limit=l;cnt=0;return n}

let Q,CUT,DUR,CH,paper,grain,layer,lc,main,mc;
async function init(t){Q=t.lines;CUT=t.cuts;DUR=t.dur;CH=t.chunks;
 for(const [n,u]of[['Gochi','gochi-hand-latin-400-normal.woff2'],['Patrick','patrick-hand-latin-400-normal.woff2']]){const f=new FontFace(n,`url(${u})`);await f.load();document.fonts.add(f)}
 const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};main=document.getElementById('c');mc=main.getContext('2d');layer=mk(W,H);lc=layer.getContext('2d');
 paper=mk(W,H);let g=paper.getContext('2d');g.fillStyle=PAPER;g.fillRect(0,0,W,H);seed=7;let im=g.getImageData(0,0,W,H);for(let i=0;i<im.data.length;i+=4){const n=J(9);im.data[i]+=n;im.data[i+1]+=n;im.data[i+2]+=n}g.putImageData(im,0,0);
 grain=mk(W,H);g=grain.getContext('2d');im=g.createImageData(W/2,H/2);for(let i=0;i<im.data.length;i+=4)im.data[i+3]=Math.pow(rnd(),2.2)*165;const tmp=mk(W/2,H/2);tmp.getContext('2d').putImageData(im,0,0);g.drawImage(tmp,0,0,W,H)}
function frame(T){let i=CUT.length-1;while(CUT[i].at>T)i--;const sc=CUT[i],u=T-sc.at,d=(CUT[i+1]?CUT[i+1].at:DUR)-sc.at;
 const boil=Math.floor(T*8+1e-6);const s0=(i*7919+(boil%5)*104729+13)>>>0;ctx=lc;ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;ctx.clearRect(0,0,W,H);
 const run=()=>{seed=s0;cnt=0;LW=1;ctx.save();S[sc.scene](u,d,T);ctx.restore();if(sc.scene!=='end')sign(190,250,64,1)};
 // every scene sketches itself in
 const rv=RV[sc.scene];
 if(rv&&u<rv){limit=1e9;run();const n=cnt;ctx.clearRect(0,0,W,H);limit=n*(.25+.75*u/rv);run()}else{limit=1e9;run()}limit=1e9;
 ctx.globalCompositeOperation='destination-out';ctx.drawImage(grain,0,0);ctx.globalCompositeOperation='source-over';
 mc.globalAlpha=1;mc.drawImage(paper,0,0);mc.drawImage(layer,0,0);
 const tn=TONE[sc.scene];if(tn){mc.globalCompositeOperation='multiply';mc.fillStyle=tn;mc.fillRect(0,0,W,H);mc.globalCompositeOperation='source-over'}
 const v=mc.createRadialGradient(W/2,H*.46,500,W/2,H*.46,1250);v.addColorStop(0,'rgba(30,24,18,0)');v.addColorStop(1,'rgba(20,18,24,.68)');mc.fillStyle=v;mc.fillRect(0,0,W,H);
 const c=CH.find(c=>T>=c.a&&T<c.b);if(c){const pop=.94+.06*ease((T-c.a)/.1);mc.save();mc.translate(W/2,1500);mc.scale(pop,pop);let f=104;mc.font=f+'px Patrick';while(mc.measureText(c.t).width>880){f-=2;mc.font=f+'px Patrick'}mc.textAlign='center';mc.lineJoin='round';mc.lineWidth=24;mc.strokeStyle='#17161a';mc.strokeText(c.t,0,0);mc.fillStyle='#fffdf6';mc.fillText(c.t,0,0);mc.restore()}}
