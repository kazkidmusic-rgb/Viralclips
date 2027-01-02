const BLUE='#4a6684';
function txt(t,x,y,s,o={}){const {c=INK,rot=0,a=.9,f='Gochi',al='center'}=o;cnt+=2;if(cnt>limit)return;ctx.save();ctx.translate(x+J(1.2),y+J(1.2));ctx.rotate(rot);ctx.font=s+'px '+f;ctx.textAlign=al;ctx.fillStyle=c;ctx.globalAlpha=a;ctx.fillText(t,0,0);ctx.strokeStyle=c;ctx.lineWidth=s*.02;ctx.strokeText(t,J(1.5),J(1.5));ctx.restore()}
// the channel's signature, written from left to right (p 0..1)
function sign(x,y,s,p,rot=-.06){const sv=limit;limit=1e9;ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.font=s+'px Patrick';ctx.textAlign='center';ctx.letterSpacing=(s*.045)+'px';const w=ctx.measureText('Viraltok').width;ctx.beginPath();ctx.rect(-w/2-10,-s*1.2,(w+20)*p,s*2);ctx.clip();ctx.fillStyle=RED;ctx.globalAlpha=.92;ctx.fillText('Viraltok',J(1),J(1));ctx.strokeStyle=RED;ctx.lineWidth=s*.045;ctx.strokeText('Viraltok',J(1),J(1));P([[-w*.46,s*.28],[0,s*.2],[w*.5,s*.24]],{c:RED,w:s*.06,a:.8});ctx.restore();limit=sv;return w}
let SK='#f4eee1';const GRN='#5c7a55',GOWN='#5d7894';
const at=i=>Q[i].start,to=i=>Q[i].end;
const bg=(a=.3,sp=17,c=INK)=>Hh(box(-100,-100,1280,2150),{sm:false,sp,a,c,w:5});
const floor=(y,a=.4)=>{L(-100,y,1180,y,{w:5});const f=box(-100,y,1280,2100-y);F(f,PAPER,1,false);Hh(f,{sm:false,sp:20,a,ang:.04});L(-100,y,1180,y,{w:5})};
const talk=(T,i,f=13)=>T>Q[i].start&&T<Q[i].end?.15+Math.abs(Math.sin(T*f))*.7:0;
const bk=T=>(T%2.9)<.13?1:0;
function limb(p,c,w=54){P(p,{w:w+10,a:.95,n:2,j:1.5});P(p,{w,a:1,n:1,j:1,c})}
// a figure, origin at the middle of the face. kind: girl or mom. m = how much the face has changed (0..1)
function fig(x,y,s,o={}){const {kind='girl',look=[0,0],mouth=0,smile=.25,blink=0,tilt=0,worry=0,m=0,len=kind=='mom'?1010:590,back=0,lh=null,rh=null,wide=0,feet=1,hands=1}=o,mom=kind==='mom';
 const old=LW;LW=Math.min(1.3,Math.max(.6,.5/s+.35));ctx.save();ctx.translate(x,y);ctx.scale(s,s);const cc=o.cc||(o.dad?'#6f7a58':mom?GOWN:o.boy?'#4f7a63':RED),hc=o.hc||'#5a4032';
 if(o.legs)for(const d of[-1,1]){const st=o.step,q=(st||0)+(d>0?Math.PI:0),a=st!=null?Math.sin(q):0,lf=st!=null?Math.max(0,Math.cos(q))*46:0,ft=[d*64+a*84,len-10-lf];limb([[d*60,600],[d*68+a*46,800-lf*.6],ft],o.pc||'#5b5d6b',66);const f=ell(ft[0]+(o.dir||0)*20,ft[1]+18,60,28);F(f,o.sc||'#33333a');P(f,{w:5})}
 else if(feet)for(const d of[-1,1]){const f=ell(d*62,len+14,52,24);F(f,mom?'#cfc7b6':SK);P(f,{w:5})}
 const w=mom?172:150,b=o.legs?[[-58,140],[-w+22,195],[-w,330],[-w+8,520],[-w-4,650],[w+4,650],[w-8,520],[w,330],[w-22,195],[58,140]]:[[-58,140],[-w+22,195],[-w,330],[-w-42,len*.75],[-w-62,len],[w+62,len],[w+42,len*.75],[w,330],[w-22,195],[58,140]];
 F([...b,b[0]]);Hh([...b,b[0]],{c:cc,sp:11,w:6,a:.68});if(mom)Hh([...b,b[0]],{c:cc,sp:19,w:6,a:.4,ang:.8});P([...b,b[0]],{w:6,n:3});
 if(!back){if(o.tee){const nk=[[-50,140],[-30,176],[0,188],[30,176],[50,140],[-50,140]];F(nk,SK);P([[-50,140],[-30,176],[0,188],[30,176],[50,140]],{w:5})}else if(mom){P([[-58,150],[0,330],[-14,len]],{w:5});P([[58,150],[0,330]],{w:5});const nk=[[-46,140],[0,268],[46,140],[-46,140]];F(nk,SK);P([[-46,140],[0,268],[46,140]],{w:4});P([[-w-4,520],[0,546],[w+4,520]],{w:14,c:'#3f546b',a:.8})}else{P([[-52,146],[0,195],[52,146]],{w:5});for(let i=0;i<3;i++)P(ell(0,262+i*82,9,9),{w:5})}}
 const arm=(d,t)=>{const A=[d*(w-34),238],B=t||[d*(w+46),mom?600:455],M=[(A[0]+B[0])/2+d*(t?46:20),(A[1]+B[1])/2+(t?36:0)];limb([A,M,B],cc,mom?56:50);if(hands){const h=ell(B[0],B[1],29,31);F(h,SK);P(h,{w:5})}};
 if(!o.noArms){arm(-1,lh);arm(1,rh)}
 ctx.rotate(tilt);
 if(mom&&!o.dad){const bn=ell(0,-205,74,62);F(bn);Hh(bn,{sp:8,w:6,a:.8,c:hc});P(bn,{w:5});const h=[[-138,40],[-152,-60],[-110,-165],[0,-196],[110,-165],[152,-60],[138,40],[-138,40]];F(h);Hh(h,{ang:1.4,sp:8,w:6,a:.8,c:hc});P(h,{w:5})}
 else if(o.boy){for(const d of[-1,1]){const e=ell(d*130,20,20,30);F(e,SK);P(e,{w:5})}const h=[[-134,10],[-146,-70],[-120,-150],[-60,-196],[-20,-180],[20,-208],[70,-186],[122,-150],[146,-70],[134,10],[-134,10]];F(h);Hh(h,{ang:1.2,sp:8,w:6,a:.8,c:'#4a3526'});P(h,{w:5});if(back){const q=[[-134,0],[-128,90],[-70,138],[0,146],[70,138],[128,90],[134,0],[-134,0]];F(q);Hh(q,{ang:1.4,sp:8,w:6,a:.8,c:'#4a3526'});P(q,{w:5})}}
 else if(!mom){const h=[[-165,-20],[-150,-165],[0,-215],[150,-165],[165,-20],[172,110],[110,150],[-110,150],[-172,110],[-165,-20]];F(h);Hh(h,{ang:1.35,sp:8,w:5,a:.8});Hh(h,{ang:1.7,sp:14,w:5,a:.6});P(h,{w:5});if(back)for(let i=-3;i<4;i++)P([[i*24,-205],[i*42,-40],[i*40,140]],{w:5,a:.6})}
 if(back&&o.dad){const q=[[-128,-20],[-118,80],[-70,136],[0,150],[70,136],[118,80],[128,-20],[110,-130],[0,-168],[-110,-130],[-128,-20]];F(q);Hh(q,{ang:1.4,sp:8,w:6,a:.8,c:hc});P(q,{w:5})}
 if(back&&mom&&!o.dad){const n=box(-44,90,88,80);F(n,SK,1,false);P([[-44,120],[-44,172]],{w:5});P([[44,120],[44,172]],{w:5});const q=[[-140,10],[-128,90],[-70,130],[0,138],[70,130],[128,90],[140,10],[0,-40],[-140,10]];F(q);Hh(q,{ang:1.4,sp:8,w:6,a:.8,c:hc});P(q.slice(0,7),{w:5})}
 if(back){ctx.restore();LW=old;return}
 const lg=mom?24+m*46:0,f=[[-125,-20],[-116+m*12,70],[-60+m*8,140+lg],[0,160+lg],[60-m*8,140+lg],[116-m*12,70],[125,-20],[90,-120],[0,-140],[-90,-120],[-125,-20]];F(f,m>.4?'#e9e4da':SK);P(f,{w:5,n:2});
 if(m>.1)for(const d of[-1,1])Hh([[d*112,10],[d*100,90],[d*52,130+lg],[d*70,60],[d*112,10]],{sp:9,w:4,a:.55*m});
 if(mom){const fr=[[-128,10],[-122,-110],[0,-166],[122,-110],[128,10],[100,-58],[20,-112],[-10,-116],[-100,-58],[-128,10]];F(fr);Hh(fr,{ang:.5,sp:7,w:5,a:.85,c:hc});P(fr,{w:4})}
 else if(o.boy){const fr=[[-128,-4],[-124,-110],[0,-160],[124,-110],[128,-4],[104,-62],[70,-88],[46,-58],[10,-92],[-24,-60],[-58,-90],[-92,-58],[-128,-4]];F(fr);Hh(fr,{ang:1.2,sp:7,w:5,a:.85,c:'#4a3526'});P(fr,{w:4})}
 else{const fr=[[-128,0],[-120,-120],[0,-165],[120,-120],[128,0],[95,-62],[60,-40],[25,-66],[-10,-42],[-50,-66],[-90,-40],[-128,0]];F(fr);Hh(fr,{ang:1.4,sp:7,w:5,a:.85});P(fr,{w:4})}
 if(o.noface){Hh(ell(0,55,92,84),{sp:15,w:4,a:.2});ctx.restore();LW=old;return}
 for(const d of[-1,1]){const ex=d*52,ey=18,rx=(mom?26:29)+wide*5+m*10,ry=(mom?28:34)+wide*9+m*24;if(blink>.5)P([[ex-26,ey],[ex,ey+12],[ex+26,ey]],{w:5});else{const e=ell(ex,ey,rx,ry);F(e,'#fbf8f0');P(e,{w:5});const k=1-wide*.25;if(m>.03)F(ell(ex,ey,lerp(15,rx,cl(m*1.4)),lerp(17,ry,cl(m*1.4))),INK,.97);if(m<.7){F(ell(ex+look[0]*11,ey+look[1]*12,17*k,20*k),INK,.95);F(ell(ex+look[0]*11+6,ey+look[1]*12-8,5,6),'#fff')}else F(ell(ex,ey+4,4.5,4.5),'#f8f3e6')}
  P([[ex-28,ey-50-m*18-worry*(d<0?-2:14)],[ex,ey-58-m*18],[ex+28,ey-50-m*18-worry*(d<0?14:-2)]],{w:mom?5:4.5});if(!mom)Hh(ell(d*82,75,24,15),{c:RED,sp:8,w:4,a:.28});else if(m<.3){P([[ex+d*18,ey-20],[ex+d*36,ey-30]],{w:4})}}
 if(o.wr){for(const d of[-1,1]){P([[d*30,56],[d*56,62],[d*74,52]],{w:3,a:.7});P([[d*44,88],[d*52,112],[d*46,134]],{w:3.5,a:.7});P([[d*92,4],[d*108,-4]],{w:3,a:.7});P([[d*92,16],[d*110,18]],{w:3,a:.7})}P([[-50,-62],[0,-68],[50,-62]],{w:3,a:.6});P([[-40,-78],[0,-84],[40,-78]],{w:3,a:.6})}if(o.glasses){for(const d of[-1,1])P(ell(d*52,20,42,44),{w:6});P([[-12,14],[0,8],[12,14]],{w:5})}
 if(o.dad&&!o.clean){const q=[[0,84],[-40,92],[-62,80],[-44,112],[0,102],[44,112],[62,80],[40,92],[0,84]];F(q,'#5a4032',.95);P(q,{w:4})}P([[-5,60],[4,74],[-7,79]],{w:4});const my=108+lg*.35;
 if(m>.25||smile>.85){const W2=lerp(48,104,cl((smile-.6)*1.2+m*.5)),D=lerp(10,38,cl(m*1.2)),up=lerp(12,46,cl(smile*.6+m*.5));const u=[[-W2,my-up],[-W2*.5,my+4],[0,my+10],[W2*.5,my+4],[W2,my-up]],l=[[W2,my-up],[W2*.55,my+6+D],[0,my+16+D],[-W2*.55,my+6+D],[-W2,my-up]];const q=[...u,...l];F(q,m>.25?INK:'#fdfbf4',.95);P(q,{w:5});for(let i=-5;i<=5;i++){const tx=i*W2*.15,ty=my+9-Math.abs(i)*Math.abs(i)*up*.03;if(m>.25)F([[tx-W2*.062,ty],[tx+W2*.062,ty],[tx,ty+D*(.95-Math.abs(i)*.1)],[tx-W2*.062,ty]],'#f4eede',1,false);else L(tx,ty-1,tx,ty+D*.7,{w:2.5})}}
 else if(mouth>.12){const q=ell(0,my,21,4+18*mouth);F(q,INK,.85);P(q,{w:4})}
 else{const c=lerp(-13,26,smile),ww=26+smile*28;P([[-ww,my-c*.6],[0,my+c*.4],[ww,my-c*.6]],{w:5.5})}
 ctx.restore();LW=old}
