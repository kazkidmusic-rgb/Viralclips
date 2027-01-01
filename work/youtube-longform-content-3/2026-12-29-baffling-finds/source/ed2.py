import re,json
def sub(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:70]);s=s.replace(a,b)
    open(f,'w').write(s)
NS="s='SIMPLIFIED ILLUSTRATION · NOT THE REAL SHAPE'"
def line(f,name,new):
    s=open(f).read();i=s.index(f'def {name}(c,t,T):');j=s.find('\n@shot',i);k=s.find('\n# ====',i);j=min(x for x in(j,k,len(s)) if x>0);open(f,'w').write(s[:i]+new.strip('\n')+s[j:])
# ---- helpers
sub('h17.py',[("def anemone(c,x,y,s,t,k=1.,dotted=False):",'''def wideview(c,t,X,Y=430,ang=14,o=True):
    """the whole robot (3.2 m = 450 px) and the rock. The thing of 10 cm is 14 px here"""
    deep(c,t);fill(c,smooth([(1060,930),(1100,840),(1190,770),(1310,742),(1420,752),(1530,810),(1590,880),(1620,930)],80),'2A3A54',30,.3);[c.drawPath(poly(spline(q,10),False),ln('1E2C44',7)) for q in([(1160,820),(1200,850),(1190,890)],[(1450,790),(1480,840),(1470,890)])]
    c.drawCircle(1330,720,120,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(1330,720),120,[col('FFF3C8',.34),col('FFF3C8',0)])));orbrock(c,1330,748,.074,t,o);rov(c,X,Y,1.5,t,ang=ang)
def sampler(c,ox,oy,off,l,t,name='orb'):
    """a see-through suction hose. off = distance still to go, l = how far the thing is inside (0..1)"""
    G(c,ox,oy,1.,-120);x0=78+off;rect(c,x0,-122,1700,244,'BFD8E4',.20);[c.drawCircle(x0+90+((i*170-t*420*(1 if l>0 else 0))%1500),-60+(i*53)%120,4,pt('DCEAF2',.5)) for i in range(9)]
    with part(c,name) as q:orb(q,l*900,0,.95,120,t,loose=l>.02)
    rect(c,x0,-122,1700,244,'DCEFF6',.16);[c.drawLine(x0,y,x0+1700,y,ln('9DB6C6',10)) for y in(-122,122)];[c.drawLine(x0+150+i*150,-122,x0+150+i*150,122,ln('9DB6C6',5,.55)) for i in range(10)];rr(c,x0-6,-136,40,272,14,pt('5E7488',.55));spot(c,'grip',np.array((x0,0.)));c.restore()
def anemone(c,x,y,s,t,k=1.,dotted=False):'''),
 ("text(c,'LIVE PICTURE',610,246,34,'FFFFFF',.9,'l');c.drawCircle(820,234,8","text(c,'LIVE CLOSE-UP',610,246,34,'FFFFFF',.9,'l');c.drawCircle(840,234,8")])
# ---- b1
line('b1.py','rov0','''def rov0(c,t,T):
    b=wd(0,'and its camera')-.1;B=b-T+t;wideview(c,t,lerp(-260,560,sm(t/max(1.,B))),430,lerp(40,21,sm((T-b+.6)/1.2)));T_(c,'THE SEA FLOOR NEAR ALASKA',t+1 if T<b else -1,76);T_(c,'THE CAMERA STOPS AT A ROCK',T-b,76,bg=YE);rl(c)''')
line('b1.py','wait0','''def wait0(c,t,T):
    lab(c,t);
    with part(c,'tab') as q:table(q,500,1160,800,1070,'A9B9C4')
    with part(c,'tank') as q:q is not c and rect(q,770,620,120,166,'FFFFFF')
    G(c,830,786,1.);rr(c,-60,-160,120,160,14,pt('DFF1F4',.6));rect(c,-60,-120,120,120,'BFE0E6',.55);orb(c,0,-15,.15);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-60,-160,120,160),14,14),ln('8FB0BA',6));rr(c,-68,-180,136,24,8,pt('5E7A88'));c.restore()
    lens(c,1400,620,170,lambda c:(c.drawPaint(pt('D3EAEE')),orb(c,1400,640,1.25,2*sin(t*.8),t)),back((t-.3)/.4));label(c,'ENLARGED',1400,850,t-.5,46)
    for i,y in enumerate((2023,2024,2025,2026)):
        k=sm((t-.4-.75*i)/.35)
        if k>0:G(c,700+i*290,290,k);rr(c,-120,-84,240,168,18,pt('FFFFFF'));rect(c,-120,-84,240,40,RD);text(c,str(y),0,46,92,NV if y<2026 else 'C2382E');c.restore();i<3 and arrow(c,(828+i*290,290),(862+i*290,290),NV,sm((t-.9-.75*i)/.3),10)
    pp(c,'wt1',t,250,1030,1.36,SCI[1],1,focus=.6,arm=((50,-40),(1.4,.6,(66,-140)),(3.6,.5,(50,-50))),head=(0.,(1.5,.5,-.06)));T_(c,'MORE THAN TWO AND A HALF YEARS',t-.15,70);rl(c)''')
