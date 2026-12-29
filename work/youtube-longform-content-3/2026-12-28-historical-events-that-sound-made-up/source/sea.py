from lib import *
def tones(a,b,n):return [mixc(a,b,i/(n-1)) for i in range(n)]
def sheets(c,cam,t,top,bot,y0=-260,dy=150,n=8,par0=.10,a=1.):
    """bands of water, each moving at its own depth"""
    c.drawPaint(pt(lt(top,.15)));T=tones(top,bot,n)
    for i in range(n):
        k=par0+i*.03;x=np.arange(-40,W+81,40.);y=y0+i*dy+26*np.sin((x+cam[0]*k)*.0031+i*1.7+t*.22)+13*np.sin((x+cam[0]*k)*.0067+i*2.9-t*.3)-cam[1]*k*.6+540
        c.drawPath(poly(np.concatenate([np.stack([x,y],1),[[W+80,H+400],[-40,H+400]]])),pt(T[i],a))
def rays(c,t,x0=500,a=.12,h='FFFFFF',n=7):
    for i in range(n):
        x=x0+i*210+40*sin(t*.35+i*1.9);w=46+26*sin(i*2.3+t*.4);k=a*(.55+.45*sin(t*.8+i*2.1));p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,-50),skia.Point(0,900)],[col(h,k),col(h,0)]));c.drawPath(poly([(x,-60),(x+w*1.4,-60),(x+w*2.6-380,960),(x-380-w,960)]),p)
def hill(c,cam,par,yb,h,amp,ph,freq=.0022,shade=None):
    x=np.arange(-40,W+81,24.);X=x+cam[0]*par;y=yb-cam[1]*par+amp*np.sin(X*freq+ph)+amp*.42*np.sin(X*freq*2.7+ph*2)+amp*.12*np.sin(X*freq*7+ph);P=poly(np.concatenate([np.stack([x,y],1),[[W+80,H+900],[-40,H+900]]]))
    if shade:fill(c,P,h,shade,.14,light=np.array([-.2,-1.]) )
    else:c.drawPath(P,pt(h))
def coral(c,x,y,h,s,seed,t=0):
    g=np.random.default_rng(seed)
    def br(p,a,L,r,n):
        q=p+np.array([cos(a),sin(a)])*L;fill(c,tube([p,(p+q)/2+g.normal(0,L*.05,2),q],[r,r*.92,r*.86],10),h,r*.35,.2)
        if n:
            k=g.integers(2,4)
            for i in range(k):br(q,a+lerp(-.62,.62,(i+.5)/k)+g.normal(0,.13),L*g.uniform(.6,.8),r*.80,n-1)
    br(np.array([x,y+20.]),-pi/2+g.normal(0,.12),s*.42,s*.085,3)
def fan(c,x,y,h,s,seed):
    g=np.random.default_rng(seed);c.save();c.translate(x,y);n=9
    for i in range(n):a=-pi/2+lerp(-.95,.95,i/(n-1));l=s*(.72+.28*cos((a+pi/2)*1.2))*g.uniform(.92,1.05);p=np.array([[0,10],[cos(a)*l*.5+sin(i)*4,sin(a)*l*.5],[cos(a)*l,sin(a)*l]]);fill(c,tube(p,[s*.05,s*.062,s*.075],16),h if i%2 else dk(h,.10),s*.03,.2)
    c.restore()
def weed(c,x,y,h,l,t,ph,w=13,cur=1.):
    u=np.linspace(0,1,18);dx=cur*(sin(t*1.1+ph)*.16*u**1.5+.07*np.sin(t*1.9+ph-u*4.2)*u)*l;P=np.stack([x+dx,y-u*l*(1-.03*np.abs(dx)/l)],1);r=w*np.sin(np.clip(u*.93+.07,0,1)*pi)**.6+.8;fill(c,tube(P,r,30),h,w*.38,.2)
def rock(c,x,y,h,s,seed):
    g=np.random.default_rng(seed);a=np.linspace(pi,2*pi,8);p=[(x+cos(q)*s*g.uniform(.9,1.12)*1.25,y+sin(q)*s*g.uniform(.75,1.05)) for q in a];fill(c,smooth([(x-s*1.5,y+160)]+p+[(x+s*1.5,y+160)],80),h,s*.12,.2)
def fish(c,x,y,s,h,t,ph,ang=0,flip=1,stripe=None):
    """swims with its tail; body bends as one wave"""
    c.save();c.translate(x,y);c.rotate(math.degrees(ang));c.scale(s*flip,s);u=np.linspace(0,1,16);w=np.sin(t*11+ph-u*3.2)*u**1.6*6;P=np.stack([lerp(34,-30,u),w],1);r=np.interp(u,[0,.12,.38,.7,1],[3,12,17,10,3.6]);tl=P[-1];d=.35*cos(t*11+ph-3.2)
    c.save();c.translate(*map(float,tl));c.rotate(math.degrees(-d));c.drawPath(smooth([(5,0),(-12,-8),(-27,-19),(-22,0),(-27,19),(-12,8)],36),pt(dk(h,.10)));c.restore()
    c.drawPath(smooth([(16,-14),(2,-25),(-12,-19),(-14,-8)],26),pt(dk(h,.10)))
    fill(c,tube(P,r,26),h,5,.18,extra=(lambda c:[c.drawPath(tube([[x_,-20],[x_-3,20]],4),pt(stripe)) for x_ in(12,-5)]) if stripe else None);c.drawPath(smooth([(6,3),(-7,5+3*sin(t*9+ph)),(-9,12+4*sin(t*9+ph)),(2,9)],20),pt(dk(h,.16)));c.drawCircle(23,-3,3.6,pt('FFFFFF'));c.drawCircle(24,-3,2.1,pt('17152E'));c.restore()
def bubble(c,x,y,r,a=1.):c.drawCircle(x,y,r,pt('DFFBFF',.35*a));c.drawCircle(x,y,r,ln('FFFFFF',max(1.2,r*.13),.85*a));c.drawCircle(x-r*.35,y-r*.35,r*.2,pt('FFFFFF',.95*a))
class Bub:
    """bubbles in world space: they leave a moving mouth, then rise at their own speed and wobble"""
    def __init__(s,src,times,n=7,size=1.,seed=1,rise=150,spread=1.):
        g=np.random.default_rng(seed);s.b=[]
        for t0 in times:
            for i in range(n):q=t0+i*.055+g.uniform(0,.03);p=src(q);s.b.append((q,p[0]+g.normal(0,7)*size*spread,p[1]+g.normal(0,5)*size,g.uniform(4,15)*size*(1 if i%3 else 1.5),g.uniform(0,6),g.uniform(.8,1.25)*rise))
    def draw(s,c,t):
        for q,x,y,r,ph,v in s.b:
            a=t-q
            if a>0:k=min(1,a/.12);bubble(c,x+6*sin(a*6+ph)*min(1,a),y-v*(a-.25*(1-math.exp(-a*4))),r*k*(1+.12*a))
def specks(c,cam,t,n=60,seed=4,a=.35,h='FFFFFF'):
    g=np.random.default_rng(seed)
    for i in range(n):x,y,z=g.uniform(0,W+100),g.uniform(0,H+100),g.uniform(.5,1.4);c.drawCircle(float((x-cam[0]*z+9*sin(t*.6+i))%(W+100)-50),float((y-cam[1]*z-t*7*z+6*sin(t*.8+i*2))%(H+100)-50),1.3*z+.6,pt(h,a*z*.7))