function flakes(T,n=46,y1=1950){for(let i=0;i<n;i++){const s=5+(i*7%9),x=((i*173+Math.sin(T*.8+i)*38+T*22)%1200)-60,y=((i*271+T*(70+s*11))%y1)-20;const e=ell(x,y,s,s);F(e,'#ffffff',.95);P(e,{w:2,a:.5,n:1})}}
function moon2(x,y){moon(x,y,72)}
const print=(x,y,s,r)=>{ctx.save();ctx.translate(x,y);ctx.rotate(r);const a=ell(0,0,26*s,13*s),b=ell(-34*s,0,12*s,10*s);F(a,INK,.8);F(b,INK,.8);ctx.restore()};
function snowHouse(T,steps){ // big house, snow on the roof, one lit window
 const b=box(230,860,620,470);F(b,'#efe7d6',1,false);for(let i=0;i<9;i++)L(230,905+i*50,850,905+i*50,{w:3,a:.4});P(b,{s:false,w:7,n:3});
 const c=box(660,430,96,220);F(c,PAPER,1,false);Hh(c,{sm:false,sp:11,a:.6,c:RED});P(c,{s:false,w:6});const cs=[[645,440],[655,408],[708,396],[762,408],[772,440],[645,440]];F(cs,'#fdfbf6');P(cs,{w:5});
 const r=[[165,880],[540,470],[915,880],[165,880]];F(r,'#fdfbf6',1,false);P(r,{s:false,w:7,n:3});const sn=[[150,872],[200,915],[270,885],[340,925],[430,888],[520,930],[610,890],[700,926],[790,886],[870,918],[930,872]];P(sn,{w:7});
 for(let i=0;i<steps;i++){const f=i/6;const X=lerp(255,520,f),Y=lerp(835,540,f);print(X+(i%2?12:-8),Y+(i%2?22:0),1.15,-.84)}
 for(const[X,lit]of[[300,0],[600,1]]){const w=box(X,960,165,170);F(w,lit?'#f2cf6b':'#b9b6b0',1,false);if(!lit)Hh(w,{sm:false,sp:9,a:.6});else{ctx.save();ctx.beginPath();ctx.rect(X,960,165,170);ctx.clip();fig(X+82,1072,.34,{look:[0,-1],feet:0,wide:.4});ctx.restore()}P(w,{s:false,w:7,n:3});L(X+82,960,X+82,1130,{w:3,a:lit?.35:.8});const s=[[X-14,1132],[X+40,1116],[X+120,1118],[X+180,1132],[X-14,1134]];F(s,'#fdfbf6');P(s,{w:4})}
 const d=box(478,1150,110,180);F(d,PAPER,1,false);Hh(d,{sm:false,sp:8,c:GRN,a:.8});P(d,{s:false,w:6});P(ell(533,1205,25,25),{c:RED,w:9})}
