from anim import *
def lazy(f):
    c={}
    def g():
        if 0 not in c:c[0]=f()
        return c[0]
    return g
def noise(s,t,A=3,sc=90,f=.35):return A*sin(s.x/sc+t*2*pi*f+s.y/(sc*1.7)),A*sin(s.y/sc*1.2+t*2*pi*f*.8+s.x/(sc*2.1))
# ---------- 1: the explorer on the cliff
@lazy
def S0():
    p=Pic(0);H1=['700,170 610,150 520,125 490,150','680,225 590,225 500,235','660,280 580,285 525,310','640,320 580,330 540,350'];p.hair=[p.spine(A(h),[A(o) for o in H1 if o!=h]+[A('800,60 760,250 720,330')],reach=60) for h in H1]
    p.tuft=p.spine(A('850,75 905,45 935,90'),[A('760,90 820,150 850,200')],reach=28);p.bang=[p.spine(A('900,205 950,260 960,330'),[A('840,120 880,180'),A('880,330 900,380')],reach=26)]
    p.head=smooth((470-p.y)/170)*smooth((p.x-430)/120)*smooth((1330-p.x)/80);p.chest=p.blob(720,600,260,230,.6);p.comp=p.blob(775,748,52,60,.35);p.scarf=p.blob(760,540,70,60,.6);p.mouth=p.blob(884,325,34,34,.35)
    p.flower=p.blob(112,965,120,110,.4);p.plants=smooth((p.y-1000)/60)*smooth((760-p.x)/60)+smooth((p.y-620)/50)*smooth((210-p.x)/60)*smooth((800-p.y)/50)
    p.tree=smooth((330-p.y)/60)*smooth((660-p.x)/90);p.sky=smooth((330-p.y)/90)*smooth((p.x-560)/160);mt=p.poly([[1240,360],[1480,330],[1580,280],[1700,200],[1780,190],[1900,290],[2000,300],[2000,420],[1240,420]],14);p.sky*=1-mt;p.sea=smooth((p.y-345)/60)
    g=p.im.min(2);p.spark=(smooth((g-205)/40)*(np.mgrid[0:p.h,0:p.w][0]>390)*(np.mgrid[0:p.h,0:p.w][1]>1000)).astype(np.float32);p.spark=cv2.GaussianBlur(p.spark,(0,0),1.5);return p
def gull(f,x,y,s,t):
    a=sin(t*7);k=f.copy();L=[]
    for d in(-1,1):
        q=np.array([[x,y],[x+d*s*.45,y-s*(.22+.28*a)],[x+d*s,y-s*(.02+.42*a)],[x+d*s*.5,y-s*(.08+.24*a)],[x,y+s*.1]]);cv2.fillPoly(f,[(q*16).astype(np.int32)],(255,252,246),cv2.LINE_AA,4);cv2.polylines(f,[(q[:4]*16).astype(np.int32)],False,(110,80,60),max(2,int(s*.05)),cv2.LINE_AA,4)
    cv2.ellipse(f,(int(x),int(y+s*.04)),(int(s*.2),int(s*.09)),-8,0,360,(255,252,246),-1,cv2.LINE_AA)
