const BLUE='#4a6684';
function txt(t,x,y,s,o={}){const {c=INK,rot=0,a=.9,f='Gochi',al='center'}=o;cnt+=2;if(cnt>limit)return;ctx.save();ctx.translate(x+J(1.2),y+J(1.2));ctx.rotate(rot);ctx.font=s+'px '+f;ctx.textAlign=al;ctx.fillStyle=c;ctx.globalAlpha=a;ctx.fillText(t,0,0);ctx.strokeStyle=c;ctx.lineWidth=s*.02;ctx.strokeText(t,J(1.5),J(1.5));ctx.restore()}
// the channel's signature, written from left to right (p 0..1)
function sign(x,y,s,p,rot=-.06){const sv=limit;limit=1e9;ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.font=s+'px Patrick';ctx.textAlign='center';ctx.letterSpacing=(s*.045)+'px';const w=ctx.measureText('Viraltok').width;ctx.beginPath();ctx.rect(-w/2-10,-s*1.2,(w+20)*p,s*2);ctx.clip();ctx.fillStyle=RED;ctx.globalAlpha=.92;ctx.fillText('Viraltok',J(1),J(1));ctx.strokeStyle=RED;ctx.lineWidth=s*.045;ctx.strokeText('Viraltok',J(1),J(1));P([[-w*.46,s*.28],[0,s*.2],[w*.5,s*.24]],{c:RED,w:s*.06,a:.8});ctx.restore();limit=sv;return w}
// Eiffel Tower: foot centre (x,y), height h. bend = lean of the top, off = per-section [dx,dy,rot]
function tower(x,y,h,o={}){const {bend=0,off=null,lw=1}=o;const hw=t=>h*(.2*Math.pow(1-t,2.3)+.011),cx=t=>bend*h*t*t;const old=LW;LW=lw*Math.min(1.5,Math.max(.4,h/800));
 const sec=[[0,.2],[.2,.42],[.42,1]];sec.forEach(([a,b],i)=>{ctx.save();ctx.translate(x,y);if(off){const m=-h*(a+b)/2;ctx.translate(off[i][0],off[i][1]+m);ctx.rotate(off[i][2]);ctx.translate(0,-m)}
  const N=i==2?7:3,pt=(t,k)=>[cx(t)+k*hw(t),-t*h],inn=t=>i==2?0:i==1?.38:.45;const R=(k,f=1)=>[0,1,2,3,4,5,6].map(j=>pt(a+(b-a)*j/6,k*f));
  if(i==2){const o1=[...R(-1),...R(1).reverse()];F([...o1,o1[0]],PAPER,1,false);P(R(-1),{w:5});P(R(1),{w:5});for(let j=0;j<N;j++){const t=a+(b-a)*Math.pow(j/N,.9),u=a+(b-a)*Math.pow((j+1)/N,.9);P([pt(t,-1),pt(u,1)],{w:3,s:false});P([pt(t,1),pt(u,-1)],{w:3,s:false});P([pt(t,-1),pt(t,1)],{w:3,s:false})}
   const tp=pt(1,0);P([[tp[0]-h*.016,tp[1]],[tp[0]+h*.016,tp[1]]],{w:8,s:false});P([tp,[tp[0],tp[1]-h*.05]],{w:5,s:false})}
  else for(const k of[-1,1]){const g=[...R(k),...R(k,inn(a)).reverse()];F([...g,g[0]],PAPER,1,false);P(R(k),{w:5});P(R(k,inn(a)),{w:4});for(let j=0;j<N;j++){const t=a+(b-a)*j/N,u=a+(b-a)*(j+1)/N,f=inn(a);P([pt(t,k),pt(u,k*f)],{w:3,s:false});P([pt(t,k*f),pt(u,k)],{w:3,s:false});P([pt(u,k),pt(u,k*f)],{w:3,s:false})}}
  if(i<2){if(i==0){const ar=[];for(let j=0;j<=8;j++){const q=Math.PI*j/8;ar.push([-Math.cos(q)*hw(.02)*.47,-Math.sin(q)*h*.135])}P(ar,{w:5})}const pl=[pt(b,-1.18),pt(b,1.18)];const bx=[[pl[0][0],pl[0][1]-h*.012],[pl[1][0],pl[1][1]-h*.012],[pl[1][0],pl[1][1]+h*.014],[pl[0][0],pl[0][1]+h*.014],[pl[0][0],pl[0][1]-h*.012]];F(bx,INK,.75,false);P(bx,{w:4,s:false})}
  ctx.restore()});LW=old}