function fir(x,y,h,sn=1){for(let i=2;i>=0;i--){const yy=y-h*.12-i*h*.26,w=h*(.3-i*.075);const t=[[x-w,yy],[x-w*.35,yy-h*.2],[x,yy-h*.4],[x+w*.35,yy-h*.2],[x+w,yy],[x,yy+h*.03],[x-w,yy]];F(t);Hh(t,{sp:10,w:6,c:GRN,a:.75});P(t,{w:5});if(sn)P([[x-w*.6,yy-h*.09],[x-w*.25,yy-h*.2],[x,yy-h*.33]],{w:9,c:'#fdfbf6',a:1})}L(x,y-h*.1,x,y,{w:h*.04})}
const wallDoor=(x,y,w,h,o={})=>{const d=box(x,y,w,h);F(d,'#e9dfcb',1,false);Hh(d,{sm:false,ang:1.52,sp:13,a:.45,c:'#5a4032'});P(d,{s:false,w:8,n:3});for(const[a,b]of[[.08,.4],[.54,.38]]){const p=box(x+w*.16,y+h*a,w*.68,h*b);P(p,{s:false,w:5})}};

// the visitor on the roof: a tall dark shape; p = how far up (0..1), turn = looks at us
function walker(T,p,turn){const x=lerp(262,540,p),y=lerp(842,532,p),ph=p*7*Math.PI,mv=p>0&&p<1,b=mv?-Math.abs(Math.sin(ph))*9:0,h=300;
 for(const d of[0,1]){const a=mv?Math.sin(ph+d*Math.PI):d*.5-.25,fx=x+a*42,lift=mv?Math.max(0,Math.cos(ph+d*Math.PI))*24:0,fy=y-a*46-lift;P([[x,y-h*.42+b],[x+a*30+10,y-h*.2+b-lift*.5],[fx,fy-6]],{w:21,a:1});P([[fx-8,fy-4],[fx+24,fy-14]],{w:15,a:1})}
 const t=y-h+b,sw=Math.sin(ph)*5,c=[[x-22,t+62],[x-46,t+100],[x-56+sw,t+190],[x-70+sw*2,y-62+b],[x-30+sw,y-74+b],[x+8,y-60+b],[x+48+sw,y-78+b],[x+48,t+185],[x+42,t+98],[x+20,t+62],[x-22,t+62]];F(c,'#1b1a1e');dark(c,{sp:7,w:6});P(c,{w:5});
 const hd=[[x-30,t+58],[x-34,t+22],[x-10,t-12],[x+16,t-8],[x+34,t+26],[x+26,t+62],[x-30,t+58]];F(hd,'#1b1a1e');dark(hd,{sp:6,w:5});P(hd,{w:5});
 for(const d of[-1,1]){const a=mv?Math.sin(ph+(d>0?0:Math.PI)):.1;P([[x+d*36,t+104],[x+d*58+a*14,t+168],[x+d*50+a*40,t+236]],{w:17,a:1});for(let i=-1;i<2;i++)P([[x+d*50+a*40,t+234],[x+d*50+a*40+i*8,t+262]],{w:4,a:1})}
 if(turn>0)for(const d of[-1,1])F(ell(x+d*12,t+24,5.5*turn,6.5*turn),'#fdfbf4')}


