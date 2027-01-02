"""Top 10 Flipbook: YouTube profile picture and banner, from the approved logo drawing"""
import skia,numpy as np
from s1 import *
import land,kit
from kit import neon,dragon,rect
from PIL import Image
F=lambda c,q,h,s=10,k=.18,**w:fill(c,q,h,s,k,**w)
rr=lambda x,y,w,h,r:skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r))
def rays(c,x,y,R,n=28,a=.5,h='1C2B60'):
    for i in range(n):q=2*pi*i/n;d=pi/n*.95;c.drawPath(poly([(x,y),(x+R*cos(q-d/2),y+R*sin(q-d/2)),(x+R*cos(q+d/2),y+R*sin(q+d/2))]),pt(h,a))
# ---------------------------------------------------------------- profile picture
def profile(words=True):
    sf=skia.Surface(1024,1024);c=sf.getCanvas();c.drawPaint(pt(NV));rays(c,512,512,900)
    if words:land.logo(c,522,580,1.52)
    else:land.logo(c,398,676,1.9,words=False)
    return sf.makeImageSnapshot()
# ---------------------------------------------------------------- banner
def octopus(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);K='F2667F'
    for i,(a,b,e,f) in enumerate(((-60,120,-150,150),(-34,150,-96,214),(-10,160,-30,236),(16,160,40,236),(40,150,108,210),(62,118,156,140))):
        d=1 if i>2 else -1;p=spline([(a*.7,50),(a,b*.72),(e*.86,f*.86),(e,f),(e+22*d,f-26)],50);c.drawPath(tube(p,np.linspace(44,11,len(p))),pt(K if i%2 else 'E0526E'))
        for j in range(5):q=p[int(len(p)*(.4+.11*j))];c.drawCircle(float(q[0]),float(q[1]),6-j*.7,pt('FFC2C9',.9))
    F(c,smooth([(0,-150),(74,-126),(100,-54),(80,20),(60,74),(0,88),(-60,74),(-80,20),(-100,-54),(-74,-126)],90),K,22,.16)
    for q in((-46,-100,15),(-14,-122,9),(36,-104,12)):c.drawCircle(*q,pt('FF9AA8',.8))
    for d in(-1,1):c.drawCircle(d*36,4,25,pt('FFFFFF'));c.drawCircle(d*36+7,6,13,pt(NV));c.drawCircle(d*36+12,0,4.5,pt('FFFFFF'))
    c.drawPath(poly(spline([(-15,42),(0,52),(15,42)],16),False),ln(NV,6));c.restore()
def fish(c,x,y,s,h,d=1):
    c.save();c.translate(x,y);c.scale(s*d,s);F(c,poly([(-40,0),(-78,-30),(-70,0),(-78,30)]),h,5);F(c,smooth([(-48,0),(-10,-28),(34,-18),(52,0),(34,18),(-10,28)],60),h,8);c.drawCircle(30,-5,6,pt(NV));c.restore()
def animals(c):
    for i,h in enumerate(('0E5C8C','1273A6','178BBF','1C9FD0','2BB3DC','1C9FD0','178BBF','1273A6')):rect(c,-100,i*180,760,184,h)
    for i in range(4):c.drawPath(poly([(-60+i*130,0),(20+i*130,0),(-140+i*130,1440),(-280+i*130,1440)]),pt('FFFFFF',.05))
    octopus(c,122,700,.98);fish(c,60,330,1.,'FFCD40');fish(c,250,250,.7,'FF9A3A',-1);fish(c,170,1080,.9,'FFCD40',-1)
    for i in range(16):c.drawCircle((i*97)%330,1010-((i*171)%900),5+i%4*3,ln('D8F6FF',3,.7))
    for i,(x,h) in enumerate(((-10,'FF7AB8'),(80,'FFCD40'),(180,'FF8A5C'),(280,'B06BE0'))):[c.drawPath(tube([[x,1450],[x+d*30,1330],[x+d*(50+i*4),1210+abs(d)*30]],[24,18,12]),pt(h)) for d in(-1,0,1)]
def nature(c,ox):
    for y,h in((0,'4B4FA8'),(180,'7A5FB0'),(360,'C274AE'),(520,'F79A8E'),(650,'FFC98A'),(760,'FFE2AE')):rect(c,ox-200,y,900,900,h)
    c.drawCircle(ox+165,650,58,pt('FFF3C8'));cloud(c,ox+90,330,86,'FFD9C7');cloud(c,ox+260,470,60,'FFD9C7')
    F(c,poly([(ox-200,860),(ox-40,700),(ox+40,760),(ox+150,640),(ox+260,750),(ox+420,690),(ox+600,860),(ox+600,1000),(ox-200,1000)]),'8A6BB0',16,.14)
    F(c,poly(np.concatenate([spline([(ox-200,900),(ox,872),(ox+200,905),(ox+500,880)],40),[(ox+500,1500),(ox-200,1500)]])),'3F9A5F',14,.16);F(c,poly(np.concatenate([spline([(ox-200,1080),(ox+60,1040),(ox+300,1090),(ox+500,1060)],40),[(ox+500,1500),(ox-200,1500)]])),'2F7F55',14,.16)
    for i in range(12):x=ox-60+i*44;y=1130+(i*71)%240;c.drawCircle(x,y,9,pt(('FFCD40','FF7AB8','FFFFFF')[i%3]));c.drawCircle(x,y,4,pt(NV,.6))