LE="label(c,'ENLARGED CAMERA VIEW',330,1010,9.,38)"
sub('b1.py',[
 ("T_(c,'SOMETHING GOLDEN',t-.15,92,bg=YE);rl(c)","T_(c,'SOMETHING GOLDEN',t-.15,92,bg=YE);rl(c);"+LE),
 ("T_(c,'NUMBER 10: A TELEPHONE',t-.15,80,bg=YE);IL(c)","T_(c,'NUMBER 10: A TELEPHONE',t-.15,80,bg=YE);label(c,'SIMPLIFIED ILLUSTRATION · NOT THE REAL SHAPE',1310,1000,9.,50)"),
 ("IL(c,s='ILLUSTRATION · NOT THE REAL SHAPE',x=1540)","label(c,'SIMPLIFIED ILLUSTRATION · NOT THE REAL SHAPE',1310,1000,9.,50)"),
 ("phone(c,1330,930,.62,-16,t)","phone(c,1330,930,.30,-16,t)"),
 ("phone(c,1130,960,.62,-12,t);phone(c,1300,1010,.62,14,t);phone(c,860,1000,.62,5,t,False)","phone(c,1130,930,.28,-12,t);phone(c,1230,950,.28,14,t);phone(c,1010,945,.28,5,t,False);phone(c,1090,965,.28,-24,t,False);phone(c,930,925,.28,9,t)"),
 ("label(c,'HIS MEMORY · EARLY 1980s',815,205,9.,38);rl(c)","label(c,'HIS MEMORY · EARLY 1980s',815,205,9.,38);rl(c) if u<0 else label(c,'SIMPLIFIED ILLUSTRATION · NOT THE REAL SHAPE',1310,1022,9.,50)"),
 ("T_(c,'THE BEST CLUE: ONE MEMORY',t-.15,74);rl(c)","T_(c,'THE BEST CLUE: ONE MEMORY',t-.15,74);label(c,'SIMPLIFIED ILLUSTRATION · NOT THE REAL SHAPE',1310,1000,9.,50)"),
 ("tooth(c,1130,770,.16);","tooth(c,1000,789,.028);lens(c,960,490,150,lambda c:(c.drawPaint(pt('5A6B86')),tooth(c,960,490,.36,3*sin(t*.8))),back((t-.3)/.4));label(c,'ENLARGED',960,700,t-.5,46);"),
 ("k>.3 and tooth(c,x+160,y-26,.14*k,-6)","k>.3 and (tooth(c,x+160,y-16,.03*k,-6),lens(c,1580,470,150,lambda c:(c.drawPaint(pt('8A6A48')),tooth(c,1580,470,.36,3*sin(t*.8))),back((k-.3)/.6)),label(c,'ENLARGED',1580,680,(k-.5)/.5,46))"),
 ("label(c,'CLEAN POT',0,-190,9.,42);c.restore()","c.restore()"),
 ("c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-210,-300,420,320),40,40),ln('A9C4D0',9));c.drawPath(ell(0,-300,214,40),ln('A9C4D0',10));",""),
 ("    gbig(c,x,y-10,1.35);TT(c,t,T,b+.4,'CLEAN GLOVES'","    G(c,1290,900,1.);rr(c,-210,-300,420,320,40,pt('E6F2F6',.28));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-210,-300,420,320),40,40),ln('A9C4D0',9));c.drawPath(ell(0,-300,214,40),ln('A9C4D0',10));c.restore();label(c,'SEE-THROUGH POT',1290,985,9.,42)\n    gbig(c,x,y-10,1.35);TT(c,t,T,b+.4,'CLEAN GLOVES'")])