// a present; lid = how far the lid is lifted, eyes = something looks out
function gift(x,y,w,h,c,o={}){const {rib=RED,lid=0,eyes=0,br=0,bow=1,tilt=0,black=0,look=0}=o;ctx.save();ctx.translate(x,y);ctx.rotate(tilt);const W1=w*(1+br*.07),H1=h*(1+br*.09);
 const bu=br*w*.06,sd=[0,.25,.5,.75,1].map(f=>[W1/2+Math.sin(f*Math.PI)*bu,-H1*f]);const b=[...sd.map(([a,c])=>[-a,c]).reverse(),...sd,[-W1/2,-H1]];
 if(lid>0){const g=box(-W1/2+6,-H1-lid,W1-12,lid+8);F(g,'#0f0e11',1,false);if(eyes>0){const ey=-H1-lid*.45;for(const d of[-1,1]){const e=ell(d*w*.12,ey,w*.05,Math.min(lid*.36,w*.06)*eyes);F(e,'#fdfbf4');F(ell(d*w*.12+look*w*.02,ey,w*.02,Math.min(lid*.3,w*.028)*eyes),INK)}}}
 F(b,black?'#232127':PAPER,1,false);if(black){Hh(b,{sm:false,sp:9,w:7,a:.75});Hh(b,{sm:false,sp:12,w:6,a:.55,ang:.8});for(let i=0;i<4;i++)P([[-W1*.42+i*W1*.24,-H1*.9],[-W1*.36+i*W1*.24,-H1*.5],[-W1*.44+i*W1*.25,-H1*.1]],{w:3,c:'#8c8894',a:.35})}else Hh(b,{sm:false,c,sp:10,w:6,a:.75});P(b,{s:false,w:6,n:3});
 const v=box(-w*.055,-H1,w*.11,H1);F(v,rib,.95,false);P(v,{s:false,w:4});
 const L1=box(-W1/2-w*.04,-H1-lid-h*.16,W1+w*.08,h*.18);F(L1,black?'#232127':PAPER,1,false);if(black){Hh(L1,{sm:false,sp:8,w:7,a:.8})}else Hh(L1,{sm:false,c,sp:8,w:6,a:.85});P(L1,{s:false,w:6,n:3});const v2=box(-w*.055,-H1-lid-h*.16,w*.11,h*.18);F(v2,rib,.95,false);
 if(bow){const yy=-H1-lid-h*.16;for(const d of[-1,1]){const q=[[0,yy],[d*w*.12,yy-w*.17],[d*w*.27,yy-w*.13],[d*w*.24,yy-w*.02],[0,yy]];F(q,rib,.95);P(q,{w:5})}F(ell(0,yy-w*.03,w*.045,w*.045),rib);P(ell(0,yy-w*.03,w*.045,w*.045),{w:4})}ctx.restore()}
