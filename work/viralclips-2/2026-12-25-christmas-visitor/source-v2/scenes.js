const BLUE='#4a6684';
function txt(t,x,y,s,o={}){const {c=INK,rot=0,a=.9,f='Gochi',al='center'}=o;cnt+=2;if(cnt>limit)return;ctx.save();ctx.translate(x+J(1.2),y+J(1.2));ctx.rotate(rot);ctx.font=s+'px '+f;ctx.textAlign=al;ctx.fillStyle=c;ctx.globalAlpha=a;ctx.fillText(t,0,0);ctx.strokeStyle=c;ctx.lineWidth=s*.02;ctx.strokeText(t,J(1.5),J(1.5));ctx.restore()}
// the channel's signature, written from left to right (p 0..1)
function sign(x,y,s,p,rot=-.06){const sv=limit;limit=1e9;ctx.save();ctx.translate(x,y);ctx.rotate(rot);ctx.font=s+'px Patrick';ctx.textAlign='center';ctx.letterSpacing=(s*.045)+'px';const w=ctx.measureText('Viraltok').width;ctx.beginPath();ctx.rect(-w/2-10,-s*1.2,(w+20)*p,s*2);ctx.clip();ctx.fillStyle=RED;ctx.globalAlpha=.92;ctx.fillText('Viraltok',J(1),J(1));ctx.strokeStyle=RED;ctx.lineWidth=s*.045;ctx.strokeText('Viraltok',J(1),J(1));P([[-w*.46,s*.28],[0,s*.2],[w*.5,s*.24]],{c:RED,w:s*.06,a:.8});ctx.restore();limit=sv;return w}
const SK='#f4eee1',GRN='#5c7a55',GOWN='#5d7894';
const RV={santa:.4,awake:.35,fire:.4,listen:.35,stairs:.35,door:.35,lock:.35,behind:.35,lookup:.35,know:.3,end:.3};
const TONE={roof:'#ccd0dc',santa:'#f3e6cf',awake:'#c3c7d6',clock:'#c3c7d6',fire:'#dcc9b2',listen:'#c3c7d6',stairs:'#b9bccd',door:'#c3c7d6',grab:'#b9bccd',shake:'#c0c3d2',warn:'#c0c3d2',lock:'#bcbfcf',behind:'#b3b6c8',lookup:'#bcbfcf',smile:'#b8bacb',know:'#b3b6c8',turn:'#aaadc0',end:'#ccd0dc'};
const at=i=>Q[i].start,to=i=>Q[i].end;
const bg=(a=.3,sp=17,c=INK)=>Hh(box(-100,-100,1280,2150),{sm:false,sp,a,c,w:5});
const floor=(y,a=.4)=>{L(-100,y,1180,y,{w:5});const f=box(-100,y,1280,2100-y);F(f,PAPER,1,false);Hh(f,{sm:false,sp:20,a,ang:.04});L(-100,y,1180,y,{w:5})};
const talk=(T,i,f=13)=>T>Q[i].start&&T<Q[i].end?.15+Math.abs(Math.sin(T*f))*.7:0;
const bk=T=>(T%2.9)<.13?1:0;
function limb(p,c,w=54){P(p,{w:w+10,a:.95,n:2,j:1.5});P(p,{w,a:1,n:1,j:1,c})}
// a figure, origin at the middle of the face. kind: girl or mom. m = how much the face has changed (0..1)
function fig(x,y,s,o={}){const {kind='girl',look=[0,0],mouth=0,smile=.25,blink=0,tilt=0,worry=0,m=0,len=kind=='mom'?1010:590,back=0,lh=null,rh=null,wide=0,feet=1,hands=1}=o,mom=kind==='mom';
 const old=LW;LW=Math.min(1.3,Math.max(.6,.5/s+.35));ctx.save();ctx.translate(x,y);ctx.scale(s,s);const cc=o.dad?'#6f7a58':mom?GOWN:RED;
 if(feet)for(const d of[-1,1]){const f=ell(d*62,len+14,52,24);F(f,mom?'#cfc7b6':SK);P(f,{w:5})}
 const w=mom?172:150,b=[[-58,140],[-w+22,195],[-w,330],[-w-42,len*.75],[-w-62,len],[w+62,len],[w+42,len*.75],[w,330],[w-22,195],[58,140]];
 F([...b,b[0]]);Hh([...b,b[0]],{c:cc,sp:11,w:6,a:.68});if(mom)Hh([...b,b[0]],{c:cc,sp:19,w:6,a:.4,ang:.8});P([...b,b[0]],{w:6,n:3});
 if(!back){if(mom){P([[-58,150],[0,330],[-14,len]],{w:5});P([[58,150],[0,330]],{w:5});const nk=[[-46,140],[0,268],[46,140],[-46,140]];F(nk,SK);P([[-46,140],[0,268],[46,140]],{w:4});P([[-w-4,520],[0,546],[w+4,520]],{w:14,c:'#3f546b',a:.8})}else{P([[-52,146],[0,195],[52,146]],{w:5});for(let i=0;i<3;i++)P(ell(0,262+i*82,9,9),{w:5})}}
 const arm=(d,t)=>{const A=[d*(w-34),238],B=t||[d*(w+46),mom?600:455],M=[(A[0]+B[0])/2+d*(t?46:20),(A[1]+B[1])/2+(t?36:0)];limb([A,M,B],cc,mom?56:50);if(hands){const h=ell(B[0],B[1],29,31);F(h,SK);P(h,{w:5})}};
 if(!o.noArms){arm(-1,lh);arm(1,rh)}
 ctx.rotate(tilt);
 if(mom&&!o.dad){const bn=ell(0,-205,74,62);F(bn);Hh(bn,{sp:8,w:6,a:.8,c:'#5a4032'});P(bn,{w:5});const h=[[-138,40],[-152,-60],[-110,-165],[0,-196],[110,-165],[152,-60],[138,40],[-138,40]];F(h);Hh(h,{ang:1.4,sp:8,w:6,a:.8,c:'#5a4032'});P(h,{w:5})}
 else if(!mom){const h=[[-165,-20],[-150,-165],[0,-215],[150,-165],[165,-20],[172,110],[110,150],[-110,150],[-172,110],[-165,-20]];F(h);Hh(h,{ang:1.35,sp:8,w:5,a:.8});Hh(h,{ang:1.7,sp:14,w:5,a:.6});P(h,{w:5});if(back)for(let i=-3;i<4;i++)P([[i*24,-205],[i*42,-40],[i*40,140]],{w:5,a:.6})}
 if(back){ctx.restore();LW=old;return}
 const lg=mom?24+m*46:0,f=[[-125,-20],[-116+m*12,70],[-60+m*8,140+lg],[0,160+lg],[60-m*8,140+lg],[116-m*12,70],[125,-20],[90,-120],[0,-140],[-90,-120],[-125,-20]];F(f,m>.4?'#e9e4da':SK);P(f,{w:5,n:2});
 if(m>.1)for(const d of[-1,1])Hh([[d*112,10],[d*100,90],[d*52,130+lg],[d*70,60],[d*112,10]],{sp:9,w:4,a:.55*m});
 if(mom){const fr=[[-128,10],[-122,-110],[0,-166],[122,-110],[128,10],[100,-58],[20,-112],[-10,-116],[-100,-58],[-128,10]];F(fr);Hh(fr,{ang:.5,sp:7,w:5,a:.85,c:'#5a4032'});P(fr,{w:4})}
 else{const fr=[[-128,0],[-120,-120],[0,-165],[120,-120],[128,0],[95,-62],[60,-40],[25,-66],[-10,-42],[-50,-66],[-90,-40],[-128,0]];F(fr);Hh(fr,{ang:1.4,sp:7,w:5,a:.85});P(fr,{w:4})}
 for(const d of[-1,1]){const ex=d*52,ey=18,rx=(mom?26:29)+wide*5+m*10,ry=(mom?28:34)+wide*9+m*24;if(blink>.5)P([[ex-26,ey],[ex,ey+12],[ex+26,ey]],{w:5});else{const e=ell(ex,ey,rx,ry);F(e,'#fbf8f0');P(e,{w:5});const k=1-wide*.25;if(m>.03)F(ell(ex,ey,lerp(15,rx,cl(m*1.4)),lerp(17,ry,cl(m*1.4))),INK,.97);if(m<.7){F(ell(ex+look[0]*11,ey+look[1]*12,17*k,20*k),INK,.95);F(ell(ex+look[0]*11+6,ey+look[1]*12-8,5,6),'#fff')}else F(ell(ex,ey+4,4.5,4.5),'#f8f3e6')}
  P([[ex-28,ey-50-m*18-worry*(d<0?-2:14)],[ex,ey-58-m*18],[ex+28,ey-50-m*18-worry*(d<0?14:-2)]],{w:mom?5:4.5});if(!mom)Hh(ell(d*82,75,24,15),{c:RED,sp:8,w:4,a:.28});else if(m<.3){P([[ex+d*18,ey-20],[ex+d*36,ey-30]],{w:4})}}
 if(o.dad){const q=[[0,84],[-40,92],[-62,80],[-44,112],[0,102],[44,112],[62,80],[40,92],[0,84]];F(q,'#5a4032',.95);P(q,{w:4})}P([[-5,60],[4,74],[-7,79]],{w:4});const my=108+lg*.35;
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

const S={
roof(u,d,T){const f=()=>{cam(1.02+ease(u/d)*.2,lerp(540,470,ease(u/d)),lerp(900,820,ease(u/d)));Hh(box(-100,-100,1280,1430),{sm:false,sp:15,a:.38,w:5});moon(385,560,96);fir(60,1360,520);fir(1010,1350,640);snowHouse(T,Math.floor(cl((u-1)/2.6)*7));walker(T,cl((u-1)/2.6),ease((u-3.55)/.12));const g=[[-100,1330],[200,1312],[540,1338],[860,1314],[1180,1330],[1180,2050],[-100,2050],[-100,1330]];F(g,'#fdfbf6',1,false);P(g.slice(0,5),{w:6});Hh(g,{sm:false,sp:50,a:.15,ang:.05});flakes(T)};
 const p=.4+.6*cl(u/1.1);if(p<1){const n=count(f);cnt=0;limit=n*p;ctx.save();f();ctx.restore();limit=1e9;const tp=tip||[540,900];pencil(cl(tp[0],200,860)+Math.sin(T*31)*14,cl(tp[1],560,1250)+Math.cos(T*27)*12,Math.sin(T*19)*.05)}else{ctx.save();f();ctx.restore();if(u<1.6)pencil(720+(u-1.1)*1700,1150+(u-1.1)*1200,0)}},
santa(u,d,T){cam(1.02+ease(u/d)*.06,540,900);bg(.14,28);floor(1350,.25);fir(985,1330,820,0);for(let i=0;i<12;i++){const X=985+Math.sin(i*2.4)*(60+i*11),Y=720+i*46;const e=ell(X,Y,15,15);F(e,i%2?RED:YEL,.95);P(e,{w:3})}
 fig(165,610,.68,{kind:'mom',dad:1,look:[.8,.5],smile:.6,blink:bk(T+1),tilt:-.03+Math.sin(T*2)*.02});
 fig(425,690,.62,{kind:'mom',look:[.8,.7],smile:.75,blink:bk(T),rh:[250,60+Math.sin(T*5)*14],tilt:.05});
 fig(725,955,.63,{look:[-.4,-.9],mouth:.5,wide:.3,tilt:Math.sin(T*3)*.04});
 const k=ease((u-.35)/.3);if(k>0){ctx.save();ctx.translate(640,430);ctx.scale(k,k);const c=[[-250,0],[-215,-110],[-80,-140],[90,-145],[225,-105],[255,5],[200,105],[60,130],[-90,128],[-215,95],[-250,0]];F(c,'#fdfbf6');P(c,{w:6});const X=Math.sin(T*3)*10;const f=ell(X,6,56,60);F(f,SK);P(f,{w:4});const bd=[[X-62,10],[X-50,92],[X,116],[X+50,92],[X+62,10],[X,42],[X-62,10]];F(bd,'#fff');P(bd,{w:5});const h=[[X-62,-34],[X-20,-112],[X+92,-70],[X+60,-30],[X-62,-34]];F(h);Hh(h,{c:RED,sp:6,w:7,a:.9});P(h,{w:5});P([[X-68,-30],[X,-40],[X+66,-30]],{w:19,c:'#fff',a:1});P([[X-70,-20],[X,-29],[X+68,-20]],{w:3});F(ell(X+94,-68,16,16),'#fff');P(ell(X+94,-68,16,16),{w:4});for(const s of[-1,1])F(ell(X+s*21,-6,6,8),INK);F(ell(X,14,9,8),RED,.8);ctx.restore();P(ell(665,612,17,15),{w:5});P(ell(700,668,11,10),{w:5})}},
awake(u,d,T){cam(1.03+ease(u/d)*.16,540,900);bg(.36,16);const w=box(690,330,290,360);F(w,'#d5d8e2',1,false);moon(850,460,46);P(w,{s:false,w:8,n:3});L(835,330,835,690,{w:5});L(690,510,980,510,{w:5});
 const pl=[[170,900],[230,760],[560,735],[830,765],[890,905],[830,1050],[540,1075],[230,1045],[170,900]];F(pl,'#fbf8f0');P(pl,{w:6});Hh(pl,{sp:26,a:.2});
 fig(540,900,1.05,{look:[Math.sin(T*1.7)*.9,-.15],wide:.55,smile:.12,blink:bk(T+.4),noArms:1,feet:0});
 const y=1070+Math.sin(T*2)*5,bl=[[-100,y+40],[200,y-8],[540,y+12],[880,y-8],[1180,y+40],[1180,2100],[-100,2100],[-100,y+40]];F(bl);Hh(bl,{c:GRN,sp:16,w:7,a:.6});P(bl.slice(0,5),{w:7,n:3});P([[-100,y+120],[540,y+88],[1180,y+120]],{w:4});for(const s of[-1,1]){const h=ell(540+s*150,y+14,46,38);F(h,SK);P(h,{w:5});for(let i=-1;i<2;i++)P([[540+s*150+i*20,y-14],[540+s*150+i*20,y+16]],{w:4})}},
clock(u,d,T){const f=T>=at(3)+.62,sh=f?Math.sin(T*50)*7*cl(1-(T-at(3)-.62)*2.2):0;cam(1.02+ease(u/d)*.12,540,880);bg(.42,14);floor(1230,.45);
 const b=[[150+sh,690],[190+sh,630],[890+sh,630],[930+sh,690],[930+sh,1130],[890+sh,1190],[190+sh,1190],[150+sh,1130],[150+sh,690]];F(b,PAPER);Hh(b,{sp:13,a:.55,c:'#5a4032'});P(b,{w:8,n:3});const s=box(215+sh,720,650,380);F(s,'#1d1c21',1,false);Hh(s,{sm:false,sp:9,w:6,a:.8});P(s,{s:false,w:6});for(const X of[280,800])L(X,1190,X,1232,{w:26});
 txt(f?'00:00':'23:59',540+sh,1000,280,{c:f?'#e2503f':'#e8b64a',f:'Patrick',a:1});if(f)for(let i=0;i<14;i++){const a=i*.449,r=1+.1*Math.sin(T*9);L(540+Math.cos(a)*470*r,905+Math.sin(a)*395*r,540+Math.cos(a)*525*r,905+Math.sin(a)*450*r,{w:8,c:RED,a:.7})}},
fire(u,d,T){const t=T-at(3);cam(1.03+ease(u/d)*.1,540,900);bg(.24,20);
 // the shadow that comes out of the fireplace
 const g=ease((t-1.9)/1.5);if(g>0){ctx.save();ctx.globalAlpha=1;const X=lerp(470,250,g),top=lerp(1200,430,g),sw=Math.sin(T*1.5)*9;const sh=[[X-90,1330],[X-105+sw,top+330],[X-70+sw,top+190],[X-62+sw,top+80],[X+sw,top],[X+62+sw,top+80],[X+70+sw,top+190],[X+105+sw,top+330],[X+120,1330],[X-90,1330]];Hh(sh,{sp:7,w:8,a:.7});Hh(sh,{sp:9,w:8,a:.6,ang:.8});for(const s of[-1,1])P([[X+s*95+sw,top+290],[X+s*150+sw,top+520],[X+s*128+sw,top+700]],{w:30,a:.7});ctx.restore()}
 floor(1330,.35);const m=box(400,790,420,540);F(m,'#e8dcc6',1,false);for(let r=0;r<8;r++){L(400,790+r*68,820,790+r*68,{w:4,a:.6});for(let c=0;c<4;c++)L(440+c*110+(r%2)*50,790+r*68,440+c*110+(r%2)*50,858+r*68,{w:4,a:.6})}P(m,{s:false,w:7,n:3});const h=box(365,740,490,56);F(h,PAPER,1,false);Hh(h,{sm:false,ang:.05,sp:8,c:'#5a4032'});P(h,{s:false,w:7});
 const o=[[480,1330],[480,1030],[610,960],[740,1030],[740,1330],[480,1330]];F(o,'#1c1b1f');Hh(o,{sp:8,w:7,a:.85});P(o,{w:6});
 for(let i=0;i<4;i++){const X=440+i*105,s=[[X-24,800],[X-24,880],[X-50,915],[X-30,940],[X+22,925],[X+24,800],[X-24,800]];F(s);Hh(s,{c:RED,sp:8,w:6,a:.8});P(s,{w:4});L(X-26,808,X+26,808,{w:17,c:'#fdfbf6',a:1})}
 // soot and boots
 for(let i=0;i<14;i++){const p=((T*1.1+i*.13)%1);if(t>.9)F(ell(530+(i*53)%170,1000+p*310,6+i%5,5+i%4),'#6a666b',.9*(1-p*.5))}const by=lerp(980,1295,ease((t-1.3)/.7));if(t>1.3){ctx.save();ctx.beginPath();ctx.rect(484,1000,252,330);ctx.clip();for(const s of[-1,1]){const X=610+s*48;limb([[X,by-330],[X,by]],'#45434a',44);const f=ell(X+s*10,by+10,44,23);F(f,'#55525a');P(f,{w:6,c:'#a49d90'})}ctx.restore()}
 fir(960,1370,900,0);for(let i=0;i<13;i++){const X=960+Math.sin(i*2.4)*(45+i*12),Y=660+i*50;if(i==7)continue;const e=ell(X,Y,16,16);F(e,i%2?RED:YEL,.95);P(e,{w:3})}
 // the hidden man: one bauble
 ctx.save();ctx.translate(905,1010);ctx.rotate(Math.sin(T*2)*.09);L(0,-62,0,-30,{w:3});manHead(0,14,30,{smile:.8});ctx.restore()},
listen(u,d,T){cam(1.03+ease(u/d)*.1,540,900);bg(.36,16);const w=box(70,360,290,360);F(w,'#d5d8e2',1,false);moon(210,480,46);P(w,{s:false,w:8,n:3});L(215,360,215,720,{w:5});
 wallDoor(740,420,300,930);floor(1350);const gl=[[760,1352],[1020,1352],[1090,1450],[700,1450],[760,1352]];F(gl,'#f2cf6b',.55);
 const hb=box(60,860,60,490);F(hb,PAPER,1,false);Hh(hb,{sm:false,sp:9});P(hb,{s:false,w:6});
 fig(400,850,.95,{look:[.95,.15],wide:.5,smile:.1,tilt:.07+Math.sin(T*2)*.02,blink:bk(T),feet:0,rh:[172,40],len:560});
 const bl=[[90,1190],[250,1130],[520,1120],[690,1190],[700,1400],[90,1400],[90,1190]];F(bl);Hh(bl,{c:GRN,sp:15,w:7,a:.62});P(bl,{w:6,n:3});
 for(let i=0;i<3;i++){const k=(T*1.1+i/3)%1;P(ell(650,900,50+k*110,60+k*130,-.75,.75),{w:6,c:RED,a:.75*(1-k)})}},
stairs(u,d,T){const z=ease(u/d);ctx.save();cam(1.02+z*.12,540,lerp(900,930,z));bg(.45,13);
 const n=9;for(let i=0;i<n;i++){const f=i/n,g=(i+1)/n,k=v=>Math.pow(v,.75);const y0=lerp(1750,900,k(f)),y1=lerp(1750,900,k(g)),w0=lerp(560,150,k(f)),w1=lerp(560,150,k(g));const st=[[540-w0,y0],[540+w0,y0],[540+w1,y1],[540-w1,y1],[540-w0,y0]];F(st,'#e9e0cd',1,false);Hh(st,{sm:false,ang:.02,sp:lerp(12,16,f),w:6,a:lerp(.75,.3,f)});if(f<.5)Hh(st,{sm:false,ang:.7,sp:11,w:6,a:.6-f});P(st,{s:false,w:6})}
 wallDoor(425,520,230,380);P(ell(625,720,9,11),{w:5});const lt=box(425,893,230,12);F(lt,'#f2cf6b',1,false);F([[425,905],[655,905],[690,960],[390,960],[425,905]],'#f2cf6b',.5,false);
 for(const s of[-1,1]){L(540+s*620,1500,540+s*170,720,{w:16});for(let i=0;i<8;i++){const f=i/8;const X=540+s*lerp(600,175,f);L(X,lerp(1470,730,f),X,lerp(1740,905,f),{w:lerp(9,4,f)})}}ctx.restore();
 const t=T-at(5),e=ease((t+.3)/2.6),y=lerp(2150,1370,e),sw=Math.sin(T*1.4)*10,X=350+sw;
 const b=[[X-290,2150],[X-270,y+400],[X-190,y+260],[X-70,y+215],[X+70,y+215],[X+190,y+260],[X+270,y+400],[X+290,2150],[X-290,2150]],h=ell(X,y+75,132,152),bn=ell(X+4,y-108,70,58);for(const q of[b,h,bn]){F(q,'#1b1a1e');Hh(q,{sp:9,w:7,a:.8});P(q,{w:6})}
 const a=cl(t/.5);if(t>0)txt(t<1.45?'Sweetheart…':'come down.',560,430,120,{c:RED,a:.92*a,rot:Math.sin(T*1.3)*.02-.02})},
door(u,d,T){const o=ease((u-.35)/1.7);cam(1.03+ease(u/d)*.1,540,900);bg(.36,16);floor(1390);const f=box(330,360,450,1030);F(f,'#1b1a1e',1,false);Hh(f,{sm:false,sp:8,w:7,a:.85});
 const lx=lerp(780,430,o);for(let i=0;i<1;i++){const l=[[lx,1392],[780,1392],[lerp(800,900,o),1800],[lerp(790,330,o),1800],[lx,1392]];F(l,'#77747c',.35)}
 P(f,{s:false,w:13,n:3});const e=lerp(780,430,o),sk=(1-Math.abs(1-2*o))*0+o*70;const dr=[[330,360],[e,360-sk*.4],[e,1390+sk],[330,1390],[330,360]];F(dr,'#e9dfcb',1,false);Hh(dr,{sm:false,ang:1.52,sp:12,a:.5,c:'#5a4032'});P(dr,{s:false,w:9,n:3});P(ell(e-34*(1-o*.6),900,16*(1-o*.5),19),{w:8});
 if(o>.75){for(const s of[0,1])F(ell(620+s*44,700,6,5),'#d9d2c2',cl((o-.75)*3)*(Math.sin(T*2.6)>-.9?.6:0))}
 fig(600,930,.92,{back:1,rh:[lerp(150,40,o),200],tilt:Math.sin(T*2)*.02})},
grab(u,d,T){const t=T-at(7),pull=ease((t-2.45)/.35),back2=ease((t-3.9)/.9),sh=t>2.45&&t<3.6?Math.sin(T*46)*8:0;cam(1.03+pull*.1,lerp(540,470,pull)+sh,900+sh*.6);bg(.42,14);floor(1390,.45);
 // the hall on the right, her room on the left
 const hall=box(560,-60,640,1450);Hh(hall,{sm:false,sp:9,w:6,a:.6,ang:.7});for(let i=0;i<5;i++)L(980-i*0,1390-i*0,1180,1300,{w:4});for(let i=0;i<6;i++)L(900+i*50,1390,900+i*50,1010+i*14,{w:8});L(880,1000,1190,1080,{w:14});
 const X=t<2.45?lerp(330,735,ease((t-.2)/1.8)):lerp(735,lerp(430,300,back2),pull);const mx=lerp(-330,lerp(250,130,back2),ease((t-2.15)/.42));
 if(t>2.1){fig(mx,610,.86,{kind:'mom',look:[.8,.6],worry:1,wide:.6,smile:.05,mouth:.35,noArms:1,tilt:.06})}
 const arms=o=>{if(t<=2.15)return;const r=ease((t-2.15)/.3),hx=lerp(mx+60,X+70,r),hy=1165+o*88;if(!o)limb([[mx+100,850],[(mx+X)/2+20,980],[X-60,1130]],GOWN,50);else limb([[mx-10,890],[(mx+hx)/2,hy-10],[hx,hy]],GOWN,50)};
 const hnd=o=>{if(t<=2.15)return;const r=ease((t-2.15)/.3),hx=lerp(mx+60,X+70,r),hy=1165+o*88;if(!o)limb([[X-70,1140],[hx,hy]],GOWN,50);const h=ell(hx+8,hy,36,31);F(h,SK);P(h,{w:5});for(let i=-1;i<2;i++)P([[hx+10,hy+i*13],[hx+40,hy+i*13]],{w:4})};
 arms(0);
 fig(X,950,.8,{look:t<2.45?[.9,.1]:[-.8,-.5],wide:t>2.45?1:.3,mouth:t>2.45?.9:0,smile:.15,tilt:t>2.45?-.12*pull:Math.sin(T*8)*.03,lh:t>2.45?[-200,150]:null,rh:t>2.45?[215,140]:null});
 hnd(0);arms(1);hnd(1);
 const df=box(500,250,46,1140);F(df,PAPER,1,false);Hh(df,{sm:false,ang:1.5,sp:9});P(df,{s:false,w:6});if(t>2.45&&t<3.3)for(let i=0;i<8;i++)L(700+i*35,560+i*100,870+i*35,545+i*100,{w:9,c:RED,a:.7})},
shake(u,d,T){const s=Math.sin(T*43)*9,r=Math.cos(T*37)*7;cam(1.05+ease(u/d)*.1,540,880);bg(.4,14);
 limb([[-120,1500],[180,1210],[430+s,985+r]],GOWN,190);limb([[1200,1560],[900,1260],[650-s,1035-r]],RED,150);
 // two hands holding one small hand
 const c=[[640-s,1120-r],[560-s,1080],[500-s,990],[540-s,900],[650-s,900],[730-s,980],[720-s,1090],[640-s,1120-r]];F(c,SK);P(c,{w:7});for(let i=0;i<3;i++)P([[560-s+i*44,905],[548-s+i*44,965]],{w:6});
 const h=[[360+s,1080+r],[350+s,930+r],[430+s,830+r],[590+s,800+r],[700+s,850+r],[690+s,900+r],[560+s,930+r],[520+s,1030+r],[450+s,1110+r],[360+s,1080+r]];F(h,'#efe8da');P(h,{w:7});for(let i=0;i<4;i++){const y=835+i*42;P([[470+s,y+r+16],[600+s+i*9,y+r-8],[708+s-i*12,y+r+18]],{w:33,a:1});P([[470+s,y+r+16],[600+s+i*9,y+r-8],[706+s-i*12,y+r+18]],{w:24,a:1,n:1,c:'#efe8da',j:1})}
 for(const q of[-1,1])for(let i=0;i<3;i++)P(ell(545,955,(270+i*44),(235+i*38),q>0?-.45:Math.PI-.45,q>0?.45:Math.PI+.45),{w:7,a:.6-.15*i})},
warn(u,d,T){const s=Math.sin(T*41)*4,z=ease(u/d);cam(1.04+z*.16,540,860);bg(.42,14);fig(540+s,800,1.55,{kind:'mom',look:[T>at(9)+2.1?.9:.05,.2],worry:1.1,wide:.75,mouth:talk(T,9),smile:.05,tilt:Math.sin(T*1.5)*.02,feet:0,noArms:1});
 fig(320,1480,1.0,{back:1,feet:0});if(T>at(9)+2.25)txt('That’s not me.',590,350,100,{c:RED,rot:-.03})},
lock(u,d,T){const t=T-at(10);if(t<1.05){cam(1.05+t*.08,540,900);bg(.4,14);const dr=box(140,-60,1100,2100);F(dr,'#e9dfcb',1,false);Hh(dr,{sm:false,ang:1.52,sp:20,a:.45,c:'#5a4032'});L(140,-60,140,2050,{w:12});const pl=box(330,650,250,620);F(pl,YEL,.45,false);P(pl,{s:false,w:8,n:3});const kn=ell(455,790,82,82);F(kn,PAPER);Hh(kn,{sp:12,a:.45});P(kn,{w:8,n:3});P(ell(455,1040,34,36),{w:7});const a=ease((t-.4)/.25)*1.5;ctx.save();ctx.translate(455+Math.sin(T*40)*4,1040);ctx.rotate(a);const k=box(-13,-10,26,150);F(k,'#cbb27a',1,false);P(k,{s:false,w:6});P(ell(0,185,56,48),{w:17});ctx.restore();limb([[1150,1650],[900,1420],[590,1235]],GOWN,120);const h=ell(545+Math.sin(T*40)*4,1210,84,70);F(h,SK);P(h,{w:7});for(let i=0;i<3;i++)P([[500+i*36,1165],[486+i*36,1225]],{w:6});if(t>.62)txt('CLICK',760,560,150,{c:RED,rot:.08})}
 else{const z=ease((t-1.05)/2);cam(1.03+z*.1,540,930);bg(.44,13);floor(1410,.45);wallDoor(640,380,370,1030);F(ell(700,900,17,20),YEL,.8);P(ell(700,900,17,20),{w:6});const b=Math.sin(T*3.4)*4;fig(230,690+b,.72,{kind:'mom',look:[.9,.1],wide:.6,worry:.8,smile:.05,rh:[215,430],blink:0});fig(470,1000+b,.7,{look:[.9,-.05],wide:.7,smile:.05,blink:bk(T)})}},
behind(u,d,T){const t=T-at(12),z=ease(u/d);cam(1.02+z*.2,540,lerp(880,960,z));bg(.48,12);floor(1450,.5);const f=box(255,290,570,1160);P(f,{s:false,w:16,n:3});wallDoor(275,310,530,1125);
 const l=box(275,1436,530,20);F(l,'#f2cf6b',1,false);for(const s of[-1,1]){const X=540+s*78+Math.sin(T*.9)*16;F(box(X-46,1434,92,24),INK,1,false)}const lg=[[275,1456],[805,1456],[930,1640],[150,1640],[275,1456]];F(lg,'#f2cf6b',.35);for(const s of[-1,1]){const X=540+s*78+Math.sin(T*.9)*16;Hh([[X-46,1456],[X+46,1456],[X+72+s*30,1640],[X-72+s*30,1640],[X-46,1456]],{sm:false,sp:8,w:7,a:.7})}
 const tr=t>.9?Math.max(0,Math.sin((t-.9)*5))*.5:0;ctx.save();ctx.translate(735,905);P(ell(0,0,26,32),{w:7});ctx.rotate(-tr);const k=box(-108,-13,112,26);F(k,'#cbb27a',1,false);P(k,{s:false,w:6});ctx.restore();
 if(t>0){ctx.save();ctx.translate(540,650);ctx.rotate(Math.sin(T*1.2)*.025-.03);txt('Honey…',0,0,150,{c:RED,a:.92*cl(t/.4)});if(t>.85){txt('who are you',0,145,98,{c:RED,a:.92});txt('talking to?',0,245,98,{c:RED,a:.92})}ctx.restore()}},
lookup(u,d,T){const z=ease((T-at(13)-.1)/1.3);cam(1.04+z*.1,540,lerp(1000,880,z));bg(.44,13);const w=lerp(.1,1,z);
 // mother beside her: only as far as the shoulder
 fig(775,-270,1.75,{kind:'mom',noArms:1,feet:0,smile:.2,len:1300});limb([[610,260],[545,720],[520,1130]],GOWN,104);
 fig(330,960,1.2,{look:[lerp(.1,.65,z),-w],wide:.5+z*.3,smile:.15,feet:0,tilt:.12*z,blink:u<.2?1:0,noArms:1});const h=ell(500,1215,58,52);F(h,SK);P(h,{w:6});for(let i=-1;i<2;i++)P([[468+i*26,1195],[460+i*26,1250]],{w:5})},
smile(u,d,T){const t=T-at(14),k=ease((t+.1)/1.6),z=ease(u/d);const wh=T>at(16)&&T<to(16);cam(1.03+z*.42,540,lerp(860,830,z));bg(.46,12);
 fig(540,810,1.5,{kind:'mom',look:[-.25,lerp(.75,.45,z)],smile:lerp(.1,wh?.7:.84,k)+(T>to(16)+.1?.1:0),mouth:wh?0:0,wide:.15*k,tilt:lerp(0,.13,ease((t-1.4)/2.4)),feet:0,noArms:1,blink:t>1.3&&t<1.42?1:0});
 if(wh){const p=T-at(16);for(let i=0;i<3;i++){const q=(p*.8+i/3)%1;P(ell(540,990,130+q*150,70+q*110,.6,2.54),{w:5,a:.5*(1-q)})}}},
know(u,d,T){const z=ease(u/d);cam(1.03+z*.24,540,lerp(900,860,z));bg(.46,12);const s=Math.sin(T*38)*3*z;fig(500+s,850,1.45,{look:[lerp(.7,.1,z),lerp(-.8,.75,z)],wide:lerp(.4,1.25,z),worry:1,smile:.05,mouth:z>.7?.4:0,feet:0,noArms:1})},
turn(u,d,T){const t=T-at(18),m=ease((t-1.15)/2.1),z=ease(u/d);if(T<to(18)+.55){cam(1.03+z*.12,540,900);bg(.5,11);floor(1470,.5);
  fig(640,560,.9,{kind:'mom',m:m*.75,smile:.7+m*.3,look:[-.4,.8],tilt:lerp(.06,.24,m),lh:[-205,640]});
  fig(290,1010,.76,{look:[lerp(.2,.8,m),lerp(.5,-.8,m)],wide:.6+m*.6,worry:1,smile:.05,rh:[230,270],mouth:m>.5?.5:0});
  // her fingers grow around the small hand
  const X=462,Y=1165;for(let i=0;i<4;i++){const L1=60+m*(130+i*18);P([[X+6,Y-22+i*17],[X-L1*.45,Y-34+i*26],[X-L1,Y+10+i*36+m*24]],{w:19-m*3,a:1});P([[X+6,Y-22+i*17],[X-L1*.45,Y-34+i*26],[X-L1*.97,Y+8+i*36+m*24]],{w:11-m*2,a:1,n:1,j:.6,c:'#e6decd'})}}
 else{const q=T-to(18)-.55;cam(1.12+q*.16,540+Math.sin(T*47)*5,850);bg(.75,8);Hh(box(-100,-100,1280,2150),{sm:false,sp:10,w:8,a:.6,ang:.8});fig(540,800,1.75,{kind:'mom',m:lerp(.75,1,ease(q/.5)),smile:1,tilt:lerp(.1,.2,q),feet:0,noArms:1})}},
end(u,d,T){cam(1.0,540,900);Hh(box(-100,-100,1280,1330),{sm:false,sp:30,a:.16});ctx.save();ctx.translate(540,900);ctx.scale(.62,.62);ctx.translate(-540,-1200);snowHouse(T,0);ctx.restore();P([[150,985],[540,978],[930,985]],{w:5});flakes(T,30,1300);const p=ease((u-.25)/1.15);const w=sign(540,1240,230,p,-.05);const x=540-w/2+w*p;const o=ease((u-1.45)/.5);pencil(p<1?x+Math.sin(T*34)*9:x+70+o*420,p<1?1210-(x-540)*.05+Math.cos(T*29)*34:1180+o*330,Math.sin(T*23)*.04*(p<1?1:0))}
};