def intro(t,u,d):
    p=S0();z=lerp(1.0,1.13,ease(u/d));n=noise(p,t,2.2,60,.4)
    B=p.bg
    dx=p.sky*(14*u)+p.sea*n[0]+p.tree*(9*sin(t*2.1+p.y/70));dy=p.sea*n[1]+p.tree*(6*sin(t*1.7+p.x/80))
    f=bend(p,B,dx,dy,cam(z*.985,1040+10*u,560),cv2.BORDER_REFLECT_101)
    tw=bend(p,p.spark,p.sea*n[0],p.sea*n[1],cam(z*.985,1040+10*u,560));f+=(tw*(18+130*np.clip(sin(SX*.11+t*6+3*sin(SY*.13-t*2))*sin(SY*.17+t*5),0,1)))[:,:,None]
    for i in range(3):gull(f,1980-(u*(150+i*30)+i*210)*1.0,190+i*62+14*sin(t*1.3+i),40-i*8,t+i*1.3)
    im=p.fg.copy();c=blink(u,[1.25,3.55,5.1]);lid(im,856,222,33,34,c,(170,205,247),(45,35,25));lid(im,921,240,15,27,c,(170,205,247),(45,35,25))
    X,Y=0,0
    def add(q):
        nonlocal X,Y;X=X+q[0];Y=Y+q[1]
    for i,h in enumerate(p.hair):add(wave(h,t,17,1.05,3.4,i*.8,1.1))
    add(wave(p.tuft,t,13,1.3,3,0,1));add(wave(p.bang[0],t,9,1.1,3,1,1.2))
    add(rot(p.head,p.x,p.y,790,470,.022*sin(t*1.5)+.018));add((p.scarf*5*sin(t*4+p.x/22),p.scarf*3*sin(t*3.3)));add((p.chest*(p.x-720)*.012*sin(t*2.4),p.chest*(-5*sin(t*2.4))))
    add(rot(p.comp,p.x,p.y,765,640,.16*sin(t*3)));add((p.flower*9*sin(t*2.2+p.y/60),p.flower*5*sin(t*1.8)));add((p.plants*8*sin(t*2.6+p.x/45+p.y/60),p.plants*4*sin(t*2+p.x/50)))
    talk=.42*abs(sin(t*5.2))*abs(sin(t*1.9+.5));add((0,-(p.y-298)*p.mouth*talk*(p.y>298)))
    M=cam(z*1.01,1000,561,ox=-8*u,oy=0);im=np.dstack([im,p.a*255]);o=bend(p,im,X,Y,M,cv2.BORDER_REPLICATE);return over(f,o[:,:,:3],o[:,:,3]/255)
# ---------- 2: the octopus
@lazy
def S1():
    p=Pic(1);body=A('880,420 1000,330 1080,420 1090,560 1080,650');p.arm=[p.spine(P,[q for k,q in enumerate(OCT) if k!=i]+[body],tau=13) for i,P in enumerate(OCT)]
    p.mant=p.blob(960,420,190,170,.7);yy=np.mgrid[0:p.h,0:p.w];im=p.im;cor=((im[:,:,0]>118)&(im[:,:,2]>im[:,:,0]+8)&(p.a<.3)).astype(np.uint8);z=np.zeros_like(cor);cv2.fillPoly(z,[np.array([[0,560],[180,560],[262,650],[330,745],[400,840],[430,890],[520,900],[560,950],[640,1000],[640,1123],[0,1123]])],1);p.cor=cv2.GaussianBlur((cv2.morphologyEx(cor*z,cv2.MORPH_CLOSE,np.ones((9,9)))).astype(np.float32),(0,0),1.2)
    p.corw=smooth((p.y-560)/80)*smooth((640-p.x)/80);p.cor2=smooth((p.x-1760)/80)*smooth((760-p.y)/60)*smooth((p.y-300)/60);return p