function xtree(x,y,h,T,lit=1){fir(x,y,h,0);for(let i=0;i<17;i++){const f=i/17,X=x+Math.sin(i*2.4)*h*(.03+f*.23),Y=y-h*.93+f*h*.78;const e=ell(X,Y,h*.017,h*.017);F(e,[RED,YEL,BLUE][i%3],.95);P(e,{w:3});if(lit&&i%3==1&&Math.sin(T*3+i)>-.3)for(let k=0;k<5;k++){const a=k*1.257;L(X+Math.cos(a)*h*.024,Y+Math.sin(a)*h*.024,X+Math.cos(a)*h*.036,Y+Math.sin(a)*h*.036,{w:3,c:YEL})}}
 const s=[];for(let i=0;i<=10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?h*.02:h*.048;s.push([x+Math.cos(a)*r,y-h*.985+Math.sin(a)*r])}F(s,YEL,1,false);P(s,{s:false,w:4})}
const DAD={kind:'mom',dad:1};
// Santa: face 'dark' (hidden), 'grin' (hidden, only teeth) or 'dad' (the father's face); bend = legs bent backwards
function santa(x,y,s,o={}){const {face='dark',bend=0,lh=null,rh=null,tilt=0,legs=1,back=0,m=.3,look=[0,0]}=o;ctx.save();ctx.translate(x,y);ctx.scale(s,s);const old=LW;LW=Math.min(1.3,Math.max(.6,.5/s+.35));
 if(legs)for(const d of[-1,1]){const hp=[d*66,590],kn=[d*66+lerp(6*d,d*150,bend),lerp(790,740,bend)],ft=[d*66+lerp(6*d,-d*30,bend),lerp(990,1000,bend)];limb([hp,kn],RED,66);limb([kn,ft],RED,50);const b=ell(ft[0]+d*lerp(14,-34,bend),ft[1]+14,58,34);F(b,INK);P(b,{w:6});if(bend>.4){P(ell(kn[0],kn[1],40,40),{w:5});P([[kn[0]-d*20,kn[1]-30],[kn[0]+d*8,kn[1]],[kn[0]-d*22,kn[1]+26]],{w:5})}}
 LW=old;fig(0,0,1,{...DAD,cc:RED,len:600,feet:0,lh,rh,back,look,tilt,m:face=='dad'?m:0,smile:face=='dad'?1:.2,wide:face=='dad'?.5:0});LW=Math.min(1.3,Math.max(.6,.5/s+.35));
 P([[-226,596],[0,606],[226,596]],{w:40,c:'#fdfbf6',a:1});P([[-230,618],[0,628],[230,618]],{w:4});if(!back)P([[0,262],[0,580]],{w:34,c:'#fdfbf6',a:1});P([[-178,470],[0,488],[178,470]],{w:36,a:1});if(!back){const k=box(-34,456,68,60);P(k,{s:false,w:11,c:YEL,a:1})}
 for(const[d,t]of[[-1,lh],[1,rh]]){const B=t||[d*218,600];const h=ell(B[0],B[1],36,38);F(h,INK);P(h,{w:5})}
 ctx.save();ctx.rotate(tilt);if(face!='dad'&&!back){ // a pale face behind a white beard, made unreadable by the camera's static
  const f=[[-122,-60],[-122,60],[-60,138],[0,152],[60,138],[122,60],[122,-60],[0,-120],[-122,-60]];F(f,SK);P(f,{w:5});
  const bd=[[-128,20],[-142,120],[-84,214],[0,256],[84,214],[142,120],[128,20],[70,86],[0,70],[-70,86],[-128,20]];F(bd,'#f3f0e9');Hh(bd,{ang:1.4,sp:12,a:.35});P(bd,{w:5});
  if(face=='grin'){const g=ease(o.g??1),W2=112*g,q=[[-W2,62],[-W2*.5,92],[0,100],[W2*.5,92],[W2,62],[W2*.6,134],[0,152],[-W2*.6,134],[-W2,62]];F(q,'#8d3a34');for(const b of[0,1])for(let i=-6;i<=6;i++){const X=i*W2*.145,Y=b?142-i*i*1.5:94-i*i*.8;F(box(X-W2*.066,b?Y-20:Y,W2*.132,20),'#fdfbf4',1,false);P(box(X-W2*.066,b?Y-20:Y,W2*.132,20),{s:false,w:2,n:1,a:.6})}P(q,{w:5})}
  if(cnt<limit){const c=['#f6f3ea','#cfccc4','#a5a39e','#77767a','#e2dfd6'];for(let r=0;r<6;r++){const y=-74+r*(face=='grin'?20:22),dx=J(22);for(let k=0;k<9;k++){ctx.globalAlpha=.96;ctx.fillStyle=c[Math.floor(rnd()*5)];ctx.fillRect(-138+dx+k*30,y,31,face=='grin'?21:23)}}ctx.globalAlpha=1}}
 const h=[[-140,-78],[-116,-200],[-20,-300],[90,-292],[176,-190],[128,-206],[136,-78],[-140,-78]];F(h);Hh(h,{c:RED,sp:7,w:8,a:.9});P(h,{w:6});P([[-146,-88],[0,-116],[146,-88]],{w:50,c:'#fdfbf6',a:1});P([[-156,-64],[0,-90],[156,-64]],{w:4});P([[-156,-112],[0,-142],[156,-112]],{w:4});const pm=ell(180,-172,34,34);F(pm,'#fdfbf6');P(pm,{w:5});ctx.restore();LW=old;ctx.restore()}