def mystery(c,ox):
    for y,h in((0,'1B1446'),(200,'2A1D63'),(400,'3A2A80'),(560,'4B3A99'),(700,'5E4BB0')):rect(c,ox-300,y,1000,1000,h)
    g=np.random.default_rng(4);[c.drawCircle(ox-100+g.uniform(0,520),g.uniform(20,640),g.uniform(1.6,4.4),pt('FFFFFF',.9)) for _ in range(46)]
    c.drawCircle(ox+168,250,66,pt('FFF1C4'));c.drawCircle(ox+146,234,12,pt('E9D69E'));c.drawCircle(ox+188,274,16,pt('E9D69E'))
    X=ox+128;Y=610;c.drawPath(poly([(X-52,Y+20),(X+52,Y+20),(X+130,930),(X-130,930)]),pt('B8FF9A',.38));c.drawPath(poly([(X-26,Y+20),(X+26,Y+20),(X+70,930),(X-70,930)]),pt('E8FFD8',.4))
    F(c,ell(X,Y-22,52,46),'9FE8F5',10);F(c,ell(X,Y,118,32),'AEB8D8',10);[c.drawCircle(X-80+i*40,Y+6,8,pt(('FFCD40','FF7AB8')[i%2])) for i in range(5)]
    for i,(x,s) in enumerate(((ox-60,1.1),(ox+20,.86),(ox+236,.9),(ox+316,1.15))):
        for j in range(3):F(c,poly([(x,760+j*52-60*s),(x+(40+j*18)*s,850+j*52),(x-(40+j*18)*s,850+j*52)]),'16324A',8,.2)
    rect(c,ox-300,925,1000,600,'122A3E');[c.drawPath(ell(ox-40+(i*83)%420,980+i*46,60,9),pt('1D4056')) for i in range(9)]
def science(c,ox):
    for y,h in((0,'0F6E7E'),(240,'13879A'),(480,'17A0B2'),(720,'13879A'),(960,'0F6E7E'),(1200,'0B5866')):rect(c,ox-300,y,1000,1000,h)
    for i in range(9):rect(c,ox-120+i*70,0,2,1440,'FFFFFF',.10)
    for i in range(21):rect(c,ox-300,i*70,1000,2,'FFFFFF',.10)
    X,Y=ox+135,720
    for a in(0,60,120):c.save();c.translate(X,Y);c.rotate(a+12);c.drawPath(ell(0,0,142,50),ln(NV,18));c.drawPath(ell(0,0,142,50),ln('FFFFFF',9));e=1.1+a*.03;c.drawCircle(142*cos(e),50*sin(e),17,pt(NV));c.drawCircle(142*cos(e),50*sin(e),12,pt('FF7AB8'));c.restore()
    c.drawCircle(X,Y,34,pt(NV));c.drawCircle(X,Y,27,pt('FFCD40'));c.drawCircle(X-9,Y-9,8,pt('FFF1C4'))
    c.save();c.translate(ox+150,280);c.scale(.8,.8);c.rotate(-16);c.drawCircle(0,0,70,pt('FF8A5C'));c.drawPath(ell(0,0,122,26),ln('FFF1C4',10));c.save();c.clipRect(skia.Rect.MakeLTRB(-90,-90,90,-2));c.drawCircle(0,0,70,pt('FF8A5C'));c.restore();c.restore()
    c.save();c.translate(ox+120,1150);F(c,poly([(-26,-120),(26,-120),(26,-30),(92,100),(74,128),(-74,128),(-92,100),(-26,-30)]),'E6FBFF',8,.1);F(c,poly([(-50,20),(50,20),(88,98),(72,122),(-72,122),(-88,98)]),'FF7AB8',8);c.drawPath(tube([[-38,-122],[38,-122]],9),pt(NV));[c.drawCircle(*q,pt('FFFFFF',.9)) for q in((-20,60,10),(24,84,14),(10,40,6))];c.restore()