def octo(t,u,d):
    p=S1();uh=t-CUT['heart'];ug=t-st[4];ub=t-(st[4]+(en[4]-st[4])*.52)
    n=noise(p,t,3.2,70,.45);cs=p.corw*(4*sin(t*1.6+p.x/60+p.y/90)),p.corw*(2*sin(t*1.3+p.x/70));c2=p.cor2*7*sin(t*1.5+p.y/70)
    k=ease((uh+.1)/1.0)*(1-ease((ub+.1)/1.2));z=lerp(1.02+.02*u,1.72,k);cx=lerp(1000,975,k);cy=lerp(561,405,k);sh=5*sin(t*.9)
    Mb=cam(lerp(1.0,1.45,k),lerp(1000,985,k),lerp(561,470,k),ox=sh);f=bend(p,p.bg,n[0]+cs[0]+c2,n[1]+cs[1],Mb,cv2.BORDER_REFLECT_101);rays(f,t,.2)
    e=ease(u/1.35);s=lerp(.42,1,e);x=lerp(-980,0,e);y=lerp(330,0,e)-60*sin(pi*e);go=sin(pi*min(1,u/1.35))
    im=p.fg.copy();c=blink(u,[1.75,3.9,6.1,7.9]);lid(im,1016,478,56,60,c,(62,118,240),(24,30,70));lid(im,1215,440,26,52,c,(56,108,232),(24,30,70))
    X=np.zeros_like(p.x);Y=np.zeros_like(p.x)
    for i,a in enumerate(p.arm):
        up=i in(5,6);q=wave(a,t,(30 if up else 18 if i in(4,7) else 46 if i not in(1,2) else 34)*(1+(.1 if up else .5)*go),.67 if up else .7 if i in(4,7) else .62+.05*(i%3),2.6 if up else 2.2 if i in(4,7) else 3.6,7.4 if up else 5.4 if i in(4,7) else i*1.35,1.15,curl=(-1 if i<3 else 1)*(0 if up else 0 if i in(4,7) else 40)*go);X+=q[0];Y+=q[1]
    b=sin(t*3.1);X+=p.mant*(p.x-960)*.035*b;Y+=p.mant*(p.y-560)*.03*b
    bob=16*sin(t*1.9);M=cam(z*s,cx-x/s*0,cy,ox=sh*1.6+x,oy=y+bob*z,r=.02*sin(t*1.2)-.25*go*(1-e))
    o=bend(p,np.dstack([im,p.a*255]),X,Y,M);f=over(f,o[:,:,:3],o[:,:,3]/255)
    if k<.5 and e>.8:c=bend(p,p.cor,cs[0],cs[1],Mb);ci=bend(p,p.im,cs[0],cs[1],Mb,cv2.BORDER_REFLECT_101);f=over(f,ci,c*ease((e-.8)/.2))
    def at(px,py):
        gx=X[int(cl(py/p.k,0,X.shape[0]-1)),int(cl(px/p.k,0,X.shape[1]-1))];gy=Y[int(cl(py/p.k,0,X.shape[0]-1)),int(cl(px/p.k,0,X.shape[1]-1))];return M@np.array([px+gx,py+gy,1])
    if e<1:
        for i in range(16):
            v=u-i*.06;
            if v>0:ee=ease(v/1.35);bubble(f,W/2+lerp(-980,0,ee)-190+40*sin(i*2.1),H/2+lerp(330,0,ee)+60*sin(i*1.7)-v*30,7+i%5*4,max(0,1-u/1.9))
    if uh>0:
        a=ease(uh/.4)
        if a>0:
            c=at(985,365);k2=np.zeros((H,W),np.float32);cv2.ellipse(k2,(int(c[0]),int(c[1])),(int(168*z),int(92*z)),-14,0,360,1.,-1);k2=cv2.GaussianBlur(k2,(0,0),14)[:,:,None]*.42*a;f=f*(1-k2)+np.array([70,30,60],np.float32)*k2
            hs=[(900,398,30),(1082,328,30),(990,364,42)];bt=lambda ph:1+.2*max(0,sin(t*2*pi*1.25-ph))**6+.1*max(0,sin(t*2*pi*1.25-ph-1))**6
            if ug>0:
                g=ease(ug/.3)*(1-.75*ease(ub/.3))
                for sg,(hx,hy,_) in zip((-1,1),hs):
                    gx,gy=hx+sg*82,hy+(24 if sg<0 else -10)
                    for j in range(6):
                        an=(-.9+.36*j);q=at(gx,gy);q2=at(gx+sg*34*math.cos(an),gy+34*sin(an)+2.5*sin(t*4+j));cv2.line(f,(int(q[0]),int(q[1])),(int(q2[0]),int(q2[1])),tuple(np.array([190,150,255])*g+f[int(cl(q[1],0,H-1)),int(cl(q[0],0,W-1))]*(1-g)),max(3,int(6*z)),cv2.LINE_AA)
                    for j in range(5):
                        w=(t*1.1+j/5)%1;q=at(lerp(hx+sg*20,gx+sg*14,w),lerp(hy,gy,w));glow(f,q[0],q[1],17*z,(255,120,130),g*sin(pi*w))
            for i,(hx,hy,s0) in enumerate(hs):
                v=uh-.38-i*.24
                if v>0:
                    pop=1+.5*math.exp(-6*v)*math.cos(16*v) if v<1 else 1;hi=1 if ug<0 else ((1.18 if ub<0 else .85) if i<2 else (.85 if ub<0 else 1.3));q=at(hx,hy);heart(f,q[0],q[1],s0*z*.8*ease(v/.12)*pop*hi*bt(0 if i<2 else 1.4),1)
            if ub>0:
                for i,a in enumerate(p.arm):
                    for j in range(7):
                        w=(t*.55+j/7+i*.09)%1
                        if w<ub*.9:q=a['r'][int(w*79)];q=at(*q);glow(f,q[0],q[1],22*z*(1-.4*w),(255,235,150),.95*ease(ub/.4)*min(1,(1-w)*6))
    bubbles(f,t,16);return f