function secCam(x,y,s,d=1,o={}){const {on=1,ang=0,front=0}=o;ctx.save();ctx.translate(x,y);ctx.scale(s*d,s);if(front){for(const[r,c]of[[120,'#d8d4ca'],[92,'#3a3940'],[62,'#17161a'],[34,'#33405a']]){const e=ell(0,0,r,r);F(e,c);P(e,{w:5})}F(ell(-18,-20,11,11),'#fdfbf4');if(on)F(ell(0,94+12,11,11),'#e0261a')}
 else{P([[130,-130],[130,-30],[60,-20]],{s:false,w:22,a:1});F(box(110,-160,44,60),'#8f8c86',1,false);P(box(110,-160,44,60),{s:false,w:5});ctx.rotate(ang);const b=box(-110,-62,210,110);F(b,'#e6e2d8',1,false);Hh(b,{sm:false,sp:13,a:.35});P(b,{s:false,w:7,n:3});P([[-134,-74],[112,-74]],{w:14,a:1});const l=box(-150,-46,42,78);F(l,'#1b1a1e',1,false);P(l,{s:false,w:5});P(ell(-150,-7,12,32),{w:6,c:'#8fa3c4',a:.8});if(on){F(ell(60,-6,12,12),'#e0261a');P(ell(60,-6,22,22),{w:3,c:'#e0261a',a:.5})}}ctx.restore()}