// one cartoon grown-up; feet at (x,y), 700 high at s=1
function person(x,y,s,o={}){const {dir=1,fat=0,hat='',mus='',coat='dark',tie=RED,lh=null,rh=null,walk=null,look=[0,0],mouth='smile',open=0,brow=0,blush=0,sweat=0,tilt=0,blink=0,medal=0,legs=1,lean=0,hands=1}=o;
 const old=LW;LW=Math.min(1.25,Math.max(.55,.55/s+.2));ctx.save();ctx.translate(x,y);ctx.scale(s*dir,s);ctx.rotate(lean);const dk=coat==='dark',cc=coat==='dark'?INK:coat==='blue'?BLUE:coat==='ochre'?'#b98a2c':'#6b655c';
 const bob=walk!=null?Math.abs(Math.sin(walk))*-14:0;
 if(legs)for(const d of[-1,1]){const a=walk!=null?Math.sin(walk+(d>0?Math.PI:0))*.55:d*.05,l=walk!=null?Math.max(0,Math.cos(walk+(d>0?Math.PI:0)))*40:0;const hp=[d*(24+fat*.3),-262+bob],ft=[hp[0]+Math.sin(a)*250,-22-l-(1-Math.cos(a))*120],kn=[(hp[0]+ft[0])/2+l*.7,(hp[1]+ft[1])/2-l*.2];P([hp,kn,ft],{w:36,a:.85,n:3});const sh=ell(ft[0]+18,ft[1]+10,36,15);F(sh,INK,.95);P(sh,{w:4})}
 ctx.translate(0,bob);
 const arm=(d,to)=>{const A=[d*(62+fat*.55),-462],B=to||[d*(112+fat),-262];const dx=B[0]-A[0],dy=B[1]-A[1],ln=Math.hypot(dx,dy),bd=Math.max(0,230-ln)*.45+16;const M=[(A[0]+B[0])/2+d*bd*Math.abs(dy)/ln,(A[1]+B[1])/2+bd*Math.abs(dx)/ln];P([A,M,B],{w:46,a:.95,n:2,j:1.5});P([A,M,B],{w:36,a:1,n:1,j:1,c:dk?'#4b4a4f':cc});if(hands){const h=ell(B[0],B[1],21,21);F(h,'#f4eee1');P(h,{w:4})}};
 const t=[[-58,-498],[-78-fat*.8,-420],[-82-fat*1.25,-320],[-74-fat,-238],[74+fat,-238],[82+fat*1.25,-320],[78+fat*.8,-420],[58,-498],[-58,-498]];
 F(t);Hh(t,{c:cc,sp:dk?9:11,w:6,a:dk?.85:.7});if(dk)Hh(t,{c:cc,ang:.8,sp:13,w:5,a:.6});P(t,{w:5,n:3});
 const v=[[-34,-500],[0,-385],[34,-500],[-34,-500]];F(v,'#faf7ef',1,false);P(v,{w:4,s:false});const ti=[[-9,-496],[-13,-420],[0,-396],[13,-420],[9,-496],[-9,-496]];F(ti,tie,.85,false);P(ti,{w:3,s:false});for(let i=0;i<2;i++)P(ell(0,-345+i*48,6,6),{w:4});
 if(medal){P([[-62,-486],[0,-370],[70,-262]],{w:30,c:'#f8f3e6',a:1,n:1});P([[-62,-486],[0,-370],[70,-262]],{w:20,c:RED,a:.85});const m=ell(-46,-388,17,17);F(m,YEL);P(m,{w:4});P([[-46,-405],[-52,-432]],{w:8,c:BLUE})}
 arm(-1,lh);arm(1,rh);
 ctx.translate(0,-505);ctx.rotate(tilt);ctx.translate(0,505);
 const hx=6,hy=-592;for(const d of[-1,1]){const e=ell(hx+d*78,hy+6,15,21);F(e,'#f4eee1');P(e,{w:4})}
 const f=[[hx-76,hy-30],[hx-72,hy+36],[hx-36,hy+84],[hx,hy+92],[hx+36,hy+84],[hx+72,hy+36],[hx+76,hy-30],[hx+48,hy-86],[hx,hy-98],[hx-48,hy-86],[hx-76,hy-30]];F(f,'#f4eee1');P(f,{w:5,n:2});
 for(const d of[-1,1]){const ex=hx+8+d*29,ey=hy-10;if(blink)P([[ex-15,ey],[ex,ey+7],[ex+15,ey]],{w:5});else{const e=ell(ex,ey,18,23);F(e,'#fdfbf4');P(e,{w:3.5});F(ell(ex+look[0]*8,ey+look[1]*9,8.5,10),INK,.95)}
  P([[ex-19,ey-34-brow*d*9],[ex,ey-40],[ex+19,ey-34+brow*d*9]],{w:6});if(blush){Hh(ell(hx+d*52,hy+28,20*blush+6,14*blush+4),{c:RED,sp:6,w:4,a:.65})}}
 P([[hx+10,hy+4],[hx+27,hy+22],[hx+9,hy+25]],{w:4});
 const my=hy+54;if(open>.12){const m=ell(hx+8,my,17,4+15*open);F(m,INK,.9);P(m,{w:4})}else if(mouth==='smirk')P([[hx-20,my+1],[hx+8,my+7],[hx+38,my-10]],{w:5});else if(mouth==='grin'){const m=[[hx-30,my-8],[hx+8,my-1],[hx+46,my-14],[hx+32,my+16],[hx+6,my+22],[hx-18,my+14],[hx-30,my-8]];F(m,'#fdfbf4');P(m,{w:4});P([[hx-22,my+4],[hx+8,my+10],[hx+38,my]],{w:3});for(let i=0;i<4;i++)L(hx-12+i*14,my-2,hx-10+i*13,my+17,{w:2.5})}else if(mouth==='sad')P([[hx-18,my+10],[hx+8,my-3],[hx+34,my+10]],{w:5});else P([[hx-20,my-3],[hx+8,my+9],[hx+36,my-3]],{w:5});
 if(mus==='thin'){P([[hx-20,my-20],[hx+8,my-26],[hx+37,my-20]],{w:6})}if(mus==='big'){const m=[[hx+8,my-26],[hx-30,my-16],[hx-50,my-26],[hx-34,my+2],[hx+8,my-9],[hx+50,my+2],[hx+66,my-26],[hx+46,my-16],[hx+8,my-26]];F(m,INK,.85);P(m,{w:4})}if(mus==='curl')P([[hx-48,my-34],[hx-38,my-14],[hx+8,my-22],[hx+54,my-14],[hx+64,my-34]],{w:9});
 if(sweat)for(let i=0;i<2;i++){const p=(sweat+i*.5)%1;P([[hx+92,hy-50+p*90],[hx+86,hy-36+p*90],[hx+94,hy-30+p*90],[hx+98,hy-38+p*90],[hx+92,hy-50+p*90]],{w:4,c:BLUE})}
 const ty=hy-62;if(hat==='fedora'){const c=[[hx-60,ty],[hx-54,ty-72],[hx-20,ty-92],[hx+4,ty-78],[hx+30,ty-92],[hx+58,ty-66],[hx+62,ty],[hx-60,ty]];F(c);Hh(c,{sp:7,w:6,a:.85});Hh(c,{sp:10,ang:.7,w:5,a:.6});P(c,{w:5});const b=box(hx-62,ty-22,126,24);F(b,RED,.95,false);P(b,{w:3,s:false});const r=ell(hx,ty+4,112,14);F(r,INK,.85);P(r,{w:5})}
 if(hat==='bowler'){const c=[[hx-66,ty+2],[hx-60,ty-46],[hx,ty-80],[hx+60,ty-46],[hx+66,ty+2],[hx-66,ty+2]];F(c);Hh(c,{sp:8,w:6,a:.75});P(c,{w:5});P([[hx-100,ty-8],[hx-60,ty+6],[hx,ty+9],[hx+60,ty+6],[hx+100,ty-8]],{w:13,a:.9})}
 if(hat==='cap'){const c=[[hx-78,ty+6],[hx-84,ty-32],[hx,ty-58],[hx+80,ty-30],[hx+78,ty+6],[hx-78,ty+6]];F(c);Hh(c,{sp:10,w:5,a:.6,c:'#6b655c'});P(c,{w:5});P([[hx+20,ty+8],[hx+80,ty+8],[hx+116,ty+18]],{w:13})}
 if(hat==='kepi'){const c=box(hx-66,ty-64,132,68);F(c,PAPER,1,false);Hh(c,{sm:false,sp:7,w:6,c:BLUE,a:.95});P(c,{s:false,w:5});P([[hx-66,ty-12],[hx+66,ty-12]],{w:8,c:YEL,s:false});P([[hx-10,ty+6],[hx+60,ty+8],[hx+108,ty+16]],{w:14})}
 if(hat==='top'){const c=box(hx-56,ty-130,112,132);F(c,PAPER,1,false);Hh(c,{sm:false,sp:7,w:7,a:.9});P(c,{s:false,w:5});const b=box(hx-56,ty-28,112,22);F(b,RED,.9,false);const r=ell(hx,ty+4,100,12);F(r,INK,.9)}
 if(hat==='hair'){for(let i=0;i<9;i++)P([[hx-64+i*16,ty+4],[hx-50+i*14,ty-32-(i%3)*6],[hx-34+i*13,ty-10]],{w:6})}
 if(o.shush){const a=[[150,-300],[95,-420],[22,-478]];P(a,{w:46,a:.95});P(a,{w:36,a:1,n:1,j:1,c:'#4b4a4f'});const h=ell(20,-488,27,25);F(h,'#f4eee1');P(h,{w:4});const g=[[4,-495],[5,-562],[14,-572],[23,-562],[24,-495]];F([...g,g[0]],'#f4eee1');P(g,{w:4})}
 ctx.restore();LW=old}
