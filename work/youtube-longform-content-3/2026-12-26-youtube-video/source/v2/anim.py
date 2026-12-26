import cv2,numpy as np,sys,json,math
from rig import *
from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080;FPS=24
cv2.setNumThreads(1)
V=json.load(open('vo_am_michael.json'));st=[v['start'] for v in V];en=[v['end'] for v in V]
DUR=29.9
# shots: start times
CUT=dict(intro=0,octo=st[2]-.25,heart=st[3]-.2,axo=st[5]-.25,regrow=st[6]-.15,end=st[7]-.25);ORD=list(CUT);
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)));cl=lambda x,a=0,b=1:min(b,max(a,x));lerp=lambda a,b,t:a+(b-a)*t
sin=np.sin;pi=math.pi
def smooth(x):x=np.clip(x,0,1);return x*x*(3-2*x)
class Pic:
    """one drawing: cut-out layer + clean background, both can be bent"""
    def __init__(s,i):
        s.im=cv2.imread(f'p{i}.png').astype(np.float32);s.bg=cv2.imread(f'b{i}.png').astype(np.float32);s.a=(cv2.imread(f'a{i}.png',0)/255.).astype(np.float32)
        s.h,s.w=s.a.shape;s.k=4;y,x=np.mgrid[0:s.h:s.k,0:s.w:s.k].astype(np.float32);s.x,s.y=x,y;s.fw=[];s.bw=[]
        # colour of the drawing runs on a little outside the cut-out, so edges never show old background
        m=(s.a>.97).astype(np.uint8);q=.25;sm=cv2.resize(s.im.astype(np.uint8),None,fx=q,fy=q,interpolation=cv2.INTER_AREA);mm=cv2.resize(m,sm.shape[1::-1],interpolation=cv2.INTER_NEAREST)
        near=cv2.dilate(mm,np.ones((9,9)));f=cv2.inpaint(sm,((mm==0)&(near>0)).astype(np.uint8),3,cv2.INPAINT_TELEA);f=cv2.resize(f,(s.w,s.h),interpolation=cv2.INTER_LINEAR).astype(np.float32);t=smooth((s.a-.5)/.5)[:,:,None];s.fg=s.im*t+f*(1-t)
        s.x0=np.mgrid[0:s.h,0:s.w].astype(np.float32)[::-1]
    def spine(s,P,others=(),tau=16,reach=None):
        """field data for one bendy limb: weight, position along it (0..1) and its side direction"""
        def near(P):
            r=res(P,80);d=np.full(s.x.shape,1e9,np.float32);j=np.zeros(s.x.shape,np.int32)
            for n,(a,b) in enumerate(r):
                e=np.hypot(s.x-a,s.y-b);m=e<d;d[m]=e[m];j[m]=n
            return r,d,j
        r,d,j=near(P);T=np.gradient(r,axis=0);T/=np.hypot(*T.T)[:,None];N=np.stack([-T[:,1],T[:,0]],1);u=(j/79.).astype(np.float32);w=np.ones_like(d)
        if len(others):
            z=np.stack([d]+[near(o)[1] for o in others]);z-=z.min(0);e=np.exp(-z/tau);w=e[0]/e.sum(0)
        if reach:w=w*smooth(1.6-d/reach)
        b=lambda q:cv2.GaussianBlur(q.astype(np.float32),(0,0),4)
        return dict(w=b(w),u=b(u),nx=b(N[j,0]),ny=b(N[j,1]),tx=b(T[j,0]),ty=b(T[j,1]),r=r,N=N)
    def blob(s,cx,cy,rx,ry,soft=.5):d=np.hypot((s.x-cx)/rx,(s.y-cy)/ry);return smooth((1+soft-d)/soft)
    def poly(s,P,soft=12):
        m=np.zeros(s.x.shape,np.uint8);cv2.fillPoly(m,[(np.array(P)/s.k).astype(np.int32)],1);return cv2.GaussianBlur(m.astype(np.float32),(0,0),soft/s.k*2)
def wave(L,t,A,f,k,ph=0,p=1.4,curl=0):
    u=np.clip(L['u'],0,1);q=L['w']*u**p*(A*sin(2*pi*f*t-k*u+ph)+curl);return q*L['nx'],q*L['ny']
