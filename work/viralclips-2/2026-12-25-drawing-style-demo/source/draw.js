const W=1080,H=1920,INK='#26262b',PAPER='#eee7d8',RED='#b3362c',YEL='#d9a520';
let ctx,seed=1,cnt=0,limit=1e9,tip=null;
const rnd=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
const J=a=>(rnd()-.5)*2*a, cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), ease=x=>{x=cl(x);return x*x*(3-2*x)}, lerp=(a,b,t)=>a+(b-a)*t;
function smooth(p){if(p.length<3)return p;const o=[];for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],d=p[i+2]||c;for(let k=0;k<8;k++){const t=k/8,t2=t*t,t3=t2*t;o.push([0,1].map(j=>.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t2+(3*b[j]-a[j]-3*c[j]+d[j])*t3)))}}o.push(p[p.length-1]);return o}
// pencil stroke: a few loose passes
function P(p,o={}){const {w=4,a=.75,n=2,j=2.2,c=INK,s=true}=o;cnt++;if(cnt>limit)return;const q=s?smooth(p):p;ctx.strokeStyle=c;ctx.lineCap='round';ctx.lineJoin='round';
 for(let k=0;k<n;k++){const ox=J(j),oy=J(j);ctx.globalAlpha=a*(.7+rnd()*.3);ctx.lineWidth=w*(.7+rnd()*.5);ctx.beginPath();q.forEach((v,i)=>{const x=v[0]+ox+J(j*.35),y=v[1]+oy+J(j*.35);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.stroke()}ctx.globalAlpha=1;tip=q[q.length-1]}
const L=(x1,y1,x2,y2,o)=>P([[x1,y1],[(x1+x2)/2+J(3),(y1+y2)/2+J(3)],[x2,y2]],{s:false,...o});
const ell=(x,y,rx,ry,a0=0,a1=6.6)=>{const r=[];for(let i=0;i<=16;i++){const t=a0+(a1-a0)*i/16;r.push([x+Math.cos(t)*rx,y+Math.sin(t)*ry])}return r};
function F(p,c=PAPER,a=1,sm=true){cnt++;if(cnt>limit)return;const q=sm?smooth(p):p;ctx.globalAlpha=a;ctx.fillStyle=c;ctx.beginPath();q.forEach((v,i)=>i?ctx.lineTo(...v):ctx.moveTo(...v));ctx.closePath();ctx.fill();ctx.globalAlpha=1}
// scribbled shading inside a shape
function Hh(p,o={}){const {ang=-.9,sp=13,w=4,a=.5,c=INK,sm=true}=o;const q=sm?smooth(p):p;const xs=q.map(v=>v[0]),ys=q.map(v=>v[1]);const x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys),cx=(x0+x1)/2,cy=(y0+y1)/2,R=Math.hypot(x1-x0,y1-y0)/2+10;
 ctx.save();ctx.beginPath();q.forEach((v,i)=>i?ctx.lineTo(...v):ctx.moveTo(...v));ctx.closePath();ctx.clip();const ca=Math.cos(ang),sa=Math.sin(ang);ctx.strokeStyle=c;ctx.lineCap='round';
 let k=0;for(let d=-R;d<R;d+=sp){if(k++%5==0){cnt++}if(cnt>limit)break;ctx.globalAlpha=a*(.6+rnd()*.5);ctx.lineWidth=w*(.6+rnd()*.7);const e=d+J(sp*.5),f=d+J(sp*.5);const A=[cx-R*ca-e*sa,cy-R*sa+e*ca],B=[cx+R*ca-f*sa,cy+R*sa+f*ca];ctx.beginPath();ctx.moveTo(...A);ctx.quadraticCurveTo(cx-d*sa+J(8),cy+d*ca+J(8),...B);ctx.stroke();if(d*d<R*R/4)tip=[cx-d*sa,cy+d*ca]}ctx.restore();ctx.globalAlpha=1}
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

function girl(x,y,s,o={}){const {look=[0,0],mouth=0,blink=0,finger=0,tilt=0}=o;ctx.save();ctx.translate(x,y);ctx.rotate(tilt);ctx.scale(s,s);
 // body
 const b=[[-60,150],[-150,205],[-205,420],[-225,1000],[225,1000],[205,420],[150,205],[60,150]];F([...b,b[0]]);Hh([...b,b[0]],{c:RED,sp:11,w:6,a:.62});P(b,{w:5,n:3});P([[-55,155],[0,205],[55,155]],{w:4});for(let i=0;i<3;i++)P(ell(0,265+i*75,9,9),{w:4});
 // hair back
 const hb=[[-165,-20],[-150,-165],[0,-215],[150,-165],[165,-20],[172,110],[110,150],[-110,150],[-172,110],[-165,-20]];F(hb);Hh(hb,{ang:1.35,sp:8,w:5,a:.8});Hh(hb,{ang:1.7,sp:14,w:5,a:.6});P(hb,{w:5});
 const f=[[-125,-20],[-118,70],[-60,145],[0,162],[60,145],[118,70],[125,-20],[90,-120],[0,-140],[-90,-120],[-125,-20]];F(f,'#f4eee1');P(f,{w:4,n:2});
 const fr=[[-128,0],[-120,-120],[0,-165],[120,-120],[128,0],[95,-62],[60,-40],[25,-66],[-10,-42],[-50,-66],[-90,-40],[-128,0]];F(fr);Hh(fr,{ang:1.4,sp:7,w:5,a:.85});P(fr,{w:4});
 for(const d of[-1,1]){const ex=d*52,ey=18;if(blink>.5){P([[ex-26,ey],[ex,ey+12],[ex+26,ey]],{w:5})}else{const e=ell(ex,ey,29,34);F(e,'#fbf8f0');P(e,{w:4});F(ell(ex+look[0]*11,ey+look[1]*12,17,20),INK,.95);F(ell(ex+look[0]*11+6,ey+look[1]*12-8,5,6),'#fff')}
  P([[ex-26,ey-50-(o.worry||0)*(d<0?0:10)],[ex,ey-58],[ex+26,ey-50-(o.worry||0)*(d<0?10:0)]],{w:4});Hh(ell(d*82,75,24,15),{c:RED,sp:8,w:4,a:.28})}
 P([[-5,62],[3,74],[-6,78]],{w:3});if(mouth>.12){const m=ell(0,108,20,4+17*mouth);F(m,INK,.85);P(m,{w:4})}else P([[-24,107],[0,112],[24,106]],{w:4.5});
 if(finger>0){const fy=lerp(480,0,finger);ctx.translate(0,fy);const arm=[[190,420],[120,300],[45,235],[-5,240],[70,380],[130,520],[190,420]];F(arm);Hh(arm,{c:RED,sp:11,w:6,a:.62});P(arm,{w:4});const h=[[-34,185],[-30,235],[5,262],[45,240],[42,190],[10,168],[-34,185]];F(h,'#f4eee1');P(h,{w:4});const g=[[-13,185],[-13,100],[0,86],[13,100],[13,185]];F(g,'#f4eee1');P(g,{w:4})}
 ctx.restore()}

function bedroom(t,o={}){const br=Math.sin(t*2.1)*7;
 const fl=box(-100,1130,1280,900);F(fl,PAPER,1,false);for(let i=0;i<6;i++)L(-60,1160+i*i*26,1140,1150+i*i*28,{w:3,a:.35});L(-60,1130,1140,1130,{w:4});
 Hh(box(-60,-60,1200,1190),{sm:false,sp:26,a:.17,w:5});
 // window + moon
 const w=box(610,290,330,400);F(w,'#d9d6cf',1,false);Hh(w,{sm:false,sp:13,a:.45});moon(800,420,58);P(w,{s:false,w:7,n:3});L(775,290,775,690,{w:6});L(610,490,940,490,{w:6});
 for(const d of[-1,1]){const cx=775+d*205,s=Math.sin(t*1.3+d)*9;const c=[[cx-55,270],[cx-50+s,500],[cx-60+s*2,760],[cx+60+s*2,760],[cx+50+s,500],[cx+55,270]];F([...c,c[0]]);P([...c,c[0]],{w:4});for(let i=-1;i<2;i++)P([[cx+i*25,275],[cx+i*24+s,500],[cx+i*28+s*2,755]],{w:3,a:.5})}
 // drawings on the wall: the man
 [[150,330,-.06],[350,390,.05],[170,600,.04]].forEach(([x,y,r],i)=>{ctx.save();ctx.translate(x,y);ctx.rotate(r);const b=box(-75,-100,150,200);F(b,'#f8f4ea',1,false);P(b,{s:false,w:3});man(0,80,90+i*35,{});ctx.restore()});
 // bed
 const hd=[[150,1130],[150,850],[230,790],[330,850],[330,1130]];F([...hd,hd[0]]);Hh([...hd,hd[0]],{ang:1.5,sp:12,a:.5});P(hd,{w:6});
 const pl=[[250,985],[280,930],[420,915],[500,960],[480,1040],[290,1050],[250,985]];F(pl,'#faf7ef');P(pl,{w:4});
 // sleeping head
 const hr=ell(400,950,88,76);F(hr);Hh(hr,{ang:.3,sp:7,w:5,a:.85});P(hr,{w:4});const fc=ell(418,968,60,56);F(fc,'#f4eee1');P(fc,{w:3.5});P([[378,966],[390,974],[402,966]],{w:4});P([[428,966],[440,974],[452,966]],{w:4});P([[405,1000],[415,1003],[426,999]],{w:3});P([[340,930],[395,905],[470,935]],{w:9,n:3});
 const bl=[[300,1045],[420,1015],[520,985-br],[660,965-br*1.3],[830,985-br*.5],[930,1030],[945,1290],[290,1290],[300,1045]];F(bl);Hh(bl,{c:RED,sp:14,w:6,a:.55});P(bl,{w:5,n:3});P([[300,1075],[430,1045],[560,1020-br],[700,1000-br],[930,1062]],{w:4});P([[560,1040-br],[590,1150],[570,1280]],{w:3,a:.5});P([[760,1020],[740,1140],[770,1280]],{w:3,a:.5});
 const ft=box(930,960,50,390);F(ft,PAPER,1,false);Hh(ft,{sm:false,ang:1.5,sp:9});P(ft,{s:false,w:5});L(290,1290,290,1350,{w:14});
 // teddy
 P(ell(180,1310,58,62),{w:5});Hh(ell(180,1310,58,62),{sp:9,a:.4});F(ell(180,1228,42,38));P(ell(180,1228,42,38),{w:5});P(ell(148,1196,14,14));P(ell(212,1196,14,14));F(ell(167,1222,5,5),INK);F(ell(193,1222,5,5),INK)}

function pencil(x,y,wob){ctx.save();ctx.translate(x,y);ctx.rotate(.55+wob);const save=limit;limit=1e9;
 const b=[[-20,-70],[-20,-560],[20,-560],[20,-70],[-20,-70]];F([[0,0],[-20,-70],[20,-70],[0,0]],'#e8cfa4',1,false);F([[0,0],[-7,-24],[7,-24],[0,0]],INK,1,false);F(b,RED,.9,false);L(-6,-72,-6,-558,{w:3,a:.4});P([[0,0],[-20,-70],[-20,-560],[20,-560],[20,-70],[0,0]],{s:false,w:4});
 // child's hand
 const h=[[-52,-120],[-70,-190],[-50,-270],[20,-320],[130,-330],[330,-260],[340,-120],[150,-110],[60,-90],[-10,-85],[-52,-120]];F(h,'#f4eee1');P(h,{w:5,n:2});P([[-52,-125],[10,-150],[60,-135]],{w:4});P([[-66,-185],[5,-205],[70,-185]],{w:4});P([[-52,-250],[10,-260],[80,-240]],{w:4});
 const sl=[[300,-300],[900,-420],[900,40],[300,-70],[300,-300]];F(sl);Hh(sl,{c:RED,sp:12,w:6,a:.62});P(sl,{w:5});limit=save;ctx.restore()}

const cam=(z,cx,cy,r=0)=>{ctx.translate(W/2,H/2);ctx.scale(z,z);ctx.rotate(r);ctx.translate(-cx,-cy)};
// u = seconds in the scene, d = scene length, T = global time
const S={
1(u,d,T){cam(1.02+u*.035,540,930);const p=.5+.5*cl(u/(d*.86));limit=Infinity;const tot=count(()=>{man(560,1290,980,{headFirst:1,smile:.8});});const s0=seed;cnt=0;limit=tot*p;man(560,1290,980,{headFirst:1,smile:.8});const tp=tip;limit=1e9;
  if(p<1)pencil(tp[0]+Math.sin(T*31)*16,tp[1]+Math.cos(T*27)*14,Math.sin(T*19)*.05);else pencil(tp[0]+200+u*30,tp[1]+260,0)},
2(u,d,T){cam(1+ease(u/d)*.42,lerp(540,720,ease(u/d)),lerp(960,930,ease(u/d)));const sw=Math.sin(T*1.8)*14;moon(270,520,62);P([[-80,1190],[250,1165],[600,1185],[1160,1160]],{w:5});Hh([[-80,1190],[600,1185],[1160,1160],[1160,1500],[-80,1500],[-80,1190]],{sp:34,a:.22,ang:.1});house(80,1180,1,1);
  tree(560,1180,620,sw,0);tree(1010,1175,820,sw*1.2,1);tree(660,1190,760,sw,1);man(790,1205,350,{sway:Math.sin(T)*2,smile:.3});tree(905,1215,900,sw*1.3,0);tree(1090,1240,960,sw,0);for(let i=0;i<14;i++){const x=40+i*80;P([[x,1240+i%3*22],[x+8+sw*.5,1212+i%3*22]],{w:3});P([[x+12,1242+i%3*22],[x+24+sw*.5,1216+i%3*22]],{w:3})}},
3(u,d,T){cam(1.02+ease(u/d)*.16,540,900);const sw=Math.sin(T*1.8)*12;tree(110,1010,560,sw,0);tree(980,1010,620,sw,1);tree(300,1000,380,sw,1);L(-60,1010,1140,1005,{w:4,a:.5});
  man(540,1290,840,{smile:.6,sway:Math.sin(T*.9)*4,reach:[738,1010]});
  const pk=(x,y)=>{const q=[[x-24,y+350],[x-24,y+30],[x,y],[x+24,y+30],[x+24,y+350],[x-24,y+350]];F(q,'#f6f1e5',1,false);P(q,{s:false,w:4});L(x-8,y+60,x-8,y+330,{w:2,a:.35})};
  for(const y of[1060,1230]){L(-60,y,330,y,{w:12});L(760,y,1140,y,{w:12})}for(let i=0;i<7;i++)pk(-20+i*56,985);for(let i=0;i<7;i++)pk(775+i*56,985);
  const op=1-ease(u/d*1.1)*.42;ctx.save();ctx.translate(335,0);ctx.transform(op,(1-op)*.35,0,1,0,0);for(const y of[1080,1240])L(0,y,410,y,{w:12});for(let i=0;i<7;i++)pk(28+i*58,1000+Math.abs(i-3)*8);ctx.restore();P([[-60,1345],[540,1338],[1140,1350]],{w:4})},
4(u,d,T){const k=ease(u/d);cam(1.0+k*.12,540,790);
  L(-80,1360,1160,1360,{w:4});Hh(box(-80,-80,340,1440),{sm:false,sp:20,a:.33});Hh(box(820,-80,340,1440),{sm:false,sp:20,a:.33});for(let i=0;i<5;i++)L(540+(i-2)*170,1360,540+(i-2)*330,2000,{w:3,a:.35});
  const fr=box(245,300,590,1060);F(fr,PAPER,1,false);P(fr,{s:false,w:9,n:3});const g=box(320,375,440,620);F(g,'#e2ddd0',1,false);
  ctx.save();ctx.beginPath();ctx.rect(320,375,440,620);ctx.clip();man(540,1530,1090+k*60,{smile:.4+k*.6,tilt:k*8,glow:1});ctx.restore();
  P(g,{s:false,w:7,n:3});L(540,375,540,995,{w:3,a:.0});const pn=box(320,1060,440,230);P(pn,{s:false,w:5});Hh(pn,{sm:false,sp:15,a:.35});
  // hand on the glass
  const hy=lerp(1010,840,ease((u-.5)/.7));if(u>.4){ctx.save();ctx.beginPath();ctx.rect(320,375,440,620);ctx.clip();P([[395,hy+30],[380,1010]],{w:34,a:.9});for(const [w,c]of[[25,INK],[14,'#e6decd']]){for(let i=0;i<5;i++){const a=-2.35+i*.36;P([[395,hy],[395+Math.cos(a)*62,hy+Math.sin(a)*74],[395+Math.cos(a)*122,hy+Math.sin(a)*146]],{w,a:1,c,j:1})}F(ell(395,hy+10,w>20?42:34,w>20?48:40),c)}ctx.restore()}
  const tr=.55*Math.max(0,Math.sin((u-.9)*5))*(u>.9?1:0);ctx.save();ctx.translate(790,1030);P(ell(0,0,20,26),{w:5});ctx.rotate(tr);const kn=box(-72,-10,76,20);F(kn,PAPER,1,false);P(kn,{s:false,w:5});ctx.restore()},
5(u,d,T){const k=ease(u/d);cam(1.02+k*.12,540,860);const talk=T>Q[5].start+.62&&T<Q[5].end;const w=box(650,250,330,400);
  Hh(box(-80,-80,1240,1500),{sm:false,sp:28,a:.17});F(w,'#d9d6cf',1,false);Hh(w,{sm:false,sp:13,a:.35});const rise=ease((T-Q[5].start-.2)/1.3);if(rise>0){ctx.save();ctx.beginPath();ctx.rect(650,250,330,400);ctx.clip();man(830,lerp(1500,1010,rise),760,{smile:.8,glow:1});ctx.restore()}P(w,{s:false,w:8,n:3});L(815,250,815,650,{w:5,a:.6});
  girl(430,760,1.35,{look:talk||T>Q[5].start?[.1,-.2]:[-.1,.9],blink:(T%2.3)<.13?1:0,mouth:talk?Math.abs(Math.sin(T*13))*.9:0,tilt:Math.sin(T*1.2)*.015});
  const tb=[[-80,1330],[1160,1330],[1160,2000],[-80,2000],[-80,1330]];F(tb,PAPER,1,false);Hh(tb,{sm:false,sp:22,a:.3,ang:.04});L(-80,1330,1160,1330,{w:7,n:3});
  ctx.save();ctx.translate(560,1470);ctx.transform(1,0,-.25,.55,0,0);const pp=box(-190,-190,380,400);F(pp,'#faf7ef',1,false);P(pp,{s:false,w:5});man(0,170,300,{});ctx.restore()},
6(u,d,T){const k=ease(u/d);cam(1.18-k*.12,lerp(600,540,k),lerp(960,900,k));bedroom(T)},
7(u,d,T){const k=ease(u/.9),b=Math.sin(T*3.2)*6;ctx.save();cam(1.06+u*.02,540,900+b);bedroom(T);ctx.restore();ctx.translate(0,b*.6);
  const lx=lerp(-40,265,k),rx=lerp(1120,800,k);
  const A=box(-60,-60,lx+60,2100),B=box(rx,-60,1200-rx,2100);for(const q of[A,B]){F(q,'#3a383a',1,false);Hh(q,{sm:false,ang:1.52,sp:9,w:7,a:.75});Hh(q,{sm:false,ang:1.6,sp:15,w:7,a:.6})}
  L(lx,-40,lx,1980,{w:9,n:3,a:.95});L(rx,-40,rx,1980,{w:9,n:3,a:.95});for(let i=0;i<9;i++){const y=150+i*190;L(-40,y,lx-26,y+12,{w:4,c:'#8d877b',a:.45});L(rx+26,y+12,1120,y,{w:4,c:'#8d877b',a:.45})}
  // his fingers curl around the door, from our side
  const fg=ease((u-1.25)/.9);for(let i=0;i<4;i++){const y=690+i*74,e=ease(fg*1.7-i*.2)*150;if(e<4)continue;const q=[[rx+170,y+34+i*6],[rx+50,y-8],[rx+44-e*.6,y-14],[rx+30-e,y+22],[rx+34-e*.55,y+30],[rx+50,y+40],[rx+170,y+88+i*4],[rx+170,y+34+i*6]];F(q,'#d8d0bf');Hh(q,{sp:9,a:.4});P(q,{w:5,n:3});P([[rx+20-e*.35,y-4],[rx+16-e*.35,y+22]],{w:3})}},
8(u,d,T){const a=Q[10].start-Q[9].start;const op=ease((T-Q[10].start-.6)/1.15);const k=ease(u/d);cam(1.02+k*.2,lerp(540,600,k),lerp(880,800,k));
  Hh(box(-80,-80,1240,1560),{sm:false,sp:26,a:.22});L(-80,1360,1160,1360,{w:4});
  const w=box(560,180,460,1190);F(w,PAPER,1,false);Hh(w,{sm:false,ang:1.5,sp:16,a:.35});P(w,{s:false,w:8,n:3});P(box(540,140,500,50),{s:false,w:7});
  const g=20+op*215;const dk=box(790-g/2,215,g,1120);F(dk,'#1d1c1f',1,false);Hh(dk,{sm:false,ang:1.5,sp:8,w:7,a:.9});
  if(op>.25){ctx.save();ctx.beginPath();ctx.rect(790-g/2,215,g,1120);ctx.clip();manHead(790,480,lerp(70,86,op),{glow:1,smile:op,eye:1,rim:1});ctx.restore()}
  for(const s of[-1,1]){const x=790+s*g/2,x2=s<0?590:990;const q=[[x,215],[x2,200],[x2,1350],[x,1335],[x,215]];F(q,PAPER,1,false);Hh(q,{sm:false,ang:1.5,sp:12,a:.5});P(q,{s:false,w:6,n:3});P(ell(x+s*24,790,9,13),{w:5})}
  const talk=T>Q[10].start+.75&&T<Q[10].end;girl(360,900,1.22,{look:op>.35?[.95,-.05]:[0,0],blink:u>.7&&u<.83?1:0,mouth:talk?.25+Math.abs(Math.sin(T*11))*.35:0,worry:1,tilt:-.03+Math.sin(T*1.4)*.01})},
9(u,d,T){ // the page is scribbled black; only his face is left
  cam(1+u*.1,540,800);const k=cl(u/.45);const all=[[-120,-120],[1200,-120],[1200,2050],[-120,2050],[-120,-120]];F(all,'#19181b',cl(k*1.3),false);limit=cnt+2+Math.floor(k*60);Hh(all,{sm:false,sp:11,w:15,a:.9,ang:-.7});limit=1e9;manHead(540,840,250+u*28,{glow:1,smile:.6+cl(u)*.7,eye:1.1,rim:1})}
};
function count(f){const s=seed,l=limit;limit=1e9;cnt=0;ctx.save();ctx.beginPath();ctx.rect(0,0,0,0);ctx.clip();f();ctx.restore();const n=cnt;seed=s;limit=l;cnt=0;return n}

let Q,CUT,DUR,CH,paper,grain,layer,lc,main,mc;
async function init(t){Q=t.lines;CUT=t.cuts;DUR=t.dur;CH=t.chunks;
 for(const [n,u]of[['Gochi','gochi-hand-latin-400-normal.woff2'],['Patrick','patrick-hand-latin-400-normal.woff2']]){const f=new FontFace(n,`url(${u})`);await f.load();document.fonts.add(f)}
 const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};main=document.getElementById('c');mc=main.getContext('2d');layer=mk(W,H);lc=layer.getContext('2d');
 paper=mk(W,H);let g=paper.getContext('2d');g.fillStyle=PAPER;g.fillRect(0,0,W,H);seed=7;let im=g.getImageData(0,0,W,H);for(let i=0;i<im.data.length;i+=4){const n=J(9);im.data[i]+=n;im.data[i+1]+=n;im.data[i+2]+=n}g.putImageData(im,0,0);
 grain=mk(W,H);g=grain.getContext('2d');im=g.createImageData(W/2,H/2);for(let i=0;i<im.data.length;i+=4)im.data[i+3]=Math.pow(rnd(),2.2)*165;const tmp=mk(W/2,H/2);tmp.getContext('2d').putImageData(im,0,0);g.drawImage(tmp,0,0,W,H)}
