"""papers with real, readable words. rows: (text, size, colour) ; None = a little air. A row can be marked: (text,size,colour,mark colour,words to mark)"""
from x import *
del __file__
INK='3A2E2A'
def rows_(c,R,x,y,w,t,step=.16,al='l'):
    """writes the rows from top to bottom; a row never gets wider than w"""
    for i,q in enumerate(R):
        if q is None:y+=26;continue
        s,sz,h=q[0],q[1],(q[2] if len(q)>2 and q[2] else INK);f=font(sz);W_=f.measureText(s);sz=sz*min(1,w/W_);W_=min(W_,w);y+=sz*1.22;e=sm((t-.15-step*i)/.3);x0=x if al=='l' else x-W_/2
        if len(q)>3 and e>0:
            a=q[4] if len(q)>4 else s;f=font(sz);p=f.measureText(s[:s.index(a)]);z=f.measureText(a);m=sm((t-(q[5] if len(q)>5 else 0))/.35);m>0 and rr(c,x0+p-9,y-sz*.9,(z+18)*m,sz*1.18,8,pt(q[3]))
        e>0 and text(c,s,x0,y,sz,h,e,'l')
    return y
def rep(c,x,y,s,t,k,title,R,w=430):
    """the clean report, now with words"""
    if k<=0:return
    c.save();c.translate(float(x),float(y));c.scale(s*k,s*k);c.rotate(-2);rr(c,-252,-328,520,680,16,pt(NV,.2));rr(c,-264,-342,520,680,16,pt('FFFDF6'));rect(c,-264,-300,520,74,'2F6B57');text(c,title,-4,-246,48,'FFFFFF');rows_(c,R,-219,-206,w,t);c.restore()
def parch(c,x,y,s,k,r,R,t=9.,bg='F2DFB4',seal=False,y0=-262,w=372,step=.16):
    """the old sheet, now with words"""
    if k<=0:return
    c.save();c.translate(float(x),float(y));c.scale(s*k,s*k);c.rotate(r);p=smooth([(-230,-300),(0,-312),(232,-296),(224,0),(238,290),(0,306),(-236,296),(-222,0)],70);c.save();c.translate(12,16);c.drawPath(p,pt(NV,.2));c.restore();fill(c,p,bg,12,.16);rows_(c,R,-186,y0,w,t,step)
    if seal:c.drawCircle(150,246,36,pt('B8332F'));c.drawCircle(150,246,23,pt('D9564F'))
    c.restore()
def news(c,x,y,s,title,date,R,t,k,r=0.):
    """a drawn newspaper with words"""
    if k<=0:return
    c.save();c.translate(float(x),float(y));c.scale(s*k,s*k);c.rotate(r);rect(c,-268,-348,560,740,NV,.2);rect(c,-280,-360,560,740,'F3E7CC');text(c,title,0,-278,74,'3A3030');rect(c,-250,-256,500,5,'3A3030');text(c,date,0,-216,34,'6B5C50');rect(c,-250,-202,500,3,'3A3030');rows_(c,R,0,-196,490,t,al='m');c.restore()
RED='FFB3A6'
# words of the Donation of Constantine; Latin from the edition used by Coleman, English is our own translation
LAT=[('“quam Romanam urbem,',44),('et omnes Italiae seu',44),('occidentalium regionum',44),('provincias…”',44),None,('OUR TRANSLATION',30,'8A5A32'),('“the city of Rome and all',40),('the provinces of Italy and',40),('the western regions…”',40)]
def two(t=9.,t1=None):
    """two real words from the text; t1 = when they are marked"""
    m=(lambda w,q:(w,58,None,RED,w,t1+q)) if t1 is not None else (lambda w,q:(w,58))
    return [('Words in the text:',38,'8A5A32'),None,m('“satrapis”',.1),('officials called satraps',38),None,None,m('“Constantinopolitanam”',.6),('the church seat of',38),('Constantinople',38)]
def big(c,x,y,px,py,s,r):
    """what the magnifier sees: the same page, a quarter larger around the same point"""
    c.drawPaint(pt('F2DFB4'));c.save();c.translate(float(x),float(y));c.scale(1.25,1.25);c.translate(float(-x),float(-y));parch(c,px,py,s,1,r,two());c.restore()
LET=[('Dear Anna,',54),None,('The new bridge opened',48),('today. We all walked',48),('across it.',48),None,('Your friend,',48),('Tom',62)]
