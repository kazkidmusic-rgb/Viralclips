from kit import *
import s1
sf=skia.Surface(W,H);c=sf.getCanvas();T=[(0,'1F6FD0'),(130,'2F8AE0'),(260,'55AAEE'),(380,'8ECBF6'),(480,'CDEBFB')]
def world(c):
    c.save();c.clipRect(skia.Rect.MakeLTRB(0,-10,W,640));c.drawPaint(pt(T[0][1]));[rect(c,0,y*1.2,W,700,h) for y,h in T[1:]]
    for i,(x,y,s) in enumerate(((300,560,250),(1010,600,150),(1620,570,270),(700,470,120),(1330,440,130))):cloud(c,x,y,s,'FFFFFF',1,i+3)
    x=np.arange(-20,W+21,20.);c.drawPath(poly(np.concatenate([np.stack([x,612-np.maximum(0,40*np.sin(x*.0042+1)+20*np.sin(x*.0111))],1),[[W,642],[0,642]]])),pt('4A6CC0'));c.restore()
world(c);c.save();c.translate(0,1280);c.scale(1,-1);world(c);c.restore();rect(c,0,640,W,H,'1E5FB0',.18)
F=lambda X,Z:(960+X*620/Z,640+330/Z)
for j in range(18):
    for i in range(-20,21):
        r=.42;X0=i*r*1.732+(j%2)*r*.866;Z0=.62+j*r*1.5;c.drawPath(poly([F(X0+r*cos(pi/6+q*pi/3),max(.3,Z0+r*sin(pi/6+q*pi/3))) for q in range(4)],False),ln('FFFFFF',max(.8,9/Z0),min(.85,1.5/Z0)))
rect(c,0,637,W,5,'FFFFFF',.8)
m=Man(640,lambda t:snap(90),flat(850),1.72,pose=P(head=-.16,gaze=(1,-.6),arm=(30,-124),smile=.2),wind=(-120,30)).run(.5);f=m.F[8]
c.save();c.translate(0,1700);c.scale(1,-1);c.saveLayerAlpha(None,190);man.draw(c,f,m);c.restore();c.restore();[c.drawPath(ell(m.wx(f['X']),852,r,r*.13),ln('FFFFFF',6,.7)) for r in(150,235)];man.draw(c,f,m)
logo(c,250,215,.80)
c.save();c.translate(1390,222);c.rotate(-5);f1,f2=font(250),font(300)
for s_,y,ft,h in(('EARTH OR',20,f1,'FFFFFF'),('SPACE?',290,f2,'FFE000')):
    w=ft.measureText(s_);c.drawString(s_,-w/2+10,y+14,ft,ln(NV,62));c.drawString(s_,-w/2,y,ft,ln(NV,54));c.drawString(s_,-w/2,y,ft,pt(h))
c.restore()
import cv2;im=sf.toarray(colorType=skia.kBGRA_8888_ColorType)[:,:,:3];cv2.imwrite('thumb.jpg',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA),[1,93]);cv2.imwrite('t.jpg',np.hstack([cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA),cv2.copyMakeBorder(cv2.resize(im,(320,180),interpolation=cv2.INTER_AREA),0,540,0,0,0)]))