// what the camera sees, with its overlay; f draws the picture
function feed(T,label,time,f,o={}){const {gl=0}=o;const b=box(-100,-100,1280,2150);F(b,'#1f1f24',1,false);Hh(b,{sm:false,sp:12,w:6,a:.6});const x0=45,y0=320,w=990,h=1050;ctx.save();ctx.beginPath();ctx.rect(x0,y0,w,h);ctx.clip();F(box(x0,y0,w,h),'#e4e6e0',1,false);ctx.save();if(gl)ctx.translate(J(26*gl),J(10*gl));f();ctx.restore();
 for(let y=y0;y<y0+h;y+=14){ctx.globalAlpha=.10;ctx.fillStyle='#101418';ctx.fillRect(x0,y,w,5)}ctx.globalAlpha=.16;ctx.fillStyle='#101418';ctx.fillRect(x0,y0+((T*210)%(h+160))-160,w,110);ctx.globalAlpha=1;
 if(gl)for(let i=0;i<7*gl;i++){ctx.globalAlpha=.75;ctx.fillStyle=i%2?'#17161a':'#f3f1ea';ctx.fillRect(x0+rnd()*w*.6,y0+rnd()*h,w*(.2+rnd()*.5),6+rnd()*26)}ctx.globalAlpha=1;ctx.restore();P(box(x0,y0,w,h),{s:false,w:9,n:2,c:'#8d8b92'});
 const pl=(X,Y,W2)=>{ctx.globalAlpha=.72;ctx.fillStyle='#17161a';ctx.fillRect(X,Y,W2,68);ctx.globalAlpha=1};pl(68,342,label.length*27+36);txt(label,86,393,54,{c:'#fdfbf4',f:'Patrick',al:'left',a:1});pl(826,342,186);if(T%1<.6)F(ell(858,376,15,15),'#e0261a');txt('REC',886,394,54,{c:'#fdfbf4',f:'Patrick',al:'left',a:1});if(time)pl(760,1278,250);txt(time||'',985,1329,56,{c:'#fdfbf4',f:'Patrick',al:'right',a:1})}