def note(c,x,y,r,s,h,icon):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.drawPath(rr(-104,-124,220,268,18),pt('0A1130',.45));F(c,rr(-110,-134,220,268,18),h,10,.10);k=NV
    if icon=='paw':c.drawPath(ell(0,34,46,38),pt(k));[c.drawPath(ell(a,b,17,23,0),pt(k)) for a,b in((-52,-14),(-20,-44),(20,-44),(52,-14))]
    if icon=='leaf':c.drawPath(smooth([(0,-84),(56,-26),(44,46),(0,76),(-44,46),(-56,-26)],60),pt('3F9A5F'));c.drawPath(tube([[0,-60],[0,104]],5),pt(k));[c.drawPath(tube([[0,q+22],[d*32,q]],3.4),pt(k)) for q in(-30,4,38) for d in(-1,1)]
    if icon=='q':text(c,'?',0,78,220,k)
    if icon=='bolt':c.drawPath(poly([(18,-92),(-54,16),(-6,16),(-20,94),(56,-20),(8,-20)]),pt(k))
    c.restore()
def banner():
    BW,BH=2560,1440;sf=skia.Surface(BW,BH);c=sf.getCanvas();c.drawPaint(pt(NV));rays(c,1280,720,1700,36,.6)
    # pages that fly around the middle: only visible on a television
    for q in((780,220,-14,1.,'FFFFFF','paw'),(1120,150,8,.8,CY,'bolt'),(1470,235,-6,.95,YE,'leaf'),(1800,170,13,.9,'FFFFFF','q'),(760,1215,10,.9,YE,'q'),(1100,1290,-9,.85,'FFFFFF','leaf'),(1450,1205,7,.95,CY,'paw'),(1790,1280,-12,.9,'FFFFFF','bolt')):note(c,*q)
    # four pages with worlds
    sl=70;edge=lambda x:[(x+sl,-10),(x-sl,1450)]
    def page(a,b,fn,ed):
        p=poly([(a+sl,-10),(b+sl,-10),(b-sl,1450),(a-sl,1450)]);c.save();c.clipPath(p,True);fn(c);c.restore()
        for x in ed:c.drawPath(poly(edge(x),False),ln(NV,30));c.drawPath(poly(edge(x),False),ln('FFFFFF',14))
    page(-140,222,animals,());page(222,468,lambda c:nature(c,186),(222,468));page(2092,2336,lambda c:mystery(c,2090),());page(2336,2700,lambda c:science(c,2316),(2092,2336))
    m=Man(0,lambda t:snap(0),lambda x:2300.,3.,1,pose=lambda t:dict(arm=(50,-168),smile=1.),wind=(-60,40)).run(1.)
    ex=skia.Image.open('brand/explorer.png');h=404;w=h*ex.width()/ex.height();c.drawPath(ell(350,932,82,9),pt('14204A',.3));c.drawImageRect(ex,skia.Rect.MakeXYWH(350-w*.56,536,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    # the middle: logo and tagline, inside 1544 x 423
    land.logo(c,822,738,.90)
    def T(s,y,w,h):
        z=100*w/font(100).measureText(s);f=font(z);c.drawString(s,1170,y,f,ln('0A1130',z*.13));c.drawString(s,1170,y,f,pt(h))
    T('REAL THINGS THAT SOUND',628,850,'FFFFFF');T('IMPOSSIBLE',804,850,YE)
    c.drawPath(rr(1170,846,508,68,34),pt(CY));f=font(50);t_='NEW VIDEOS EVERY WEEK';c.drawString(t_,1170+254-f.measureText(t_)/2,898,f,pt(NV))
    return sf
if __name__=='__main__':
    from PIL import ImageDraw
    profile().save('brand/profile-picture.png',skia.kPNG);profile(False).save('brand/profile-picture-simple.png',skia.kPNG)
    banner().makeImageSnapshot().save('brand/banner.png',skia.kPNG);B=Image.open('brand/banner.png').convert('RGB');B.save('brand/banner.png',optimize=True)
    # how YouTube shows it: phone, computer, television
    P=Image.new('RGB',(1600,1500),(244,245,248));d=ImageDraw.Draw(P);from PIL import ImageFont;f=ImageFont.truetype('../fnt/bcs.ttf',34)
    def pic(n,x,y,s):
        p=Image.open(f'brand/{n}.png').convert('RGB').resize((s*2,s*2),1);m=Image.new('L',(s*2,s*2));ImageDraw.Draw(m).ellipse((0,0,s*2-1,s*2-1),fill=255);P.paste(p.resize((s,s),1),(x,y),m.resize((s,s),1))
    d.text((40,24),'Phone',font=f,fill=(20,32,74));q=B.crop((508,508,2052,931)).resize((700,192),1);P.paste(q,(40,74));pic('profile-picture',40,290,98)
    d.text((820,24),'Small profile picture: 98 and 48 pixels',font=f,fill=(20,32,74))
    for i,n in enumerate(('profile-picture','profile-picture-simple')):pic(n,820+i*330,90,98);pic(n,950+i*330,115,48)
    d.text((40,420),'Computer',font=f,fill=(20,32,74));P.paste(B.crop((0,508,2560,931)).resize((1520,251),1),(40,470))
    d.text((40,750),'Television',font=f,fill=(20,32,74));P.paste(B.resize((1200,675),1),(200,800));P.save('brand/preview.png',optimize=True)
