import cv2,numpy as np,json,sys,os
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,N=1920,1080,24,96;V=json.load(open('voice.json'));cv2.setNumThreads(1)
ST=[('film','ANIMATED FILM'),('clay','CLAY'),('felt','FELT PUPPETS'),('paper','PAPER'),('flat','FLAT CARTOON'),('comic','COMIC BOOK'),('blocks','BLOCKS'),('oil','OIL PAINTING'),('glow','GLOWING DEEP SEA'),('doc','NATURE DOCUMENTARY')]
INTRO=5.4;OUT=3.6;DUR=INTRO+len(ST)*4+OUT
F=lambda s:ImageFont.truetype('../fnt/barlow-condensed-latin-700-normal.ttf',s)
Y_,X_=np.mgrid[0:H,0:W].astype(np.float32)
def rays(t,a,x0=.6):
    g=np.zeros((H//4,W//4),np.float32)
    for i in range(7):
        c=(x0+(i-3)*.13+.015*np.sin(t*.5+i))*W/4;w=(13+9*np.sin(i*2.3));k=90;cv2.fillPoly(g,[np.array([[c-w*.3,-5],[c+w*.3,-5],[c+w*1.7-k,H/4],[c-w*1.2-k,H/4]],np.int32)],float(max(0,.55+.45*np.sin(t*1.1+i*2.1))))
    g=cv2.GaussianBlur(g,(0,0),8)*np.linspace(1,0,H//4,dtype=np.float32)[:,None]**1.3;return cv2.resize(g,(W,H))[:,:,None]*a
RN=np.random.default_rng(2);PT=[(RN.random(),RN.random(),RN.uniform(1,3.4),RN.random()*6) for _ in range(90)]
VIG=(1-.30*np.clip((np.hypot((X_-W/2)/W,(Y_-H/2)/H)-.35)/.45,0,1)**1.6)[:,:,None]
def sat(f,s,c=1,b=0):g=f.mean(2,keepdims=True);f=g+(f-g)*s;return (f-128)*c+128+b
def kuwa(f,r):
    m=cv2.blur(f,(r+1,r+1));v=cv2.blur((f**2).sum(2),(r+1,r+1))-(m**2).sum(2);h=r//2+1;Ms=[];Vs=[]
    for dx,dy in((-h,-h),(h,-h),(-h,h),(h,h),(0,-h),(0,h),(-h,0),(h,0)):T=np.float32([[1,0,dx],[0,1,dy]]);Ms.append(cv2.warpAffine(m,T,f.shape[1::-1],borderMode=cv2.BORDER_REPLICATE));Vs.append(cv2.warpAffine(v,T,f.shape[1::-1],borderMode=cv2.BORDER_REPLICATE))
    w=1/(np.maximum(np.array(Vs),1)**2+20);w/=w.sum(0);return (np.array(Ms)*w[...,None]).sum(0)
def oil(f,i):
    f=cv2.resize(f,(1280,720)).astype(np.float32);o=f.copy();g=np.random.default_rng(100+(i//2)%6);f+=cv2.resize(g.normal(0,16,(90,160,3)).astype(np.float32),(1280,720),interpolation=cv2.INTER_CUBIC);f=kuwa(kuwa(f,8),5);fn=kuwa(cv2.GaussianBlur(o,(0,0),.7),3);m=cv2.dilate(cv2.GaussianBlur(np.abs(fn-f).max(2),(0,0),2.5),np.ones((9,9)));m=cv2.GaussianBlur(np.clip((m-14)/22,0,1),(0,0),4)[...,None];f=f*(1-m)+fn*m;L=cv2.GaussianBlur(f.mean(2),(0,0),2);gx,gy=cv2.Sobel(L,5,1,0),cv2.Sobel(L,5,0,1);E,Q,G=[cv2.GaussianBlur(x,(0,0),9) for x in(gx*gx,gx*gy,gy*gy)];an=.5*np.arctan2(2*Q,E-G)+np.pi/2;co=np.sqrt((E-G)**2+4*Q*Q)/(E+G+60);an=an*1.;tx,ty=np.cos(an),np.sin(an);bx,by=.95,.32;tx,ty=tx*co+bx*(1-co),ty*co+by*(1-co)
    y,x=np.mgrid[0:720,0:1280].astype(np.float32);nz=cv2.GaussianBlur(g.random((720,1280)).astype(np.float32),(0,0),1.5);nz=(nz-nz.mean())/nz.std();acc=nz*0;px,py=[x.copy(),x.copy()],[y.copy(),y.copy()];col=f*0
    for k in range(9):
        for d in(0,1):
            s=2.2*(1 if d else -1);ax=cv2.remap(tx.astype(np.float32),px[d],py[d],1,borderMode=1);ay=cv2.remap(ty.astype(np.float32),px[d],py[d],1,borderMode=1);px[d]=(px[d]+s*ax).astype(np.float32);py[d]=(py[d]+s*ay).astype(np.float32);acc+=cv2.remap(nz,px[d],py[d],1,borderMode=1);col+=cv2.remap(f,px[d],py[d],1,borderMode=1)
    acc/=18;acc/=acc.std();kk=.55*(1-.85*m);f=col/18*kk+f*(1-kk);hl=cv2.Sobel(acc,5,1,1,ksize=5);hl/=hl.std();f=f+(acc[...,None]*7+np.clip(hl,-2.5,2.5)[...,None]*6)*(1-.45*m);return cv2.resize(sat(f,1.28,1.12),(W,H),interpolation=cv2.INTER_CUBIC)
def half(f):
    L=f.mean(2);p=11;u=(X_*.866+Y_*.5)/p;v=(-X_*.5+Y_*.866)/p;d=np.hypot(u-np.round(u),v-np.round(v));k=np.clip((L-60)/150,0,1);dot=np.clip((d-(.46-.40*k)[...]*.0-.30*(1-0*k)*(1-k)-.04)*6+.5,0,1);return f*(1-.20*(1-dot)*(L<175)*(L>45))[...,None]
def shot(s,i,label=True,full=True):
    src='film' if s=='oil' else s;j=i-i%2 if s in('clay','paper','blocks','oil') else i;t=j/FPS;f=cv2.imread(f'fr_{src}/{j:03d}.png')
    if f is None:return np.full((H,W,3),90,np.float32)
    if s=='oil':f=oil(f,j)
    else:
        f=cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
        if f.shape and s not in('flat','comic'):f=f+.35*(f-cv2.GaussianBlur(f,(0,0),2.2))
    if s=='film':f=sat(f,1.18,1.10,-6);f+=(255-f)*rays(t,.30);f*=VIG
    if s=='clay':f=sat(f,1.08,1.06);f*=VIG;f*=1+.012*np.sin(j*2.1)
    if s=='felt':f=sat(f,1.10,1.08);f*=VIG
    if s=='paper':f=sat(f,1.08,1.05);f+=cv2.resize(np.random.default_rng(1).normal(0,3,(H//2,W//2)).astype(np.float32),(W,H))[...,None]
    if s=='comic':f=half(f)
    if s=='blocks':f=sat(f,1.15,1.10,-4)
    if s=='oil':f+=(255-f)*rays(t,.18)
    if s in('glow',):b=cv2.resize(cv2.GaussianBlur(cv2.resize(np.clip(f-60,0,255),(480,270)),(0,0),9),(W,H));f=f*1.12+b*1.15
    if s=='doc':
        f=sat(f,1.12,1.22,2);f+=(np.array([200,235,190])-f)*rays(t,.34);f*=VIG;o=f.copy()
        for x,y,r,p in PT:cv2.circle(o,(int((x*W+t*14*r+12*np.sin(t+p))%W),int((y*H-t*5*r+9*np.sin(t*1.3+p))%H)),int(r+1),(205,225,200),-1,cv2.LINE_AA)
        f=f*.62+cv2.GaussianBlur(o,(0,0),1.6)*.38;f+=np.random.default_rng(j).normal(0,3.2,(H,W,1))
    return f.clip(0,255)
def text(f,draw):
    im=Image.new('RGBA',(W,H));draw(ImageDraw.Draw(im));z=np.asarray(im).astype(np.float32);al=z[:,:,3:]/255;return f*(1-al)+z[:,:,2::-1]*al
NV=(12,20,40);YE=(255,205,64);ez=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def tag(n,name,t):
    k=ez((t-.05)/.35)*ez((3.98-t)/.18)
    def d(D):
        w=F(76).getlength(name);x=-w-330+k*(w+390);D.polygon([(x,884),(x+150,884),(x+118,1016),(x,1016)],fill=YE);D.polygon([(x+160,884),(x+w+250,884),(x+w+218,1016),(x+128,1016)],fill=NV+(235,));D.text((x+66,950),str(n),font=F(112),fill=NV,anchor='mm');D.text((x+182,950),name,font=F(76),fill='white',anchor='lm')
    return d
def wall(i,t,app=1.):
    o=np.full((H,W,3),(40,20,12),np.float32);w,h=360,203;gx,gy=(W-5*w)/6,16
    for n,(s,name) in enumerate(ST):
        k=ez((t-n*.09)/.3) if app else 1
        if k<=0:continue
        q=cv2.imread(f'th/{s}_{i%N:03d}.jpg');x=int(gx+(n%5)*(w+gx));y=int(270+(n//5)*(h+150)+40*(1-k));o[y:y+h,x:x+w]=o[y:y+h,x:x+w]*(1-k)+q*k
    def d(D):
        for n,(s,name) in enumerate(ST):
            if ez((t-n*.09)/.3)>.5 or not app:x=gx+(n%5)*(w+gx);y=270+(n//5)*(h+150);D.text((x,y+h+34),f'{n+1}',font=F(52),fill=YE,anchor='lm');D.text((x+(58 if n==9 else 36),y+h+36),name,font=F(36),fill='white',anchor='lm')
        D.text((W/2,140),'10 STYLES' if app else 'WHICH ONE IS YOURS?',font=F(120),fill=YE,anchor='mm')
    return text(o,d)
def frame(m):
    t=m/FPS
    if t<INTRO:return wall(m,t)
    if t>=DUR-OUT:return wall(m,t-(DUR-OUT),0)
    u=t-INTRO;n=min(9,int(u/4+1e-6));i=min(N-1,int(round((u-n*4)*FPS)));f=np.array(cv2.imread(f'gr/{ST[n][0]}_{i:03d}.png'),np.float32);return text(f,tag(n+1,ST[n][1],i/FPS))
def pool(fn,L):
    import multiprocessing as mp
    P=[mp.Process(target=lambda k:[fn(x) for x in L[k::4]],args=(k,)) for k in range(4)];[p.start() for p in P];[p.join() for p in P];print([p.exitcode for p in P])
if __name__=='__main__':
    a=sys.argv[1]
    if a=='test':
        for s in sys.argv[3].split(','):cv2.imwrite(f'pt_{s}.jpg',shot(s,int(sys.argv[2])),[1,92])
    if a=='grade':
        os.makedirs('gr',exist_ok=True);os.makedirs('th',exist_ok=True)
        def g(x):f=shot(*x).astype(np.uint8);cv2.imwrite(f'gr/{x[0]}_{x[1]:03d}.png',f,[16,1]);cv2.imwrite(f'th/{x[0]}_{x[1]:03d}.jpg',cv2.resize(f,(360,203),interpolation=cv2.INTER_AREA),[1,93])
        pool(g,[(s,i) for s in (sys.argv[2].split(',') if len(sys.argv)>2 else [s for s,_ in ST]) for i in range(N)])
    if a=='final':
        os.makedirs('fin',exist_ok=True);pool(lambda m:cv2.imwrite(f'fin/{m:04d}.jpg',frame(m).clip(0,255).astype(np.uint8),[1,95]),list(range(round(DUR*FPS))))