# ---------- 3: the axolotl
LEG=[[1168,772],[1205,738],[1240,765],[1292,815],[1375,868],[1370,965],[1205,970],[1196,860],[1140,800]]
@lazy
def S2():
    p=Pic(2);allp=[AXO['tail']]+AXO['g']+AXO['l'];body=A('760,600 900,600 1050,560 1200,560 1340,560 1200,700 1000,740');p.tail=p.spine(AXO['tail'],[body]+AXO['g'][:1]+AXO['g'][2:3]+AXO['l'][:1],tau=26)
    p.g=[p.spine(q,[o for o in allp if o is not q]+[body],tau=14) for q in AXO['g']];p.l=[p.spine(q,[o for o in allp if o is not q]+[body],tau=16) for q in AXO['l']]
    p.mouth=p.blob(1245,588,95,42,.4);p.head=p.blob(1200,560,230,190,.6);p.grass=smooth((p.y-560)/120)*(smooth((520-p.x)/120)+smooth((p.x-1330)/120));m=np.zeros((p.h,p.w),np.uint8);cv2.fillPoly(m,[np.array(LEG)],1);p.leg=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.5);yy,xx=np.mgrid[0:p.h,0:p.w].astype(np.float32);a=np.array([1175,765.]);v=np.array([1290,945.])-a;p.s=((xx-a[0])*v[0]+(yy-a[1])*v[1])/(v@v);p.surf=smooth((230-p.y)/70);return p
