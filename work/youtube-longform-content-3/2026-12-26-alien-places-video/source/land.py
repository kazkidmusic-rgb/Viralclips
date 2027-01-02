from man import *
import man
YE='FFCD40';NV='14204A';CY='35E0F2'
def sky(c,T,n=None):
    """flat bands of sky, T = colours from top to horizon as (y, colour)"""
    c.drawPaint(pt(T[0][1]))
    for i,(y,h) in enumerate(T[1:]):
        x=np.arange(-40,W+81,40.);Y=y+10*np.sin(x*.0035+i*1.9);c.drawPath(poly(np.concatenate([np.stack([x,Y],1),[[W+80,H+500],[-40,H+500]]])),pt(h))
def cloud(c,x,y,s,h='FFFFFF',a=1.,seed=0):
    g=np.random.default_rng(seed);n=6;q=skia.Path()
    for i in range(n):u=(i+.5)/n;r=s*(.16+.24*sin(pi*u))*g.uniform(.85,1.15);q.addCircle(x+(u-.5)*s*1.9,y-r*.75,r)
    q.addRoundRect(skia.Rect.MakeXYWH(x-s*1.05,y-s*.22,s*2.1,s*.22),s*.11,s*.11);c.save();c.clipRect(skia.Rect.MakeLTRB(x-s*2,y-s*3,x+s*2,y));fill(c,q,h,s*.07,.10,a,light=np.array([-.3,-1.]));c.restore()
def clouds(c,t,sp=14,y0=150,h='FFFFFF',a=1.,n=5,seed=2,cam=0,s0=150):
    g=np.random.default_rng(seed)
    for i in range(n):s=s0*g.uniform(.6,1.4);x=(g.uniform(0,2600)+t*sp*g.uniform(.7,1.3)-cam*.06)%2600-340;cloud(c,x,y0+g.uniform(0,260),s,h,a,i+seed)
def prof(X,amp,ph,fr):return amp*np.sin(X*fr+ph)+amp*.42*np.sin(X*fr*2.7+ph*2)+amp*.10*np.sin(X*fr*8+ph)
def band_hill(c,cam,par,yb,h,amp,ph,fr=.0022,bands=(),shade=0):
    """hill with sediment stripes that follow the same level everywhere (layers lie flat)"""
    x=np.arange(-40,W+81,20.);X=x+cam[0]*par;y=yb-cam[1]*par+prof(X,amp,ph,fr);P=poly(np.concatenate([np.stack([x,y],1),[[W+80,H+900],[-40,H+900]]]))
    def ex(c):
        for dy,th,k in bands:Y=yb-cam[1]*par+dy+5*np.sin(X*.006+dy);c.drawPath(poly(np.concatenate([np.stack([x,Y],1),np.stack([x,Y+th],1)[::-1]])),pt(k))
    fill(c,P,h,shade,.14,light=np.array([-.4,-1.]),extra=ex)
def stem(w,h,seed,e=1.):
    """half widths of a pillar from top (0) to foot (1): soft layers are worn away, e = how far"""
    g=np.random.default_rng(seed);u=np.linspace(0,1,26);wob=np.interp(u,np.linspace(0,1,9),g.uniform(-.10,.10,9))
    worn=.27+.10*np.sin(u*9+seed)+wob+.62*np.clip((u-.55)/.45,0,1)**2.2+.25*np.clip(.08-u,0,.08)/.08;return u,w*(1*(1-e)+worn*e)