def rot(w,x,y,cx,cy,a):c,s_=math.cos(a)-1,math.sin(a);return w*((x-cx)*c-(y-cy)*s_),w*((x-cx)*s_+(y-cy)*c)
def bend(p,img,dx,dy,M,border=cv2.BORDER_CONSTANT):
    """bend the picture and place it on the screen with the 2x3 matrix M (picture -> screen)"""
    Mi=cv2.invertAffineTransform(M);X,Y=SX,SY;px=Mi[0,0]*X+Mi[0,1]*Y+Mi[0,2];py=Mi[1,0]*X+Mi[1,1]*Y+Mi[1,2]
    px,py=px.astype(np.float32),py.astype(np.float32)
    if dx is not None:
        gx=cv2.remap(dx.astype(np.float32),px/p.k,py/p.k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);gy=cv2.remap(dy.astype(np.float32),px/p.k,py/p.k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);px,py=px-gx,py-gy
    return cv2.remap(img,px,py,cv2.INTER_LINEAR,borderMode=border,borderValue=0)
SY,SX=np.mgrid[0:H,0:W].astype(np.float32)
def cam(z,cx,cy,ox=0,oy=0,r=0):c,s_=math.cos(r)*z,math.sin(r)*z;return np.array([[c,-s_,W/2+ox-c*cx+s_*cy],[s_,c,H/2+oy-s_*cx-c*cy]],np.float32)
def over(f,rgb,a):a=a[:,:,None];return f*(1-a)+rgb*a
def glow(f,x,y,r,c,a):
    x0,x1,y0,y1=int(max(0,x-r)),int(min(W,x+r)),int(max(0,y-r)),int(min(H,y+r))
    if x1<=x0 or y1<=y0:return
    d=np.hypot(SX[y0:y1,x0:x1]-x,SY[y0:y1,x0:x1]-y)/r;g=(np.clip(1-d,0,1)**2*a)[:,:,None];f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-g)+np.array(c[::-1],np.float32)*g
RN=np.random.default_rng(5);BUB=[(RN.random(),RN.random(),RN.uniform(5,22),RN.uniform(.5,1.2),RN.random()*6) for _ in range(26)]
def bubble(f,x,y,r,a=1):
    if not(-r<x<W+r and -r<y<H+r):return
    o=f.copy() if 0 else None;S=4;ov=f[max(0,int(y-r-4)):int(y+r+4),max(0,int(x-r-4)):int(x+r+4)]
    if ov.size==0:return
    k=ov.copy();cx,cy=x-max(0,int(x-r-4)),y-max(0,int(y-r-4));p=lambda q,w:(int(q*16),int(w*16))
    cv2.circle(k,p(cx,cy),int(r*16),(236,214,150),-1,cv2.LINE_AA,4);ov[:]=ov*(1-.16*a)+k*.16*a;k=ov.copy();cv2.circle(k,p(cx,cy),int(r*16),(255,250,225),max(1,int(r*.12)),cv2.LINE_AA,4);cv2.ellipse(k,p(cx,cy),p(r*.66,r*.66),0,195,255,(255,255,255),max(2,int(r*.18)),cv2.LINE_AA,4);cv2.circle(k,p(cx+r*.4,cy+r*.42),int(r*.1*16),(255,255,255),-1,cv2.LINE_AA,4);ov[:]=ov*(1-.85*a)+k*.85*a
def bubbles(f,t,n=26,a=1):
    for i,(x,y,r,v,p) in enumerate(BUB[:n]):
        yy=H+60-((y*1300+t*v*150)%1300);bubble(f,x*W+sin(t*1.7+p)*14,yy,r*(1+.05*sin(t*5+p)),a)
