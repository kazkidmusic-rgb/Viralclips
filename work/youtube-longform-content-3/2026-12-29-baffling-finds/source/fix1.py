def r(f,L):
    t=open(f).read()
    for a,b in L:
        assert t.count(a)==1,(f,t.count(a),a[:70]);t=t.replace(a,b)
    open(f,'w').write(t)
RD="cl('5A6E8A','3A4050','4A3226','E9B592')"
r('b1.py',[("('CARS',1330,1040,b+.6)","('CARS',1330,1018,b+.6)"),("label(c,'THE TREES',620,1020,u,56)","label(c,'THE TREES',620,1006,u,56)"),
 ("T_(c,'SOME TREES REMEMBER A FIRE',","pp(c,'rs7',t,1790,1014,1.2,cl('E8ECF0','3A4666','4A3226','E9B592'),-1,man=0 if 0 else None,curious=.6,focus=(.3,(d-T+t,.4,.7)),arm=((40,-20),(1.2,.5,(76,-120)),(3.,.5,(50,-50)),(4.6,.5,(78,-116)),(d-T+t+.3,.5,(44,-30)),(d-T+t+1.6,.5,(70,-104)))) if 0 else pp(c,'rs7',t,1790,1014,1.2,cl('E8ECF0','3A4666','4A3226','E9B592'),-1,curious=.6,arm=((40,-20),(1.2,.5,(76,-120)),(3.,.5,(50,-50)),(4.6,.5,(78,-116)),(d-T+t+.3,.5,(44,-30)),(d-T+t+1.6,.5,(70,-104))),head=(0.,(2.2,.5,.07),(3.6,.5,-.03),(5.4,.5,.05)));T_(c,'SOME TREES REMEMBER A FIRE',"),
 ("T<d and rl(c,s='OUR OWN DIAGRAM')","T<d and rl(c,s='OUR OWN DIAGRAM',x=1330)")])
t=open('b1.py').read();a=t.index("pp(c,'rs7',t,1790,1014,1.2,cl('E8ECF0','3A4666','4A3226','E9B592'),-1,man=0");e=t.index(" if 0 else pp(c,'rs7'",a);t=t[:a]+t[e+len(" if 0 else "):];open('b1.py','w').write(t)
r('b2.py',[("POTS=[(560,1000,1.6),(790,1036,1.8),(1030,996,1.6),(1270,1040,1.8),(1510,1004,1.6)]","POTS=[(540,1000,1.6),(745,1036,1.8),(960,996,1.6),(1170,1040,1.8),(1385,1004,1.6)]"),
 ("rl(c,s='DRAWING, NOT TO SCALE')","rl(c,s='DRAWING, NOT TO SCALE',x=1650)"),
 ("label(c,'OUR SUMMARY, NOT THE REAL PAGE',900,1040,9.,40)","pp(c,'rd6',t,1768,1010,1.2,"+RD+",-1,curious=(.6,(b-T+t+.8,.4,.1)),smile=(0.,(b-T+t+.8,.4,.9)),head=(0.,(1.4,.5,.06),(3.,.5,-.04),(b-T+t+1.6,.25,.08),(b-T+t+1.95,.25,-.05),(b-T+t+2.3,.25,.06),(b-T+t+2.7,.4,0.)),arm=((40,-20),(1.,.5,(56,-116)),(b-T+t+.9,.4,(40,-24)),(b-T+t+2.,.4,(80,-90))));label(c,'OUR SUMMARY, NOT THE REAL PAGE',900,1024,9.,40)"),
 ("G(c,900,600,k,-.8);rect(c,-690","G(c,900,590,k*.97,-.8);rect(c,-690")])
r('b3.py',[("T_(c,'THEY KEEP AN EYE ON THE SHIP',T-b,70,bg=YE);rl(c,x=300)","T_(c,'THEY KEEP AN EYE ON THE SHIP',T-b,70,bg=YE);rl(c)"),
 ("label(c,'ACCORDING TO THE MUSEUM THAT TELLS HIS STORY',760,1040,9.,40)","label(c,'ACCORDING TO THE MUSEUM THAT TELLS HIS STORY',760,1024,9.,40)"),("label(c,REC,1700,1040,9.,36)","label(c,REC,1690,1024,9.,36)"),
 ("if k<1:c.drawRect(skia.Rect.MakeXYWH(1040,440,800,500),pt('E5D2A4',1-k)) if 0 else fog(c,t,640,1-k,'E9DDBE')","if k<1:h=lerp(330,0,k);w=sin(t*1.8)*7;c.drawPath(poly([(1078,486),(1764,486),(1770+w,490+h)]+[(1770-i*70+w,490+h+(16 if i%2 else 0)*(1-k)) for i in range(1,10)]+[(1070+w,490+h)]),pt('8E8A6E'));[c.drawLine(q,492,q+w*.8,486+h,ln('7A765C',6)) for q in range(1160,1740,116) if h>20]"),
 ("T_(c,'UNTIL HE HANGS IN THE DARK IN CALIFORNIA',T-b,60,bg=YE);rl(c)","T_(c,'UNTIL HE HANGS IN THE DARK IN CALIFORNIA',T-b,60,bg=YE);rl(c,x=300)"),
 ("rl(c,x=960,y=1040)","rl(c,x=960,y=1024)"),
 ("T_(c,'THE CLUES LEAD TO OKLAHOMA',","pp(c,'i4',t,1806,1016,1.2,INVS[0],-1,focus=.5,arm=((40,-20),(d-T+t,.5,(70,-104)),(d-T+t+2.2,.5,(44,-30)),(e-T+t-.4,.5,(74,-108)),(e-T+t+1.8,.5,(40,-20))),head=(0.,(d-T+t-1.,.5,.07),(d-T+t+1.2,.5,-.04),(e-T+t+.3,.25,.09),(e-T+t+.6,.25,0.)));T_(c,'THE CLUES LEAD TO OKLAHOMA',")])