const LU={hat:'fedora',mus:'thin',mouth:'smirk',brow:.4,coat:'dark',tie:RED},BU={hat:'bowler',mus:'big',fat:42,coat:'ochre',tie:BLUE,mouth:'smile'},CO={hat:'kepi',mus:'curl',coat:'blue',tie:INK,mouth:'sad',brow:-1};
function bag(x,y,s,o={}){const b=box(x-95*s,y,190*s,125*s);F(b,'#c9a26a',1,false);Hh(b,{sm:false,sp:10,a:.35});P(b,{s:false,w:5});P([[x-30*s,y],[x-26*s,y-30*s],[x+26*s,y-30*s],[x+30*s,y]],{w:7});L(x-95*s,y+45*s,x+95*s,y+45*s,{w:4});if(o.full)for(let i=0;i<4;i++)note(x-62*s+i*42*s,y-14*s,.5*s,(i-1.5)*.25)}
function note(x,y,s,r){ctx.save();ctx.translate(x,y);ctx.rotate(r);const b=box(-62*s,-34*s,124*s,68*s);F(b,'#dfe3cc',1,false);P(b,{s:false,w:3.5});P(ell(0,0,18*s,20*s),{w:3});ctx.restore()}
function paris(y,sh,o={}){ // row of houses
 const n=o.n||9,w=230;for(let i=-1;i<n;i++){const x=i*w-sh,k=((i%4)+4)%4,h=[430,520,390,480][k];if(x>1300||x<-400)continue;const b=box(x,y-h,w,h);F(b,'#f1ebdd',1,false);P(b,{s:false,w:4});const r=[[x-6,y-h],[x+22,y-h-75],[x+w-22,y-h-75],[x+w+6,y-h],[x-6,y-h]];F(r,PAPER,1,false);Hh(r,{sm:false,sp:10,a:.6});P(r,{s:false,w:4});for(let q=0;q<2;q++)for(let c=0;c<2;c++){const wb=box(x+38+c*92,y-h+45+q*140,54,86);Hh(wb,{sm:false,sp:9,a:.45});P(wb,{s:false,w:3.5});L(x+32+c*92,y-h+136+q*140,x+98+c*92,y-h+136+q*140,{w:5})}
  if(k%2==0){const a=[];for(let q=0;q<5;q++)a.push([x+12+q*52,y-125+(q%2)*12]);const aw=[[x+12,y-165],[x+w-12,y-165],...a.reverse(),[x+12,y-165]];F(aw,PAPER,1,false);Hh(aw,{sm:false,ang:1.57,sp:24,w:12,c:RED,a:.6});P(aw,{s:false,w:4})}}}