def hoodoo(c,x,y,h,w,seed=1,e=1.,cap='8A5A44',cols=('E8D9BC','CDB79C','E8D9BC','B7A29B','DCC9A8'),glow=0,ck=1.,shade=14):
    """hard cap on a soft column; (x,y) = foot"""
    u,r=stem(w*.5,h,seed,e);g=np.random.default_rng(seed+50);yy=y-h+u*h;L=np.stack([x-r,yy],1);R=np.stack([x+r*np.interp(u,[0,.5,1],[1,.93,1.06]),yy],1);P=smooth(np.concatenate([L,R[::-1]]),160)
    cw=w*.5*lerp(1.0,1.18,e);ch=min(h*.17,w*.42);K=smooth([(x-cw,y-h+2),(x-cw*.96,y-h-ch*.55),(x-cw*.55,y-h-ch*.98),(x+cw*.1,y-h-ch*1.08),(x+cw*.66,y-h-ch*.9),(x+cw*1.02,y-h-ch*.4),(x+cw*.93,y-h+ch*.12),(x+cw*.3,y-h+ch*.2),(x-cw*.4,y-h+ch*.16)],80)
    if glow>0:
        for q in(P,K):
            for wd,a in((46,.10),(28,.18),(13,.5),(5,1)):c.drawPath(q,ln(CY if a<1 else 'D9FCFF',wd,a*glow))
    def ex(c):
        n=len(cols)
        for i in range(n*2):Y=y-h+(i/(n*2))*h;c.drawPath(poly([(x-w*2,Y+6*sin(i*2.)),(x+w*2,Y+6*sin(i*3.+1)),(x+w*2,Y+h/(n*2)+8*sin(i*3.+2)),(x-w*2,Y+h/(n*2)+8*sin(i*2.+1))]),pt(cols[i%n]))
        q=skia.Path(P);sh=skia.Path();sh.addPoly([skia.Point(float(a),float(b)) for a,b in np.concatenate([np.stack([x+r*.30,yy],1),np.stack([x+r*3,yy],1)[::-1]])],True);c.drawPath(sh,pt('5B4A6E',.24));c.drawRect(skia.Rect.MakeXYWH(x-w*2,y-h,w*4,ch*.55),pt('5B4A6E',.30*e))
    fill(c,P,cols[0],0,0,extra=ex)
    if ck>0:fill(c,K,cap,ch*.22,.25,extra=lambda c:c.drawPath(poly([(x-cw*1.2,y-h-ch*.35),(x+cw*1.2,y-h-ch*.42),(x+cw*1.2,y-h-ch*.3),(x-cw*1.2,y-h-ch*.24)]),pt(dk(cap,.16))))
def sh(c,x,y,w,a=.22):c.drawPath(ell(x,y,w,w*.09),pt('4A3B66',a))
def dust(c,m,t,D,ground,h='E6D3B1'):
    """little puffs where a boot lands"""
    for k in(0,1):
        X=m.d(t);n=math.floor(X/LC+k/2)
        for j in(n,n-1):
            Xs=(j-k/2)*LC;lo,hi=0.,t
            if m.d(0)>=Xs or Xs>X:continue
            for _ in range(18):
                q=(lo+hi)/2
                if m.d(q)<Xs:lo=q
                else:hi=q
            a=t-hi
            if a<.5:
                x=m.wx(Xs+BE*LC/2);y=ground(x)
                for i in range(4):c.drawCircle(x+m.flip*m.s*(-14-i*10-a*50),y-m.s*(4+a*34*(i%2+.5)),m.s*(5+10*a*(1+i%2)),pt(lt(h,.35),.8*(1-a/.5)))
BIS=dict(sky=[(0,'8FCFE6'),(170,'A9DBE8'),(330,'C5E6E6'),(470,'E2ECDD'),(590,'F6E9CF')],g='E3CFAC',far='B9AFC0',mid='CDBBAA',near='DDCBAA')
def lerpsky(a,b,k):return [(p[0],mixc(p[1],q[1],k)) for p,q in zip(a,b)]
GOLD=[(0,'7FA6D6'),(170,'B4B2D0'),(330,'F0BFA6'),(470,'FFD08A'),(590,'FFE7AE')]
RED=[(0,'E8865A'),(170,'F09A62'),(330,'F7B074'),(470,'FBC88C'),(590,'FDDCA6')]
def bisti(c,cam,t,k=0,S=None,gy=880,cl=True,tone=0.):
    """pale banded badlands. tone 0..1 turns the ground red"""
    m=lambda h,q='C2502F':mixc(h,q,tone);sky(c,S or BIS['sky'])
    if cl:clouds(c,t,cam=cam[0])
    band_hill(c,cam,.10,640,m('B8B4C8','B5573F'),46,1.,.0016)
    band_hill(c,cam,.22,720,m('CFC0B6','C9603C'),62,2.4,.0021,[(q,16,m(h,'A8452B')) for q,h in((-60,'A79CA8'),(-18,'E6DAC4'),(22,'A79CA8'),(70,'BCA9A2'))])
    band_hill(c,cam,.42,810,m('E0D0B2','DB6F41'),70,.4,.0026,[(q,h_,m(h,'B84E2E')) for q,h_,h in((-74,18,'B9A6A0'),(-30,26,'F0E4CC'),(12,16,'9C8F9B'),(56,20,'CBB59A'))],shade=10)