function phone(x,y,s,T,o={}){const {time='2:13 AM',msg=null,p=0,sub=''}=o;ctx.save();ctx.translate(x,y);ctx.scale(s,s);const r=(a,b,w,h,q)=>[[a+q,b],[a+w-q,b],[a+w,b+q],[a+w,b+h-q],[a+w-q,b+h],[a+q,b+h],[a,b+h-q],[a,b+q],[a+q,b]];const c=r(-300,-520,600,1040,60);F(c,'#1b1a1e',1,false);P(c,{s:false,w:10,n:3});const i=r(-268,-480,536,960,40);F(i,'#cfd8ea',1,false);Hh(i,{sm:false,sp:22,a:.16});P(i,{s:false,w:4});txt(time,0,-250,132,{f:'Patrick',a:1});txt('December 24',0,-172,54,{f:'Patrick',a:.7});
 if(msg&&p>0){const k=ease(p);ctx.save();ctx.translate(0,lerp(-420,10,k));const n=r(-245,-90,490,190,32);F(n,'#fffdf6',1,false);P(n,{s:false,w:6});secCam(-172,14,.42,1);txt(msg[0],-95,-10,58,{f:'Patrick',al:'left',a:1,c:RED});txt(msg[1],-95,56,50,{f:'Patrick',al:'left',a:1});ctx.restore()}ctx.restore()}