const bg=(a=.16,sp=28)=>Hh(box(-100,-100,1280,2150),{sm:false,sp,a});
const ground=y=>{L(-100,y,1180,y,{w:5});Hh(box(-100,y,1280,2100-y),{sm:false,sp:34,a:.22,ang:.05})};
const talk=(T,i,f=13)=>T>Q[i].start&&T<Q[i].end?Math.abs(Math.sin(T*f))*.85*(Math.sin(T*3.7)>-.75?1:.1):0;
const bk=T=>(T%2.7)<.12?1:0;
const RV={street:.4,paper:.35,disg:.35,hotel:.45,scrap:.35,crowd:.35,money:.35,train:.4,shame:.35,cafe:.35,sale:.4,chase:.3,end:.25};

const S={
hook(u,d,T){const z=ease(u/d);cam(1.02+z*.1,540,900);
 const dt=T-Q[0].start,own=2.2; // the deal, then the truth
 const f=()=>{ground(1330);const gone=ease((u-4.15)/.9);const giv=ease((u-.9)/1.2);const tx=lerp(455,640,giv),wob=Math.sin(T*4)*.05*giv;
  tower(tx,1040,690,{bend:wob});
  person(lerp(270,-330,gone),1330,1.02,{...LU,mouth:u>3?'grin':'smirk',look:[.8,.1],dir:gone>.02?-1:1,walk:gone>.02?T*14:null,rh:gone>.02?null:[lerp(150,190,giv),-300],tilt:Math.sin(T*2)*.02});
  const sh=u>4.1;person(835,1330,1.0,{...BU,dir:-1,look:sh?[.7,0]:[.7,-.7],mouth:sh?'sad':'smile',open:sh?.9:0,brow:sh?-1.2:0,rh:[185,-292],sweat:sh?T*1.4:0,lean:Math.sin(T*4)*.02*giv});
  if(u>1.7&&u<4.1)txt('SOLD!',780,520,100,{c:RED,rot:.12});if(u>4.1){txt('NOT HIS!',330,600,125,{c:RED,rot:-.08})}};
 const p=.42+.58*cl(u/1.25);if(p<1){const n=count(f);cnt=0;limit=n*p;f();limit=1e9;const tp=tip||[540,900];pencil(cl(tp[0],180,860)+Math.sin(T*31)*14,cl(tp[1],500,1250)+Math.cos(T*27)*12,Math.sin(T*19)*.05)}else{f();if(u<1.7)pencil(700+(u-1.25)*1500,1100+(u-1.25)*1200,0)}},
street(u,d,T){cam(1.04,540,900);bg(.12);tower(790-u*12,1010,640,{});paris(1180,u*150+40);ground(1180);Hh(box(-100,1180,1280,60),{sm:false,sp:16,a:.3});
 const lx=1000-((u*260)%1500)+200;for(const X of[lx]){L(X,1330,X,760,{w:13});const g=[[X-34,760],[X-24,690],[X+24,690],[X+34,760],[X-34,760]];F(g,YEL,.55,false);P(g,{s:false,w:5});L(X-30,1330,X+30,1330,{w:12})}
 person(lerp(360,560,u/d),1360,1.12,{...LU,walk:u*7.5,look:[.6,.1+.3*Math.sin(u)],lh:[-105,-290],rh:[Math.sin(u*7.5)*70+90,-275],blink:bk(T)});
 txt('1925',560,430,190,{c:RED,rot:-.04});
 const k=ease((T-Q[1].start-1.7)/.35);if(k>0){ctx.save();ctx.translate(lerp(360,560,u/d)+250,650);ctx.scale(k,k);ctx.rotate(.06);txt('Victor',0,0,92);txt('Lustig',10,80,92);P([[-85,60],[-120,95],[-150,140]],{w:5});ctx.restore()}},
paper(u,d,T){const z=ease(u/d);cam(1+z*.16,540,850);bg(.2);ctx.save();ctx.translate(540,850);ctx.rotate(-.03+Math.sin(T*1.5)*.012);
 const p=box(-400,-540,800,1040);F(p,'#f7f3e8',1,false);P(p,{s:false,w:6,n:3});L(0,-120,0,500,{w:2,a:.3});txt('LE JOURNAL',0,-430,110,{f:'Patrick'});L(-370,-400,370,-400,{w:5});L(-370,-385,370,-385,{w:3});
 txt('Eiffel Tower costs',0,-300,88,{c:INK,f:'Patrick'});txt('a FORTUNE!',0,-200,104,{c:RED,f:'Patrick'});
 const im=box(-370,-150,370,600);P(im,{s:false,w:4});tower(-185,420,500,{bend:Math.sin(T*2)*.03});for(let i=0;i<13;i++){const e=.75+.25*Math.sin(i*5.1);L(40,-120+i*46,40+320*e,-120+i*46,{w:5,a:.4})}
 const c=ease((T-Q[2].start-2.6)/.5);if(c>0)for(let i=0;i<9;i++){const ph=(T*.75+i*.137)%1,x=-330+(i*97)%310,y=lerp(-130,410,ph);const e=ell(x,y,24*Math.abs(Math.cos(T*5+i))+4,25);F(e,YEL,.95);P(e,{w:4})}
 ctx.restore();for(const d of[-1,1]){const X=540+d*415,Y=1130+Math.sin(T*1.5)*5;const sl=[[X-60,Y+90],[X+d*50-70,2050],[X+d*50+90,2050],[X+70,Y+80],[X-60,Y+90]];F(sl);dark(sl);const h=ell(X,Y+30,68,78);F(h,'#f4eee1');P(h,{w:5});for(let i=0;i<4;i++)P([[X-d*60,Y-18+i*32],[X-d*10,Y-22+i*32]],{w:5})}},
idea(u,d,T){const z=ease(u/d);cam(1+z*.14,540,820);bg(.2);const lit=ease((u-.55)/.18);if(lit>0){for(let i=0;i<14;i++){const a=i*.449+Math.floor(T*8)*.05;L(540+Math.cos(a)*150,430+Math.sin(a)*150,540+Math.cos(a)*(200+lit*70),430+Math.sin(a)*(200+lit*70),{w:7,c:YEL})}}
 const b=ell(540,425,88,92);F(b,lit>0?'#f3cf62':'#f8f4ea');P(b,{w:6,n:3});P([[500,470],[515,420],[540,455],[565,420],[580,470]],{w:4});const s=box(505,515,70,48);F(s,PAPER,1,false);Hh(s,{sm:false,ang:.1,sp:9});P(s,{s:false,w:5});
 person(540,2060,2.0,{...LU,mouth:lit>0?'grin':'smirk',look:[lit>0?.1:.6,-.85],brow:lit>0?-.6:.5,legs:0,rh:lit>0?[92,-470-lit*20]:null,tilt:Math.sin(T*2)*.03})},
disg(u,d,T){const z=ease(u/d);cam(1.02+z*.07,540,900);bg(.17);ground(1370);const fr=box(210,330,660,1010);F(fr,'#f6f1e4',1,false);P(fr,{s:false,w:16,n:3});P(box(240,360,600,950),{s:false,w:4});Hh(box(240,360,600,950),{sm:false,sp:70,a:.18,w:9});
 const m=ease((u-.75)/.2),h=ease((u-1.35)/.2);person(540,1335,1.18,{...LU,hat:h>.5?'top':'fedora',mus:m>.5?'curl':'thin',medal:u>1.95?1:0,mouth:'smirk',look:[0,.1],rh:u>2.5?[50,-600]:[70,-400],lh:null,brow:.6,tilt:Math.sin(T*3)*.025,blink:bk(T)});
 for(const at of[.75,1.35,1.95]){const k=(u-at)/.35;if(k>0&&k<1)for(let i=0;i<10;i++){const a=i*.63,r=230+k*120;L(540+Math.cos(a)*r,640+Math.sin(a)*r,540+Math.cos(a)*(r+50),640+Math.sin(a)*(r+50),{w:7,c:RED,a:1-k})}}
 if(u>1.95)txt('“Official”',560,1290,120,{c:RED,rot:-.05})},
hotel(u,d,T){const z=ease(u/d);cam(1.03+z*.1,540,880);Hh(box(-100,-100,1280,1200),{sm:false,ang:1.57,sp:44,a:.2,w:6});
 // chandelier
 const sw=Math.sin(T*1.6)*10;L(560,-60,560+sw,330,{w:5});P([[390+sw,370],[470+sw,425],[560+sw,440],[650+sw,425],[730+sw,370]],{w:8});for(let i=0;i<5;i++){const x=390+sw+i*85,y=370+[0,45,62,45,0][i];L(x,y,x,y-46,{w:9});const f=ell(x,y-62,9,17+Math.sin(T*9+i)*3);F(f,YEL);P(f,{w:3})}
 for(const X of[-20,890]){const c=[[X,120],[X+20,600],[X-10,1080],[X+210,1080],[X+185,600],[X+205,120],[X,120]];F(c,PAPER);Hh(c,{ang:1.5,sp:15,w:8,c:RED,a:.6});P(c,{w:5})}
 txt('GRAND HOTEL',560,300,70,{f:'Patrick'});
 person(560,1290,1.06,{...LU,hat:'top',mus:'curl',medal:1,rh:[175+Math.sin(T*4)*18,-520+Math.cos(T*4)*22],lh:[-120,-330],open:talk(T,4),look:[Math.sin(T*1.4)*.8,.3]});
 const D=[[150,1330,{hat:'cap',mus:'big',coat:'grey',fat:20}],[950,1330,{hat:'hair',mus:'',coat:'blue',fat:30,dir:-1}],[325,1400,{hat:'bowler',mus:'curl',coat:'grey',dir:1}],[790,1400,{...BU,dir:-1}]];
 D.forEach(([x,y,o],i)=>person(x,y,.92,{mouth:'smile',...o,look:[.7,-.5],blink:((T+i*.8)%2.6)<.12,tilt:Math.sin(T*2.2+i*1.9)*.05,legs:0,brow:-.5}));
 const t=[[60,1130],[1020,1130],[1180,1330],[-100,1330],[60,1130]];F(t,'#efe6d2',1,false);Hh(t,{sm:false,ang:.03,sp:15,a:.4});P(t,{s:false,w:7,n:3});const fr=box(-100,1330,1280,800);F(fr,'#e9dfc9',1,false);Hh(fr,{sm:false,ang:1.57,sp:18,a:.45});L(-100,1330,1180,1330,{w:7});
 const pl=[[420,1165],[650,1165],[690,1265],[390,1265],[420,1165]];F(pl,'#fbf8f0',1,false);P(pl,{s:false,w:4});tower(540,1255,86,{lw:.8})},
scrap(u,d,T){const z=ease(u/d);cam(1.02+z*.05,540,900);bg(.12);ground(1370);const b=T-Q[5].start,k=ease((b-1.4)/1.7);const f=(q)=>{const e=ease(k*1.5-q);return e};
 const s2=f(0),s1=f(.25);tower(560,1370,980,{off:[[0,0,Math.sin(T*24)*.004*(k<1?1:0)],[-s1*300,s1*300,-s1*1.25],[s2*225,s2*440+Math.sin(T*3)*6*s2,s2*.9]]});
 for(let i=0;i<8;i++){const p=(T*.9+i*.19)%1;if(k>.05)P([[300+i*75,650+p*620],[318+i*75,672+p*620]],{w:12,a:1-p*.5})}
 // crane
 L(120,1370,120,360,{w:9});L(180,1370,180,360,{w:9});for(let i=0;i<9;i++)L(120+(i%2)*60,1370-i*112,180-(i%2)*60,1258-i*112,{w:4});L(60,360,820,330,{w:9});L(150,250,800,330,{w:5});L(150,250,150,360,{w:6});const hx=lerp(560,790,s2),hy=lerp(395,650,s2);L(hx,335,hx,hy,{w:4});P([[hx,hy],[hx+18,hy+18],[hx,hy+36],[hx-18,hy+22]],{w:7});
 if(b>3.3){const q=ease((b-3.3)/.2);ctx.save();ctx.translate(560,820);ctx.scale(2-q,2-q);ctx.rotate(-.12);const g=box(-330,-95,660,180);F(g,PAPER,.93,false);P(g,{s:false,w:13,c:RED,n:3});txt('FOR SCRAP',0,42,140,{c:RED,f:'Patrick'});ctx.restore()}},
hush(u,d,T){const z=ease(u/d);cam(1+z*.22,540,850);Hh(box(-100,-100,1280,2150),{sm:false,sp:15,a:.4,w:6});for(const x of[140,960])person(x,1900,1.45,{...(x<500?{hat:'cap',mus:'big',coat:'grey'}:{...BU,dir:-1}),legs:0,look:[.8,0],brow:-1,tilt:.08});person(540,2050,1.95,{...LU,hat:'top',mus:'curl',medal:1,legs:0,rh:[150,-300],shush:1,look:[Math.sin(T*3.2)*.9,.1],brow:.8});if(u>.55)txt('Shhh…',790,500,130,{c:RED,rot:.1})},
crowd(u,d,T){cam(1.03,540+Math.sin(T*23)*4,900+Math.cos(T*19)*4);bg(.14);tower(540,900,560,{});ground(900);for(let r=0;r<3;r++)for(let i=0;i<5;i++){const x=80+i*230+(r%2)*110-60,y=1290+r*150,b=Math.abs(Math.sin(T*8+i*1.7+r))*32;const up=(i+r)%2==0;const X=x+80,Y=y-b-690;if(up){L(x+62,y-b-300,X,Y+20,{w:9});if(r!=1){const s=box(X-92,Y-70,185,105);F(s,'#fbf8f0',1,false);P(s,{s:false,w:5});txt(['NON!','NON!','OUTRAGE'][r%3],X,Y+8,r==2?50:74,{c:RED,f:'Patrick'})}else for(let q=-1;q<2;q++)L(X+q*24,Y+20,X+q*24,Y-60,{w:7})}
 person(x,y-b,.78,{hat:['cap','bowler','hair','','cap'][(i+r*2)%5],mus:['big','','curl','thin',''][(i+r)%5],coat:['grey','dark','blue','ochre'][(i+r*3)%4],open:.5+.5*Math.sin(T*11+i),brow:1.6,rh:[78,-470],legs:0,fat:(i*13+r*7)%30,look:[0,-.2]})}},
money(u,d,T){const z=ease(u/d);cam(1.03+z*.1,540,900);bg(.16);ground(1360);const g=ease((T-Q[7].start-1.3)/.7);
for(let i=0;i<12;i++){if(g<.4)break;const p=((T-Q[7].start)*.55+i*.083)%1;note(150+(i*173)%820+Math.sin(T*3+i)*30,lerp(520,1330,p),.7,T*2+i)}
 person(255,1360,1.08,{...BU,look:[.7,-.1],rh:[lerp(110,235,g),-330],lh:[70,-300],mouth:'smile',brow:-.4,blink:bk(T)});person(840,1360,1.08,{...LU,hat:'top',mus:'curl',medal:1,dir:-1,look:[.7,.4],rh:[lerp(150,215,g),-330],lh:[70,-300],mouth:g>.7?'grin':'smirk',open:0,brow:.7});
 bag(lerp(400,585,g),1005,1.15,{full:1});if(u>.7)txt('He believes it!',400,470,95,{rot:-.05});},
train(u,d,T){cam(1.03,540,900);bg(.1);for(let i=0;i<4;i++){const x=i*420-120-u*45;const m=[[x-60,1010],[x+130,560+(i%2)*110],[x+230,680],[x+330,520+(i%3)*70],[x+560,1010],[x-60,1010]];F(m,PAPER,1,false);Hh(m,{sm:false,sp:20,a:.35});P(m,{s:false,w:5});P([[x+80,680+(i%2)*110],[x+120,650+(i%2)*110],[x+150,690+(i%2)*110],[x+185,650+(i%2)*60]],{w:4})}
 ground(1010);const b=Math.sin(T*22)*4,ox=lerp(260,0,ease(u/1.2));for(let i=0;i<16;i++){const x=((i*92-T*700)%1470+1470)%1470-150;L(x,1330,x-24,1372,{w:14,a:.7})}L(-100,1328,1180,1328,{w:9});
 // engine
 ctx.save();ctx.translate(ox,b);const e=[[760,1290],[760,1010],[1130,1010],[1160,1290],[760,1290]];F(e,PAPER,1,false);dark(e,{sm:false});P(e,{s:false,w:6});const c=box(1030,890,56,125);F(c,PAPER,1,false);dark(c,{sm:false});for(let i=0;i<7;i++){const p=(T*.8+i/7)%1;const q=ell(1058-p*760,850-p*170+Math.sin(i*3)*20,38+p*85,30+p*60);F(q,'#f6f1e6',.85*(1-p));P(q,{w:5,a:.7*(1-p)})}
 // carriages
 for(const X of[-560,90]){const k=box(X,900,620,390);F(k,'#f3ecdc',1,false);Hh(k,{sm:false,sp:13,c:RED,a:.55});P(k,{s:false,w:7,n:3});P([[X-15,900],[X+310,868],[X+635,900]],{w:14})}
 const w=box(330,935,330,240);F(w,'#f8f4ea',1,false);ctx.save();ctx.beginPath();ctx.rect(330,935,330,240);ctx.clip();person(500,1560,.92,{...LU,mouth:'grin',legs:0,look:[.6,0],rh:[110+Math.sin(T*9)*24,-560],tilt:Math.sin(T*9)*.03});ctx.restore();P(w,{s:false,w:9,n:3});
 // the hidden man, in the last window
 const w2=box(125,950,140,190);F(w2,'#cfc8b8',1,false);Hh(w2,{sm:false,sp:9,a:.55});ctx.save();ctx.beginPath();ctx.rect(125,950,140,190);ctx.clip();const by=1262;man(196,by+230,470,{smile:.7});ctx.restore();P(w2,{s:false,w:8});
 for(const x of[60,170,560,660,800,920,1050]){const r=50;const q=ell(x,1290,r,r);F(q,PAPER);P(q,{w:9});const a=T*14;for(let i=0;i<3;i++)L(x+Math.cos(a+i*1.05)*r,1290+Math.sin(a+i*1.05)*r,x-Math.cos(a+i*1.05)*r,1290-Math.sin(a+i*1.05)*r,{w:5})}ctx.restore();
 const sx=lerp(1200,640,ease((T-Q[8].start-1.1)/.6));L(sx,560,sx,390,{w:10});const s=[[sx-190,340],[sx+200,340],[sx+270,410],[sx+200,480],[sx-190,480],[sx-190,340]];F(s,'#fbf8f0',1,false);P(s,{s:false,w:7});txt('AUSTRIA',sx+15,448,112,{c:RED,f:'Patrick'})},
twist(u,d,T){const k=ease(u/d);ctx.translate(540,850);ctx.scale(1+k*.7,1+k*.7);ctx.rotate(k*k*.5);ctx.translate(-540,-850);bg(.14);const sp=[];const n=Math.floor(14+k*110);for(let i=0;i<n;i++){const a=i*.21-T*3,r=60+i*4.6;sp.push([540+Math.cos(a)*r,850+Math.sin(a)*r])}P(sp,{w:17,c:RED,n:3,a:.75});tower(540,1130,560,{bend:Math.sin(T*6)*.22})},
shame(u,d,T){const z=ease(u/d);cam(1.02+z*.05,560,900);bg(.16);ground(1370);const b=box(545,480,520,890);F(b,'#f1ebdd',1,false);Hh(b,{sm:false,sp:22,a:.25});P(b,{s:false,w:6});const s=box(600,530,410,120);F(s,BLUE,.9,false);P(s,{s:false,w:6});txt('POLICE',805,622,104,{c:'#fbf8f0',f:'Patrick'});const dr=box(690,790,230,580);F(dr,PAPER,1,false);Hh(dr,{sm:false,sp:10,a:.55,c:BLUE});P(dr,{s:false,w:7});P(ell(718,1090,10,12),{w:6});const la=ell(805,725,30,34);F(la,YEL,.8);P(la,{w:5});
 const t1=T-Q[10].start,go=ease((t1-2.3)/1.6);const st=t1>2.3;person(lerp(430,210,go),1370,1.12,{...BU,dir:st?-1:1,look:st?[-.6,.5]:[.8,-.4],mouth:'sad',blush:cl(.35+t1*.4),sweat:T*1.1,brow:-1.5,walk:st&&go<1?T*8:null,rh:st?null:[60,-545+Math.sin(T*6)*10],lh:null,tilt:st?.1:Math.sin(T*3)*.04});
 const rx=lerp(430,210,go);if(t1>.5&&!st){const c=[[rx-250,430],[rx-210,350],[rx-60,325],[rx+80,350],[rx+110,430],[rx+70,505],[rx-60,530],[rx-210,505],[rx-250,430]];F(c,'#fbf8f0');P(c,{w:5});tower(rx-110,505,150,{lw:.8});txt('?!',rx+10,470,110,{c:RED});P(ell(rx-20,556,13,11),{w:5})}},
cafe(u,d,T){const z=ease(u/d);cam(1.03+z*.13,540,870);bg(.16);const w=box(90,300,430,560);F(w,'#f8f4ea',1,false);const m=[[90,860],[230,560],[330,690],[420,520],[520,700],[520,860],[90,860]];F(m,PAPER,1,false);Hh(m,{sm:false,sp:15,a:.4});P(m,{s:false,w:4});P(w,{s:false,w:8,n:3});L(305,300,305,860,{w:5});txt('Vienna',755,440,130,{c:RED,rot:-.05});
 const lo=T-Q[11].start,low=ease((lo-1.2)/.35);person(560,1640,1.5,{...LU,legs:0,look:low>.5?[.1,0]:[0,.8],mouth:low>.5?'grin':'smirk',brow:low>.5?1:0,lh:[-150,lerp(-440,-330,low)],rh:[150,lerp(-440,-330,low)],tilt:Math.sin(T*2.4)*.03,hands:0});
 const y=lerp(900,1080,low);const p=[[300,y+20],[555,y],[810,y+20],[830,y+370],[555,y+350],[280,y+370],[300,y+20]];F(p,'#f7f3e8',1,false);P(p,{s:false,w:6,n:3});L(555,y,555,y+350,{w:4});txt('NEWS',425,y+100,80,{f:'Patrick'});txt('No police!',690,y+100,62,{f:'Patrick',c:RED});for(let i=0;i<5;i++){L(325,y+145+i*40,525,y+140+i*40,{w:5,a:.4});L(585,y+140+i*40,790,y+145+i*40,{w:5,a:.4})}for(const x of[290,820]){const h=ell(x,y+190,40,50);F(h,'#f4eee1');P(h,{w:5})}
 const t=box(-100,1400,1280,700);F(t,'#efe6d2',1,false);Hh(t,{sm:false,ang:.03,sp:20,a:.35});L(-100,1400,1180,1400,{w:7});const c=[[880,1310],[890,1400],[980,1400],[990,1310],[880,1310]];F(c,'#fbf8f0',1,false);P(c,{s:false,w:5});for(let i=0;i<2;i++)P([[915+i*36,1290],[905+i*36+Math.sin(T*3+i)*9,1250],[920+i*36,1205]],{w:4,a:.6})},
sale(u,d,T){const again=Q[12].end-0.47,k=ease((T-again)/.16);cam(1.02+.05*ease(u/d)+(k>0&&k<1?.03:0),540,900);bg(.12);tower(700,1230,900,{});paris(1230,u*20+500,{n:3});ground(1230);
 person(lerp(-120,330,ease(u/1.1)),1370,1.15,{...LU,walk:u<1.1?u*9:null,mouth:k>0?'grin':'smirk',look:[.6,-.2],rh:u<1.1?null:[185,-420+Math.sin(T*5)*8],lh:[-95,-300],blink:bk(T)});
 const s=ease((u-1.15)/.25);if(s>0){ctx.save();ctx.translate(715,900);ctx.scale(s,s);ctx.rotate(.05+Math.sin(T*3)*.03);L(-150,-90,0,-220,{w:5});L(150,-90,0,-220,{w:5});const b=box(-215,-90,430,200);F(b,'#fbf8f0',1,false);P(b,{s:false,w:9,n:3});txt('FOR SALE',0,40,112,{f:'Patrick'});ctx.restore()}
 if(k>0){ctx.save();ctx.translate(735,600);ctx.scale(2.2-1.2*k,2.2-1.2*k);ctx.rotate(-.16);const b=box(-265,-115,530,200);F(b,PAPER,.9,false);P(b,{s:false,w:15,c:RED,n:3});txt('AGAIN!',0,32,175,{c:RED,f:'Patrick'});ctx.restore()}},
chase(u,d,T){cam(1.03,540,900);Hh(box(-100,-100,1280,1300),{sm:false,sp:17,a:.35,w:5});const x0=lerp(420,760,ease(u/d));
 paris(1180,u*520+100,{n:14});ground(1180);const r=T*13;const out=ease((u-2.15)/.7)*620;
 for(let i=0;i<2;i++){const px=lerp(-260,230,ease(u/1.1))-i*190+out*.4;person(px,1370+i*28,1.0,{...CO,walk:r+i,rh:[130,-540+Math.sin(T*17+i)*24],lh:[-90,-380],open:.6+.4*Math.sin(T*15),look:[.8,0],brow:1.5,lean:.1});}
 const lx=x0+out;person(lx,1350,1.12,{...LU,walk:r*1.05,mouth:'sad',open:.35,look:[-.8,0],brow:-1.4,lean:.16,sweat:T*2,lh:[-120,-420],rh:[130,-330]});bag(lx+170,975+Math.sin(r*2)*14,.75,{full:1});
 for(let i=0;i<5;i++){const p=(T*1.3+i*.2)%1;note(lx-60-p*420,960+Math.sin(i*4)*110+p*150,.6,T*4+i)}for(let i=0;i<5;i++)L(lx-330-i*18,800+i*95,lx-210-i*18,800+i*95,{w:6,a:.5});if(Math.floor(T*4)%2)txt('TWEEEET!',330,420,125,{c:RED,rot:-.08})},
end(u,d,T){cam(1.0+u*.02,540,900);tower(540,900,560,{bend:Math.sin(T*1.6)*.02});P([[250,905],[540,899],[830,905]],{w:5});const p=ease((u-.2)/1.15);const w=sign(540,1190,230,p,-.05);const x=540-w/2+w*p;pencil(p<1?x+Math.sin(T*34)*9:x+70+ease((u-1.4)/.5)*420,(p<1?1190-(x-540)*.05+Math.cos(T*29)*34-30:1130+ease((u-1.4)/.5)*330),Math.sin(T*23)*.04*(p<1?1:0))}
};