s=open('b1.py').read();s=s.replace("label(c,'ENLARGED',300,1010,9.,38);rl(c)\n@shot(v(27)","label(c,'ENLARGED',300,1010,9.,38);rl(c,1710,1022)\n@shot(v(27)");i=s.index("        q=T-a;strata(c,t,hl=4");j=s.index("@shot(v(21)-.2)",i)
s=s[:i]+'''        q=T-a;strata(c,t,hl=4,k=sm((q-.5)/.5));rect(c,-20,985,1960,200,'B89468');fill(c,smooth([(600,706),(628,682),(668,690),(684,716),(656,738),(618,734)],30),'8A6444',5,.3)
        pp(c,'cl3',q,-180,1010,1.34,GEOL,1,w=(0,484.5,.5,3.6),focus=.6,arm=((40,-20),(3.5,.45,(84,-120)),(4.1,.2,(92,-70)),(4.5,.35,(84,-120)),(5.0,.2,(92,-70)),(5.5,.35,(84,-120)),(6.,.2,(92,-70))),hold=lambda c,h1,h2:(c.save(),c.translate(float(h1[0]),float(h1[1])),c.rotate(20),c.drawLine(-16,16,16,-34,ln('8A5E3C',8)),rr(c,-4,-46,46,16,3,pt('6A7486')),c.restore()))
        if T<b:arrow(c,(1000,470),(1130,690),YE,sm((q-.7)/.5),16);T_(c,'A LAYER OF ROCK IN CALIFORNIA',q,68)
        else:lens(c,1420,480,170,lambda c:(c.drawPaint(pt('E0C48E')),tooth(c,1420,480,.42,3*sin(t*.8))),back((T-b-.3)/.4));label(c,'THE TOOTH, ENLARGED',1420,712,T-b-.5,46);T_(c,'COLLECTED IN 1965',T-b,84,bg=YE)
    rl(c,960,1022) if T<a else label(c,'ILLUSTRATION · EXACT SPOT NOT SHOWN',1480,1022,9.,42)
'''+s[j:];open('b1.py','w').write(s)
line('b1.py','sig8','''def sig8(c,t,T):
    c.drawPaint(pt('DCE9EE'));[rect(c,i*160,-10,80,1100,'E4EFF3') for i in range(12)];k1,k2,k=back((t-.2)/.4),back((t-.9)/.4),back((t-1.7)/.35)
    if k1>0:G(c,520,520+12*sin(t*1.5),k1);drop(c,0,0,170,'5E88A8');c.restore()
    if k2>0:G(c,1400,520+12*sin(t*1.5+.9),k2);drop(c,0,0,170,'5E9AC8');c.restore()
    if k>0:G(c,960,520,k);[c.drawPath(poly([(x,y+16*sin(x*.045+t*1.5)) for x in range(-100,101,8)],False),ln(NV,26)) for y in(-36,36)];c.restore()
    label(c,'WATER IN THE STONE',520,800,t-.3,56);label(c,'WATER ON EARTH',1400,800,t-1.,56);chip(c,'SIMILAR, NOT IDENTICAL',960,900,(t-1.9)/.3,64,YE);T_(c,'A CLOSE CHEMICAL SIGNATURE',t-.15,72);SC(c,s='IDEA ONLY · NO MEASUREMENTS',x=400)''')
# ---- b2
sub('b2.py',[("'MADE WITH A CODEBOOK'","'PROBABLY A CODEBOOK'"),("T_ if 0 else 0","")][:1])
# ---- b3
sub('b3.py',[
 ("text(c,f'{n:,}',960,420,220,YE) if T<b else None","(G(c,960,350,max(.01,back((t-.2)/.35))),text(c,'1,400+',0,70,220,YE),c.restore()) if T<b and t>.2 else None"),
 ("T_(c,'BACK TO THAT ROCK',t-.15,88);rl(c)","T_(c,'BACK TO THAT ROCK',t-.15,88);rl(c);"+LE),
 ("T_(c,'WHAT COULD IT BE?',t-.15,90);SC(c)","T_(c,'WHAT COULD IT BE?',t-.15,90);SC(c,s='SCHEMATIC · ENLARGED',x=330)"),
 ("'IT HELD ON TO THE ROCK',84,80);SC(c)","'IT HELD ON TO THE ROCK',84,80);SC(c,s='SCHEMATIC · ENLARGED',x=330)")])
s=open('b3.py').read();i=s.index("        L=b-v(87)+.2;q=sm");j=s.index("    else:c.drawPaint(pt('1E2A4A'));c.drawCircle(960,560,520",i)
s=s[:i]+'''        bedrock_(c,t,1180,.95,False);sampler(c,1161,665,lerp(620,0,sm(t/1.)),sm((t-1.3)/1.3),t);T_(c,'THE ROBOT PICKS IT UP',t-.15,80);label(c,'ENLARGED · SUCTION HOSE, SIMPLIFIED',430,1010,9.,38)
'''+s[j:];open('b3.py','w').write(s)
line('b3.py','behind1','''def behind1(c,t,T):
    b=v(95)-.1
    if T<b:wideview(c,t,lerp(600,430,sm(t/2.4)),430,21,False)
    else:
        bedrock_(c,t,1290,1.,False);p=ln('F6D48A',6);p.setPathEffect(skia.DashPathEffect.Make([5,16],14*t));p.setStrokeCap(skia.Paint.kRound_Cap);G(c,1270,655,.95);c.drawPath(smooth([(-94,34),(-103,-14),(-72,-72),(-8,-94),(58,-80),(100,-22),(92,36),(44,52),(-38,50)],90),p);c.restore();label(c,'ENLARGED CAMERA VIEW',330,1010,9.,38)
    TT(c,t,T,b,'NOT THE CREATURE','WHAT IT LEFT BEHIND',90,90);rl(c)''')
d=json.load(open('scenes.json'));d['pick1'][0].update({'from':1.05,'until':1.5});json.dump(d,open('scenes.json','w'),indent=1)