function frame(T){let i=CUT.length-1;while(CUT[i].at>T)i--;const sc=CUT[i],u=T-sc.at,d=(CUT[i+1]?CUT[i+1].at:DUR)-sc.at;
 const boil=Math.floor(T*8+1e-6);const s0=(sc.scene*7919+(boil%5)*104729+13)>>>0;ctx=lc;ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;ctx.clearRect(0,0,W,H);
 const run=()=>{seed=s0;cnt=0;ctx.save();S[sc.scene](u,d,T);ctx.restore();const wd={2:['Monday',-.05],3:['Tuesday',.03],4:['Wednesday',-.03]}[sc.scene];if(wd)word(wd[0],540,265,150,wd[1])};
 // every scene sketches itself in
 const rv={2:.55,3:.45,4:.45,5:.4,6:.55,8:.35}[sc.scene];
 if(rv&&u<rv){limit=1e9;run();const n=cnt;ctx.clearRect(0,0,W,H);limit=n*(.25+.75*u/rv);run()}else{limit=1e9;run()}limit=1e9;
 ctx.globalCompositeOperation='destination-out';ctx.drawImage(grain,0,0);ctx.globalCompositeOperation='source-over';
 mc.globalAlpha=1;mc.drawImage(paper,0,0);mc.drawImage(layer,0,0);
 const v=mc.createRadialGradient(W/2,H*.46,500,W/2,H*.46,1250);v.addColorStop(0,'rgba(30,24,18,0)');v.addColorStop(1,'rgba(30,24,18,.5)');mc.fillStyle=v;mc.fillRect(0,0,W,H);
 const c=CH.find(c=>T>=c.a&&T<c.b);if(c){const pop=.94+.06*ease((T-c.a)/.1);mc.save();mc.translate(W/2,1500);mc.scale(pop,pop);let f=104;mc.font=f+'px Patrick';while(mc.measureText(c.t).width>880){f-=2;mc.font=f+'px Patrick'}mc.textAlign='center';mc.lineJoin='round';mc.lineWidth=24;mc.strokeStyle='#17161a';mc.strokeText(c.t,0,0);mc.fillStyle='#fffdf6';mc.fillText(c.t,0,0);mc.restore()}}
