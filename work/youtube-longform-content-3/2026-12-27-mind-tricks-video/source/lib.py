"""flat cartoon kit: vector drawing (skia) + soft parts simulated in water, hard parts rigid. y points down."""
import skia,numpy as np,math
from math import sin,cos,pi
W,H,FPS=1920,1080,24
def sm(x):x=min(1,max(0,x));return x*x*(3-2*x)
def lerp(a,b,t):return a+(b-a)*t
def back(x):x=min(1,max(0,x));s=1.6;x-=1;return x*x*((s+1)*x+s)+1
nz=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
rot=lambda a:np.array([[cos(a),-sin(a)],[sin(a),cos(a)]])
def col(h,a=1.):return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(255*max(0,min(1,a))))
def mixc(a,b,t):return ''.join('%02X'%int(round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t)) for i in(0,2,4))
def dk(h,k=.22):return mixc(h,'1B1A5E',k)          # shadow tone: towards deep blue
def lt(h,k=.2):return mixc(h,'FFFFFF',k)
def pt(h,a=1.):return skia.Paint(AntiAlias=True,Color=col(h,a))
def ln(h,w,a=1.):return skia.Paint(AntiAlias=True,Color=col(h,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
# ------------------------------------------------------------ shapes
def spline(p,n,closed=False):
    """points along a smooth curve through p"""
    p=np.asarray(p,float);m=len(p)
    if closed:P=np.concatenate([p[-1:],p,p[:2]]);k=m
    else:P=np.concatenate([2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]);k=m-1
    u=np.linspace(0,k,n,endpoint=not closed);i=np.minimum(u.astype(int),k-1);t=(u-i)[:,None];a,b,c,d=P[i],P[i+1],P[i+2],P[i+3];return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
def poly(p,closed=True):
    q=skia.Path();q.addPoly([skia.Point(float(x),float(y)) for x,y in p],closed);return q
def smooth(p,n=90):return poly(spline(p,n,True))
def tube(p,r,n=None):
    """tapered round limb through p with radii r: one path, no seams"""
    p=np.asarray(p,float);r=np.broadcast_to(np.asarray(r,float),(len(p),))
    if n:u=np.linspace(0,1,len(p));p=spline(p,n);r=np.interp(np.linspace(0,1,n),u,r)
    q=skia.Path();T=nz(np.gradient(p,axis=0));Nn=np.stack([-T[:,1],T[:,0]],1)
    for i in range(len(p)):q.addCircle(float(p[i,0]),float(p[i,1]),float(max(r[i],.05)))
    for i in range(len(p)-1):
        a,b,c,d=p[i]+Nn[i]*r[i],p[i+1]+Nn[i+1]*r[i+1],p[i+1]-Nn[i+1]*r[i+1],p[i]-Nn[i]*r[i];Q=np.array([a,b,c,d]);x,y=Q.T
        if (x*np.roll(y,-1)-y*np.roll(x,-1)).sum()<0:Q=Q[::-1]          # same turning direction as the circles
        q.addPoly([skia.Point(float(u),float(v)) for u,v in Q],True)
    return q
def ell(x,y,a,b=None,ang=0):
    q=skia.Path();q.addOval(skia.Rect.MakeXYWH(-a,-(b or a),2*a,2*(b or a)));m=skia.Matrix();m.setRotate(math.degrees(ang));m.postTranslate(float(x),float(y));q.transform(m);return q
def xf(path,M):q=skia.Path(path);q.transform(M);return q
LIGHT=np.array([-.55,-.83])
def fill(c,path,h,shade=9,k=.20,a=1.,extra=None,light=None):
    """flat colour with one hard-edged shadow side; extra(c) draws inside the shape"""
    if shade<=0 and not extra:c.drawPath(path,pt(h,a));return
    c.save();c.clipPath(path,skia.ClipOp.kIntersect,True);b=path.getBounds().makeOutset(4,4)
    if shade>0:
        c.drawRect(b,pt(dk(h,k),a));L=(LIGHT if light is None else light)*shade;q=skia.Path(path);q.offset(float(L[0]),float(L[1]));c.drawPath(q,pt(h,a))
    else:c.drawRect(b,pt(h,a))
    if extra:extra(c)
    c.restore()
# ------------------------------------------------------------ soft chains in water
class Chains:
    """soft strands: they stay where the water is, are pulled along by their root and bend back with their own stiffness"""
    def __init__(s,root,d,L,N,k0,k1,mx=.42):
        root,d=np.asarray(root,float),nz(np.asarray(d,float));s.N=N;s.l=np.broadcast_to(np.asarray(L,float),(len(root),))/(N-1);s.p=root[:,None]+d[:,None]*np.arange(N)[None,:,None]*s.l[:,None,None];s.v=s.p*0;u=np.linspace(0,1,N);s.k=k0*(1-u)**1.5+k1;s.mx=mx
    def step(s,root,rdir,curv,dt,flow):
        p=s.p;q=p+dt*(flow+s.v*.35);q[:,0]=root;d=nz(np.asarray(rdir,float))
        for i in range(1,s.N):
            a=curv[:,i]*s.l;ca,sa=np.cos(a),np.sin(a);dw=np.stack([d[:,0]*ca-d[:,1]*sa,d[:,0]*sa+d[:,1]*ca],1);e=nz(q[:,i]-q[:,i-1]);e=nz(e+(dw-e)*min(1,s.k[i]*dt));x=np.arctan2(d[:,0]*e[:,1]-d[:,1]*e[:,0],(d*e).sum(1));x=np.clip(x,-s.mx,s.mx);cx,sx=np.cos(x),np.sin(x);d=np.stack([d[:,0]*cx-d[:,1]*sx,d[:,0]*sx+d[:,1]*cx],1);q[:,i]=q[:,i-1]+d*s.l[:,None]
        s.v=(q-p)/dt;s.p=q
SUB=8;DT=1/FPS/SUB
F_={}
def font(sz,w=700):
    k=(w,);
    if k not in F_:F_[k]=skia.Typeface.MakeFromFile(f'../fnt/barlow-condensed-latin-{w}-normal.ttf')
    f=skia.Font(F_[k],sz);f.setEdging(skia.Font.Edging.kAntiAlias);f.setSubpixel(True);return f
def text(c,s,x,y,sz,h='FFFFFF',a=1.,al='c',w=700):
    f=font(sz,w);b=s.replace('Ā','A');tw=f.measureText(b);X=x-(tw/2 if al=='c' else tw if al=='r' else 0);c.drawString(b,X,y,f,pt(h,a))
    for i,q in enumerate(s):
        if q=='Ā':x0=X+f.measureText(b[:i]);w0=f.measureText('A');c.drawRect(skia.Rect.MakeXYWH(x0+w0*.18,y-sz*.83,w0*.64,sz*.075),pt(h,a))
    return tw
