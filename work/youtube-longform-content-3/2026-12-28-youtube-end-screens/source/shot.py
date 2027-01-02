import skia,ending
from land import *
def fr(t,p,g=False):
    s=skia.Surface(1920,1080);c=s.getCanvas();ending.draw(c,t)
    if g:
        a,b,x,y=ending.AREA;L=ln('FFFFFF',4);c.drawRect(skia.Rect.MakeLTRB(a,b,x,y),L)
        for i in(0,1):
            q=ending.BX[i];c.drawRect(skia.Rect.MakeLTRB(q-310,ending.BY-174.5,q+310,ending.BY+174.5),pt('4C9A66',.85));text(c,'VIDEO',q,ending.BY+20,60,'FFFFFF')
        c.drawCircle(ending.CIX,ending.CIY,148,pt('4C9A66',.9));text(c,'SUBSCRIBE',ending.CIX,ending.CIY-2,50,'FFFFFF');text(c,'ELEMENT',ending.CIX,ending.CIY+46,50,'FFFFFF')
        text(c,'SIMULATED OVERLAY: MEASURED AREA FOR YOUTUBE’S OWN ELEMENTS',960,985,40,'FFFFFF')
    s.makeImageSnapshot().save(p,skia.kPNG)
fr(11.,'new.png');fr(11.,'new-buttons.png',True);fr(4.1,'t1.png');fr(4.6,'t2.png')
import os,subprocess
os.makedirs('fr',exist_ok=True)
for i in range(280):fr(i/24,f'fr/{i:03}.png')
