"""the five emotions: one body, one face, on key times. Usage in a scene: pose=mood('fear',t0) or P(fear=(0.,(t0,.4,1.)),...)"""
from w import *
from kit import P
E={ # face, then posture
'fear':dict(fear=1.,lean=-.10,head=-.05,crouch=.16,gaze=(1,-.4),arm=(50,-84),arm2=(62,-70)),
'sadness':dict(sad=1.,lean=.17,head=.34,crouch=.05,gaze=(.6,1),arm=(20,-6),arm2=(26,-4)),
'relief':dict(relief=1.,lean=-.03,head=-.10,gaze=(1,0),arm=(26,-66),arm2=(18,-4)),
'curiosity':dict(curious=1.,lean=.24,head=.02,gaze=(1,.3),arm=(66,-96),arm2=(22,-10)),
'joy':dict(joy=1.,lean=-.05,head=-.08,gaze=(1,-.2),arm=(82,-164),arm2=(60,-182))}
T=[('fear','ANGST','F06A5A'),('sadness','VERDRIET','7FA8E8'),('relief','OPLUCHTING','9BE08A'),('curiosity','NIEUWSGIERIGHEID','F7C948'),('joy','BLIJDSCHAP','FFB24D')]
COL=dict(jac='3E9BD6',jac2='2D78AD',tro='2E3A5E',hair='7A4A32',skin='F0BFA0',nopack=1)
if __name__=='__main__':
    def png(sf,f):sf.makeImageSnapshot().save(f,skia.kJPEG,92)
    EN=dict(fear='FEAR',sadness='SADNESS',relief='RELIEF',curiosity='CURIOSITY',joy='JOY');A=skia.Surface(1920,920);a=A.getCanvas();a.clear(skia.ColorWHITE)
    for i,(k,nl,h) in enumerate(T):
        sf=skia.Surface(1280,720);c=sf.getCanvas();c.drawPaint(pt(mixc(h,'FFFFFF',.55)))
        c.drawPath(ell(340,655,190,22),pt(mixc(h,'23305E',.25)));man_(c,k+'b',1.,330,655,1.6,COL,hatless=True,pose=P(**E[k]),wind=(-14,60))
        c.save();c.clipPath(ell(910,330,285,285),skia.ClipOp.kIntersect,True);c.drawPaint(pt('FFFFFF'));q=ex_h=None;c.translate(910,330);c.scale(1,1);man_(c,k+'f',1.,-95,1690,5.3,COL,hatless=True,pose=P(**{**E[k],'lean':.0,'crouch':0.,'head':E[k]['head']*.5,'arm':(10,30),'arm2':(12,30)}),wind=(-14,60));c.restore()
        rr(c,640,628,540,70,18,pt('23305E'));text(c,EN[k],910,680,50,'FFFFFF');png(sf,f'out/examples/{k}.jpg')
        m=sf.makeImageSnapshot();x,y=(i%3)*640,(i//3)*360+180;a.drawImageRect(m,skia.Rect.MakeXYWH(x+(320 if i>2 else 0),y,634,356),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    text(a,'FIVE EMOTIONS: FACE AND POSTURE',960,110,70,'23305E');png(A,'out/examples/all-five.jpg')
