"""papers with real, readable words. rows: (text, size, colour) ; None = a little air. A row can be marked: (text,size,colour,mark colour,words to mark)"""
from pat import *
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
# the claim and what was wrong with it: words of the Donation of Constantine in English
DON=[('“…together with all our',46),('satraps, and the whole',46),('senate…”',46),None,('“…Antioch, Alexandria,',46),('Constantinople, and',46),('Jerusalem…”',46)]
def don(t1=None,t2=None):
    """the same text with the two later words marked; t1/t2 = when the mark is drawn"""
    R=list(DON)
    if t1 is not None:R[1]=(DON[1][0],46,None,RED,'satraps',t1)
    if t2 is not None:R[5]=(DON[5][0],46,None,RED,'Constantinople',t2)
    return R
LET=[('Dear Anna,',54),None,('The new bridge opened',48),('today. We all walked',48),('across it.',48),None,('Your friend,',48),('Tom',62)]
def paperp(c,x,y,s,t=9.,k=1.,r=0.,title='PATENT',fn=None,R=()):
    """a patent paper with a drawing of our own and words that can be read"""
    if k<=0:return
    G(c,x,y,s*k,r);rect(c,-240,-326,500,680,NV,.2);rect(c,-250,-340,500,680,'FFFDF4');text(c,title,0,-262,66,NV);rect(c,-200,-238,400,6,NV);rr(c,-200,-214,400,250,10,ln('A9B4CC',5))
    if fn:c.save();c.translate(0,-90);fn(c);c.restore()
    rows_(c,[(q,40,'46507A') for q in R],-200,48,400,t);c.restore()
