"""helpers for every story. Scale: a drawn person s=1 is 380 px for 1.75 m; a small person S=1 is 95 px; the helicopter follows the small person beside it"""
from w import *
from s1 import cam_
VI=dict(jac='A24BE0',jac2='7E35B8',tro='2E3A5E',hair='7A4A32',skin='F0BFA0',hat='FFFFFF',band='E77C8A',beanie=1)
SN='E9F1FA'
def shake(t,a):return a*(sin(t*31)+.6*sin(t*47+1)),a*(sin(t*37+2)+.6*sin(t*53))
def vign(c,k=.75,h='060A1E'):
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(960,540),1180,[col(h,0),col(h,0),col(h,k)],[0,.45,1.]));c.drawPaint(p)
def glow(c,x,y,r,h,a):c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(float(x),float(y)),float(r),[col(h,a),col(h,0)])))
def beam(c,x,y,ang,L,w,a=.5,h='FFF1B8'):
    c.save();c.translate(float(x),float(y));c.rotate(float(ang));p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(float(L),0)],[col(h,a),col(h,0)]));c.drawPath(poly([(0,-6),(L,-w),(L,w),(0,6)]),p);c.restore()
def mtn(c,n=0.,z=0.):
    """the mountain; n = how dark"""
    a,b=mixc('B9C9E2','1B2550',n),mixc('E8EEF6','33406E',n);sky(c,[(0,a),(420,b)]);m=lambda h,q:mixc(h,q,n)
    peak(c,1180,980,2100,860-z,m('9DB0D2','27335F'),.62,3,.9,m('FFFFFF','6E7FAE'));peak(c,280,1000,1300,430,m('8FA3C8','222D57'),.5,5,1.,m('F4F8FF','5E6F9E'))
def snow_(c,y,n=0.,amp=26,ph=.6):wavy(c,y,mixc(SN,'3A4877',n),amp,.0032,ph)
def flakes(c,t,n=90,v=900,a=.9,y1=1080,seed=8):
    g=np.random.default_rng(seed)
    for i in range(n):z=g.uniform(.4,1.5);x=2050-(g.uniform(0,2200)+t*v*z)%2200;y=(g.uniform(0,1200)+t*150*z)%1200-60;y<y1 and c.drawCircle(x,y,3+4.5*z,pt('FFFFFF',a))
def cave(c,t,lit=.25,storm=1.,open_=0.):
    """cut through the snow: storm above, a small hole below; lit = light inside; open_ = 0..1 hole opened from above"""
    c.drawPaint(pt('18224C'));stars=0;blow(c,t,int(110*storm),'A9BBE6',.8,1800,-20,330);c.drawPath(poly([(-20,1200),(-20,330)]+[(x,330+14*sin(x*.006+1)) for x in range(0,1960,50)]+[(1960,1200)]),pt('41538A'));[c.drawPath(poly(spline([(-20,440+i*120),(700,424+i*120),(1300,452+i*120),(1960,436+i*120)],24),False),ln('4C5F98',9)) for i in range(6)]
    H_=[(470,960),(440,700),(600,520),(930,460),(1270,500),(1440,690),(1420,950),(960,1010)];c.drawPath(smooth(H_,90),pt('27336A'));c.drawPath(poly([(1215,560),(1400,322),(1590,322),(1450,700),(1330,640)]),pt('27336A'));c.drawPath(smooth([(x*.95+48,y*.95+40) for x,y in H_],90),pt(mixc('33427C','8E9FD6',lit)));c.drawPath(poly([(1180,610),(1428,314),(1562,314),(1392,740)]),pt(mixc('33427C','8E9FD6',lit)));glow(c,930,800,520,'FFD98A',.5*lit)
def team(c,t,x0,y0,s,n=4,dx=170,sp=5,day=0,turn=0.):
    for i in range(n):
        x=x0+dx*i;y=y0-22*(i%2);a=5+15*sin(t*1.1+i*1.7)-150*turn
        day or beam(c,x+16*s,y-84*s,a,760,150,.5);dot_man(c,x,y,s,OR,t,0,step=t*sp+i*1.6,h='FFE08A');day or glow(c,x+12*s,y-84*s,40,'FFF1B8',.8)

def hel(c,x,y,S,t,rope=0.,n=1,tilt=0.,fx=1,cols=None):
    """helicopter in the same scale as dot_man S; n people on the rope"""
    k=.95*S
    def L(c):
        c.scale(.6,.6)
        for i in range(n):c.save();c.translate(-26*(n-1)+52*i,0);rider(c);c.restore()
    heli(c,x,y,k,t,tilt=tilt,rope=rope/k if rope>0 else 0,load=L if n else None,fx=fx)
def pers(c,key,t,x,g,s,cols,f=1,w=None,wind=(-10,60),D=16,hat=False,**p):return man_(c,key,t,x,g,s,cols,f=f,w=w,wind=wind,D=D,hatless=not hat,pose=P(**p))
def dk_(c,k,h='060A1E'):k>0 and c.drawPaint(pt(h,k))
def lab(c,L,T,x=780,y=130):
    """labels one after another: (start, text, size, colour)"""
    for i,(a,s_,z,*b) in enumerate(L):
        e=L[i+1][0]-.12 if i+1<len(L) else 1e9
        if s_ and T<e:label(c,s_,x,y,T-a,z,bg=b[0] if b else 'FFFFFF')
GR='9BE08A'
def walkers(c,L,t,s=1.6,sp=7,k=OR,day=1):[dot_man(c,x,y,s,k,t,0,step=t*sp+i*1.7) for i,(x,y) in enumerate(L)]
def paper(c,x,y,w,h,r=0.,bg='FFFDF4'):c.save();c.translate(float(x),float(y));c.rotate(float(r));rr(c,-w/2+8,-h/2+10,w,h,12,pt(NV,.2));rr(c,-w/2,-h/2,w,h,12,pt(bg));c.restore()
def post(c,x,y,L,s=1.):
    """sign on two posts, as high as a person"""
    c.save();c.translate(float(x),float(y));c.scale(s,s);[rect(c,q,-200,20,204,'5B4334') for q in(-110,90)];rr(c,-170,-330,340,160,14,pt('6B4E36'));[text(c,q,0,-262+i*62 if len(L)>1 else -232,52,'F6E9CF') for i,q in enumerate(L)];c.restore()
def radio(c,x,y,s,r=0.):c.save();c.translate(float(x),float(y));c.rotate(r);c.scale(s,s);c.drawLine(12,-40,12,-92,ln(NV,8));rr(c,-22,-44,44,92,9,pt('2B3A5E'));rr(c,-14,-34,28,20,4,pt('9BE08A'));c.restore()