BONE=[[(1172,768),(1222,818)],[(1222,818),(1246,858)],[(1246,858),(1228,900),(1224,934)],[(1254,862),(1272,905),(1284,946)],[(1260,860),(1300,890),(1326,922)],[(1262,854),(1305,866),(1336,880)]]
def axo(t,u,d):
    p=S2();ur=t-CUT['regrow'];n=noise(p,t,2.6,64,.45);gs=p.grass*15*sin(t*1.7+p.y/130+p.x/300)*smooth((1130-p.y)/500),p.grass*3*sin(t*1.3+p.x/80)
    k=ease(ur/.9)*(1-ease((ur-4.55)/.7));z=lerp(1.0+.012*u,1.75,k);cx=lerp(1000,1195,k);cy=lerp(562,745,k);sh=6*sin(t*.8)
    Mb=cam(lerp(1.0,1.4,k),lerp(1000,1130,k),lerp(562,700,k),ox=sh);f=bend(p,p.bg,n[0]*(1+p.surf*2)+gs[0],n[1]*(1+p.surf)+gs[1],Mb,cv2.BORDER_REFLECT_101);rays(f,t,.17,.62)
    e=ease(u/1.5);x=lerp(-1250,0,e);y=lerp(210,0,e)+40*sin(2*pi*e);go=sin(pi*min(1,u/1.5))
    im=p.fg.copy();c=blink(u,[1.9,4.3,7.0]);lid(im,1118,489,36,37,c,(206,196,248),(60,45,85));lid(im,1370,540,18,37,c,(200,190,246),(60,45,85))
    al=p.a.copy();lose=st[6]+1.25;gb=st[6]+2.75;gm=st[6]+3.6;gk=st[6]+4.15
    gone=ease((t-lose)/.35);bone=cl((t-gb)/.75);mus=cl((t-gm)/.65);skin=cl((t-gk)/.75)
    if gone>0 and skin<1:
        rev=smooth((skin*1.25-p.s)/.1) if skin>0 else 0;al=al*(1-p.leg*gone*(1-rev))
        ov=im.copy();oa=np.zeros_like(al)
        def pl(pts,q,w,col):
            P=np.array(pts,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n_=np.linspace(0,L[-1]*q,14);P=np.stack([np.interp(n_,L,P[:,0]),np.interp(n_,L,P[:,1])],1);P=(P*16).astype(np.int32);cv2.polylines(ov,[P],False,(70,50,90),w+7,cv2.LINE_AA,4);cv2.polylines(oa,[P],False,1.,w+7,cv2.LINE_AA,4);return P,col,w
        def layer(q,wf,col,kn):
            Q=[]
            for i,b in enumerate(BONE):
                r=cl(q*2.6-(0 if i==0 else .7 if i==1 else 1.6))
                if r>0:Q.append(pl(b,r,wf[min(i,2)],col))
            for P,c_,w in Q:cv2.polylines(ov,[P],False,c_,w,cv2.LINE_AA,4)
            if kn:
                for P,c_,w in Q:
                    for e_ in(P[0],P[-1]):cv2.circle(ov,(int(e_[0]),int(e_[1])),int(w*.72*16),c_,-1,cv2.LINE_AA,4);cv2.circle(oa,(int(e_[0]),int(e_[1])),int(w*.72*16),1.,-1,cv2.LINE_AA,4)
        if bone>0:layer(bone,(15,12,8),(225,246,255),1)
        if mus>0:layer(mus,(42,34,17),(120,110,238),0);layer(1,(9,8,5),(205,215,255),0)
        w=(oa*(1-(rev if skin>0 else 0)))[:,:,None];im=im*(1-w)+ov*w;al=np.maximum(al,oa*(1-(rev if skin>0 else 0)))
    X=np.zeros_like(p.x);Y=np.zeros_like(p.x)
    def add(q):
        nonlocal X,Y;X=X+q[0];Y=Y+q[1]
    add(wave(p.tail,t,64*(1+.35*go),.8+.0*go,3.2,0,1.15))
    for i,g in enumerate(p.g):add(wave(g,t,24,.75,2.6,i*.9+(3 if i>2 else 0),1.1))
    calm=1-.75*k
    for i,l in enumerate(p.l):add(wave(l,t,(30+34*go)*(calm if i==2 else 1),.85,1.1,i*2.1,.9))
    add((p.head*5*sin(t*1.4),p.head*7*sin(t*1.9+.6)));m=.38*(.5+.5*sin(t*2.6));add((0,-(p.y-562)*p.mouth*m*(p.y>562)))
    M=cam(z,cx,cy,ox=sh*1.5+x,oy=y+15*sin(t*1.6)*z,r=.018*sin(t*1.1)-.08*go);o=bend(p,np.dstack([im,al*255]),X,Y,M);f=over(f,o[:,:,:3],o[:,:,3]/255)
    def at(px,py):gy,gx=int(cl(py/p.k,0,X.shape[0]-1)),int(cl(px/p.k,0,X.shape[1]-1));return M@np.array([px+X[gy,gx],py+Y[gy,gx],1])
    if gone>0 and skin<1:
        P=np.array([[1192,850],[1212,880],[1212,935],[1228,948],[1250,915],[1278,955],[1296,945],[1280,905],[1325,935],[1335,920],[1300,885],[1342,888],[1340,870],[1290,855],[1262,815],[1235,770]],float);r=res(P,64);a=gone*(1-skin)
        for i in range(0,64,2):q=at(*r[i]);glow(f,q[0],q[1],13,(255,255,215),a*(.6+.4*sin(t*7+i*.4)))
    if t>gb-.1 and skin<1:
        w=max(bone*.6,mus*.8,skin);q=at(lerp(1185,1290,w),lerp(780,930,w));glow(f,q[0],q[1],150,(255,240,170),.5*(1-skin*.6))
    if t>gk:
        for i in range(18):
            v=t-gk-.25-i*.03
            if 0<v<1:an=i*2.4;q=at(1262,860);r_=60+210*ease(v);xx,yy=q[0]+math.cos(an)*r_,q[1]+sin(an)*r_*.8;s=13*(1-v);cv2.line(f,(int(xx-s),int(yy)),(int(xx+s),int(yy)),(200,250,255),3,cv2.LINE_AA);cv2.line(f,(int(xx),int(yy-s)),(int(xx),int(yy+s)),(200,250,255),3,cv2.LINE_AA)
    for i in range(14):xx=(i*173+t*(12+i%4*7))%(W+80)-40;yy=(i*271%900)+60+26*sin(t*.9+i);glow(f,xx,yy,15+8*sin(t*2+i),(255,245,190),.75)
    bubbles(f,t+9,8);return f
# ---------- 4: the explorer under water
@lazy
def S3():
    p=Pic(3);H=['640,300 560,330 495,420','640,200 610,215 600,235','700,130 640,150 610,200','690,420 650,480 640,560','1180,240 1260,270 1300,340','1190,330 1260,390 1262,470','1150,520 1190,560 1190,600','780,140 720,120 700,130'];hd=[A('760,330 760,470'),A('860,120 1000,90 1120,180')]
    p.hair=[p.spine(A(h),[A(o) for o in H if o!=h]+hd,reach=52) for h in H];p.ah=p.spine(A('1060,130 1075,60 1020,25 930,45'),hd,reach=26)
    p.head=smooth((640-p.y)/130)*smooth((p.x-560)/160)*smooth((1370-p.x)/120);p.mouth=p.blob(1045,462,62,58,.35);p.hand=p.blob(930,790,150,130,.45);p.comp=p.blob(808,888,54,62,.35);p.scarf=p.blob(1060,720,90,60,.6);p.chest=p.blob(760,820,330,220,.7)
    p.fl=p.spine(A('440,190 360,250 280,330 205,415'),[A('300,150 450,120'),A('150,250 420,290')],tau=16,reach=80);p.tb=p.blob(330,170,330,190,.35)*smooth((640-p.x)/90);p.th=p.spine(A('520,150 610,110 720,70'),[A('300,150 450,120')],tau=18,reach=90)
    p.cf=p.spine(A('250,770 150,770 55,760'),[],reach=95);p.bass=p.spine(A('1740,580 1600,650 1480,700 1390,730'),[],reach=110);p.corw=smooth((p.y-430)/60)*smooth((260-p.x)/120)
    p.school=p.blob(1380,120,230,130,.4);p.man=p.blob(1770,170,250,150,.35);p.mu=p.spine(A('1810,180 1770,90 1700,10'),[A('1650,210 1800,190 1960,170')],tau=16,reach=90);p.ml=p.spine(A('1870,210 1885,285'),[],reach=45);p.mt=p.spine(A('1690,195 1600,205 1470,205'),[],reach=30)
    p.jb=p.blob(1765,350,110,80,.5);p.jt=p.spine(A('1770,400 1850,480 1960,590'),[],reach=110);p.bw=p.spine(A('1490,335 1440,290 1405,240'),[A('1380,430 1500,370 1600,355')],tau=8,reach=60);p.bd=p.blob(1480,350,150,110,.35);p.dw=[p.spine(A(q),[],reach=45) for q in('1805,850 1740,800 1680,775','1820,850 1880,800 1945,745','1800,880 1730,905 1655,920','1825,880 1880,885 1945,890')];p.grass=smooth((p.y-650)/80)*smooth((p.x-1500)/100);p.pl=p.blob(1400,580,110,140,.5);p.dtl=p.blob(1810,880,150,150,.35);return p
def end(t,u,d):
    p=S3();z=lerp(1.16,1.03,ease(u/d));n=noise(p,t,2.8,66,.45);X,Y=n
    def add(q,w=1):
        nonlocal X,Y;X=X+q[0];Y=Y+q[1]
    add((p.school*(30*sin(t*1.1)+20)+0,p.school*(7*sin(p.x/22-t*9)+10*sin(t*1.4))));add((p.man*22*sin(t*.9),p.man*14*sin(t*1.3)));add(wave(p.mu,t,36,.6,1.6,0,1.1));add(wave(p.ml,t,14,.6,1,2,1));add(wave(p.mt,t,18,.7,4,0,1))
    b=sin(t*3.2);add((p.jb*(p.x-1765)*.13*b,p.jb*(p.y-420)*-.09*b));add(wave(p.jt,t,30,.7,5,0,.9));add((p.jb*0,(p.jb+p.jt['w']*.0)*10*sin(t*1.6)))
    add((p.bd*16*sin(t*1.5),p.bd*9*sin(t*2.1)));add(wave(p.bw,t,26,2.4,.8,0,1))
    for i,w in enumerate(p.dw):add(wave(w,t,11,6.3,.6,i%2*pi,1))
    add((p.dtl*10*sin(t*1.7),p.dtl*8*sin(t*2.3)));add((p.grass*(1-p.dtl)*11*sin(t*1.6+p.y/80+p.x/200),p.grass*2*sin(t)));add((p.pl*9*sin(t*1.8+p.y/60),p.pl*3*sin(t*1.4)))
    add((p.corw*5*sin(t*1.5+p.y/60),0))
    f=bend(p,p.bg,X,Y,cam(z*.99,1000,561,ox=10*sin(t*.5)),cv2.BORDER_REFLECT_101);rays(f,t,.14,.4)
    im=p.fg.copy();c=blink(u,[.9,2.9,4.4]);lid(im,943,322,52,48,c,(178,212,250),(45,35,25));lid(im,1110,330,29,43,c,(178,212,250),(45,35,25))
    X=np.zeros_like(p.x);Y=np.zeros_like(p.x)
    for i,h in enumerate(p.hair):add(wave(h,t,20,.7,3,i*.9,1.1))
    add(wave(p.ah,t,17,.8,2.6,0,1.1));add(rot(p.head,p.x,p.y,930,640,.026*sin(t*1.3)-.01));add((0,-(p.y-428)*p.mouth*.5*abs(sin(t*4.4))*abs(sin(t*1.7))*(p.y>428)))
    wr=ease((sin(t*1.1)+.6)/.5);add((p.hand*7*sin(t*11)*wr,p.hand*5*sin(t*13+1)*wr));add(rot(p.comp,p.x,p.y,800,800,.15*sin(t*2.6)));add((p.scarf*5*sin(t*2.6+p.x/28),p.scarf*3*sin(t*2.1)));add((0,p.chest*-5*sin(t*2.1)))
    q=wave(p.fl,t,70,.55,.9,0,1);add(q);add((p.tb*16*sin(t*.8),p.tb*13*sin(t*1.7+1)));add(wave(p.th,t,12,.4,1,1,1));add(wave(p.cf,t,20,1.7,2.6,0,1));add(wave(p.bass,t,26,1.2,2.6,0,1.1));add((p.corw*(1-np.minimum(1,p.cf['w']))*5*sin(t*1.5+p.y/60),0))
    o=bend(p,np.dstack([im,p.a*255]),X,Y,cam(z*1.02,1000,561,ox=-6*sin(t*.5)),cv2.BORDER_REPLICATE);f=over(f,o[:,:,:3],o[:,:,3]/255);bubbles(f,t+4,20);return f
def swipe(f,v,big,c):
    """a painted panel sweeps past; covers the picture at v=0"""
    if abs(v)>.42:return
    q=v/.42;k=lerp(0,1,ease((q+1)/2));x=lerp(-W*1.55,W*1.55,k);
    def d(D):
        for o,col in((-90,c+(255,)),(0,NAVY+(255,))):D.polygon([(x-W*.78+o*1.6,-10),(x+W*1.28-o*1.6,-10),(x+W*.78-o*1.6,H+10),(x-W*1.28+o*1.6,H+10)],fill=col)
        if big:D.text((W/2+x*.55,H/2),big,font=F1(560),fill=c+(255,),anchor='mm')
    textlayer(f,d)
def frame(t):
    if t<CUT['octo']:f=intro(t,t,CUT['octo'])
    elif t<CUT['axo']:f=octo(t,t-CUT['octo'],0)
    elif t<CUT['end']:f=axo(t,t-CUT['axo'],0)
    else:f=end(t,t-CUT['end'],DUR-CUT['end'])
    f=np.ascontiguousarray(f,dtype=np.float32);g=np.linspace(0,1,260)[:,None,None]**1.4*.55;f[-260:]=f[-260:]*(1-g)+np.array(NAVY[::-1],np.float32)*g
    o=lambda a,b:min(cl((t-a)/.4),cl((b-t)/.25))
    plate(f,'TOP 10',o(.35,CUT['octo']-.1),y=690);plate(f,'ANIMALS WITH REAL SUPERPOWERS',o(1.0,CUT['octo']-.1),(255,255,255),820)
    plate(f,'#10  THE OCTOPUS',o(CUT['octo']+.35,CUT['heart']+.1));plate(f,'3 HEARTS',o(CUT['heart']+.55,st[4]-.15));tb=st[4]+(en[4]-st[4])*.52;plate(f,'2 FOR THE GILLS',o(st[4],tb-.1));plate(f,'1 FOR THE BODY',o(tb+.1,CUT['axo']-.1))
    plate(f,'#9  THE AXOLOTL',o(CUT['axo']+.35,CUT['regrow']+.2),PINK);plate(f,'REGROWS A LOST LIMB',o(st[6]+.5,CUT['end']-.1),PINK,800)
    v=t-st[8]
    plate(f,'THE COUNTDOWN CONTINUES',o(CUT['end']+.4,st[8]-.2))
    if v>.55:
        k=ease((v-.55)/.22);s=1+.6*math.exp(-7*(v-.55))*math.cos(14*(v-.55));F=F1(int(330*k*s*(1+.02*sin(t*6)))+1);textlayer(f,lambda D:D.text((1500,400),'#1?',font=F,fill=YEL+(255,),stroke_width=16,stroke_fill=NAVY+(255,),anchor='mm'))
    caption(f,t);swipe(f,t-CUT['octo'],'10',YEL);swipe(f,t-CUT['axo'],'9',PINK);swipe(f,t-CUT['end'],'',(90,210,255))
    return f.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    import multiprocessing as mp,os
    T=[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else [i/FPS for i in range(round(DUR*FPS))];D='tst' if len(sys.argv)>1 else 'fr';os.makedirs(D,exist_ok=True);[os.remove(f'{D}/{x}') for x in os.listdir(D)]
    T=list(enumerate(T))
    def go(k):
        n=len(T);
        for i,t in T[k*n//4:(k+1)*n//4]:cv2.imwrite(f'{D}/{i:04d}.jpg',frame(t),[1,95])
    P=[mp.Process(target=go,args=(k,)) for k in range(4)];[q.start() for q in P];[q.join() for q in P];print('ok',len(T),[q.exitcode for q in P])