def rays(f,t,a=.16,x0=.55):
    g=np.zeros((H//4,W//4),np.float32)
    for i in range(7):
        c=(x0+(i-3)*.12+.02*math.sin(t*.5+i))*W/4;w=(16+10*math.sin(i*2.3))*(1+.25*math.sin(t*.9+i*1.7));k=.35+.15*math.sin(t*.3+i);b=max(0,.55+.45*math.sin(t*1.1+i*2.1))
        cv2.fillPoly(g,[np.array([[c-w*.3,-5],[c+w*.3,-5],[c+w*1.6-k*150,H/4],[c-w*1.2-k*150,H/4]],np.int32)],b)
    g=cv2.GaussianBlur(g,(0,0),7)*np.linspace(1,.1,H//4,dtype=np.float32)[:,None];g=cv2.resize(g,(W,H))[:,:,None]*a;f+= (np.array([235,250,215],np.float32)-f)*g
def lid(im,cx,cy,rx,ry,c,skin,line,ang=0,low=0):
    """eyelid: close an eye by c (0 open .. 1 shut), painted on the drawing itself"""
    if c<=.02:return
    x0,x1,y0,y1=int(cx-rx*1.5),int(cx+rx*1.5),int(cy-ry*1.5),int(cy+ry*1.5);q=im[y0:y1,x0:x1];S=q.copy();n=30
    a=np.linspace(pi,2*pi,n);top=[(cx+math.cos(b)*rx,cy+math.sin(b)*ry) for b in a];yy=lambda x:cy+ry*(-1+2*c*.86)*math.sqrt(max(0,1-((x-cx)/rx)**2)) if c>.5 else cy-ry*(1-2*c*.86)*math.sqrt(max(0,1-((x-cx)/rx)**2))
    ed=[(x,yy(x)) for x in np.linspace(cx+rx,cx-rx,n)];P=np.array(top+ed);P=((P-[x0,y0])*16).astype(np.int32);cv2.fillPoly(S,[P],skin,cv2.LINE_AA,4);E=((np.array(ed)-[x0,y0])*16).astype(np.int32);cv2.polylines(S,[E],False,line,max(3,int(ry*.13)),cv2.LINE_AA,4);q[:]=S
def blink(t,ts):return max([0]+[1-abs(t-b)/.1 for b in ts if abs(t-b)<.1]) if 1 else 0
def fnt(n,s):return ImageFont.truetype(f'../fnt/{n}.ttf',s)
F1=lambda s:fnt('barlow-condensed-latin-700-normal',s);F2=lambda s:fnt('inter-latin-700-normal',s)
def textlayer(f,draw):
    im=Image.new('RGBA',(W,H));draw(ImageDraw.Draw(im));z=np.asarray(im).astype(np.float32);ys=np.where(z[:,:,3].max(1)>0)[0]
    if len(ys)==0:return
    a,b=ys[0],ys[-1]+1;al=z[a:b,:,3:]/255;f[a:b]=f[a:b]*(1-al)+z[a:b,:,2::-1]*al
NAVY=(14,24,48);YEL=(255,205,64);PINK=(255,150,190)
def plate(f,s,k,c=YEL,y=60):
    if k<=0:return
    F=F1(84);w=F.getlength(s);x=-w-160+ease(k)*(w+220)
    def d(D):D.polygon([(x-12,y),(x+w+74,y),(x+w+44,y+118),(x-12,y+118)],NAVY+(238,));D.rectangle([x-26,y,x-12,y+118],c+(255,));D.text((x+18,y+59),s,font=F,fill=c+(255,),anchor='lm')
    textlayer(f,d)
CAP=[]
for v in V:
    ws=v['text'].split();n=len(v['text']);g=[];cur=''
    for w in ws:
        if len(cur)+len(w)>40 and cur:g.append(cur.strip());cur=''
        cur+=w+' '
        if w[-1] in '.?,' and len(cur)>10:g.append(cur.strip());cur=''
    if cur:g.append(cur.strip())
    tot=sum(len(q) for q in g);a=v['start']
    for q in g:b=a+(v['end']-v['start'])*len(q)/tot;CAP.append((a,b,q));a=b
def caption(f,t):
    for a,b,q in CAP:
        if a-.03<=t<b+.12 and not any(a2-.03<=t for a2,_,_ in CAP if a2>a):
            k=.92+.08*ease((t-a+.03)/.12);F=F2(int(58*k));textlayer(f,lambda D:D.text((W/2,H-92),q,font=F,fill=(255,255,255,255),stroke_width=7,stroke_fill=NAVY+(255,),anchor='mm'));return
def heart(f,x,y,s,a=1,c=(70,60,255)):
    if s<=2:return
    glow(f,x,y,s*3.1,(255,90,110),.75*a);t=np.linspace(0,2*pi,60);X=16*np.sin(t)**3;Y=-(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))
    k=f.copy();P=lambda z,ox=0,oy=0:((np.stack([x+ox+X*z/16,y+oy+Y*z/16],1))*16).astype(np.int32)
    cv2.fillPoly(k,[P(s*1.16)],(255,255,255),cv2.LINE_AA,4);cv2.fillPoly(k,[P(s)],c,cv2.LINE_AA,4);cv2.ellipse(k,(int(x-s*.42),int(y-s*.4)),(int(s*.2),int(s*.13)),-35,0,360,(215,205,255),-1,cv2.LINE_AA);f[:]=f*(1-a)+k*a