def ground(c,cam,g,h='E3CFAC',t=0,seed=3,peb=True):
    x=np.arange(-40,W+81,16.);X=x+cam[0];y=np.array([g(q) for q in X])-cam[1];P=poly(np.concatenate([np.stack([x,y],1),[[W+80,H+1500],[-40,H+1500]]]));fill(c,P,h,0,0,extra=lambda c:[c.drawPath(poly(np.concatenate([np.stack([x,y+d+6*np.sin(X*.004+d)],1),np.stack([x,y+d+w_+6*np.sin(X*.004+d)],1)[::-1]])),pt(k)) for d,w_,k in((0,9,lt(h,.35)),(64,22,dk(h,.05)),(140,400,dk(h,.09)))])
    if peb:
        r=np.random.default_rng(seed)
        for i in range(40):
            X0=r.uniform(-600,5200);d=r.uniform(16,170);s=r.uniform(4,15);xx=X0-cam[0]
            if -30<xx<W+30:fill(c,ell(xx,g(X0)-cam[1]+d,s*1.4,s),mixc(h,'8A7A86',.45),s*.4,.25)
def label(c,s,x,y,t,sz=64,h=NV,bg='FFFFFF',tail=None):
    k=back(t/.3)
    if k<=0:return
    w=font(sz).measureText(s);c.save();c.translate(x,y);c.scale(k,k)
    if tail:c.drawPath(tube([[0,0],list(tail)],5),pt(bg));c.drawCircle(*tail,11,pt(bg))
    r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2-26,-sz*.62,w+52,sz*1.24),sz*.62,sz*.62);c.drawRRect(r,pt(bg));text(c,s,0,sz*.35,sz,h);c.restore()
def logo(c,x,y,s,t=9,a=1.,words=True):
    """TOP 1(0 with a play button) FLIPBOOK over turning pages; s=1 is about 560 px wide"""
    c.save();c.translate(x,y);c.scale(s,s)
    if a<1:c.saveLayerAlpha(None,int(255*a))
    for i,(an,h) in enumerate(((62,'35E0F2'),(40,'FFFFFF'),(20,'FFCD40'),(0,'FFFFFF'))):
        e=back((t-.12*i)/.5);an=an*e;q=smooth([(0,0),(30,-60),(150,-150),(170,-140),(168,-20),(120,24),(40,30)],60);c.save();c.translate(60,-10);c.rotate(-an+8);c.drawPath(q,ln(NV,16));fill(c,q,h,6,.15);c.restore()
    text(c,'1',-104,64,250,NV);
    def dig(o,h1):
        text(c,'1',-70,58,260,h1);p=skia.Path();p.setFillType(skia.PathFillType.kEvenOdd);return p
    for w_ in(34,):
        f=font(260);pp=f.getPath(f.textToGlyphs('1')[0]);pp.offset(-118,60);c.drawPath(pp,ln(NV,w_));ov=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-36,-128,150,190),75,75);c.drawRRect(ov,ln(NV,w_));c.drawPath(pp,pt(YE));c.drawRRect(ov,pt(YE));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0,-92,78,118),39,39),pt(NV));c.drawPath(smooth([(24,-62),(26,-64),(64,-35),(64,-31),(26,-2),(24,-4)],40),pt('FFFFFF'))
    if words:
        f=font(120);
        for s_,xx,yy,h in(('TOP',-265,36,'FFFFFF'),('FLIPBOOK',-265,150,CY)):c.drawString(s_,xx,yy,f,ln(NV,30));c.drawString(s_,xx,yy,f,pt(h))
    if a<1:c.restore()
    c.restore()
def bug(c,a=1.):logo(c,1752,92,.36,a=.92*a)
def pageturn(c,im,u):
    """the old picture is a sheet of paper that turns over to the left around its left edge"""
    th=pi*(u*u*(3-2*u));x=W*cos(th);p=.20*sin(th);z=1+p;Y0,Y1=H/2-H/2*z,H/2+H/2*z
    k=.45*sin(th);xs=max(0.,x);c.drawRect(skia.Rect.MakeLTRB(0,0,W,H),pt('0B1230',.35*(1-u)))
    M=skia.Matrix();ok=M.setPolyToPoly([skia.Point(0,0),skia.Point(W,0),skia.Point(W,H),skia.Point(0,H)],[skia.Point(0,0),skia.Point(x,Y0),skia.Point(x,Y1),skia.Point(0,H)])
    if abs(x)<6:c.drawRect(skia.Rect.MakeLTRB(-4,Y0,4,Y1),pt('FFFFFF'));return
    c.save();c.concat(M)
    if x>0:c.drawImage(im,0,0);c.drawRect(skia.Rect.MakeWH(W,H),pt('0B1230',k*.6))
    else:
        c.drawRect(skia.Rect.MakeWH(W,H),pt('FFF8E8'));c.drawRect(skia.Rect.MakeWH(W,H),pt('0B1230',k*.35))
    c.restore()
