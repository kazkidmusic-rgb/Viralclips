"""puts marks in the S-610 scratch scenes (runs-v1/a/src/b1.py, with its known faults) and makes the good and bad versions. usage: python mk_fixture.py b1.py -> dict of sources"""
def marked(s):
    def r(a,b):
        nonlocal s;assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
    r('from x import *','from x import *\nfrom parts import part,spot\ndef P_giant(c,*a):\n    with part(c,"figure") as c:giant(c,*a)\ndef P_man(c,n,*a,**k):\n    with part(c,"carver") as c:man_(c,n,*a,**k)\ndef P_dot(c,k,*a,**q):\n    with part(c,"visitor:%d"%k) as c:dot_man(c,*a,**q)\ndef P_open(c):\n    with part(c,"opening") as c:c.drawPath(poly([(-330,0),(-330,-150),(-292,-182),(-120,-182),(-120,0)]),pt("2E2230"))\ndef P_bench(c,y=700):\n    with part(c,"bench") as c:rr(c,500,y,1100,40,10,pt("A8703E"));[rect(c,q,y+38,44,850-y,"8A5A32") for q in(540,1040,1516)]')
    r("rr(c,500,700,1100,40,10,pt('A8703E'));[rect(c,q,738,44,150,'8A5A32') for q in(540,1040,1516)];giant(c,1040,650,1.1);man_(c,'cv',t,370","P_bench(c);P_giant(c,1040,650,1.1);P_man(c,'cv',t,370")
    r("c.drawPath(poly([(-330,0),(-330,-150),(-292,-182),(-120,-182),(-120,0)]),pt('2E2230'));c.restore()","P_open(c);c.restore()")
    r("[dot_man(c,x,968,2.3,C_[k],t,0,step=t*5+k*1.3)","[P_dot(c,k,x,968,2.3,C_[k],t,0,step=t*5+k*1.3)")
    r("def hold(c,h1,h2):x,y=float(h1[0])+dx,float(h1[1])+dy;c.drawLine","def hold(c,h1,h2):\n        n=int(dx!=0 or no);x,y=float(h1[0])+dx,float(h1[1])+dy;spot(c,'hand:%d'%n,h1)\n        with part(c,'spade:%d'%n) as c:DRAW".replace('DRAW','c.drawLine'))
    r("def spade(dx,dy):","def spade(dx,dy,no=0):");r("hold=spade(*((0,0),(62,-6))[i])","hold=spade(*((0,0),(62,-6))[i],i)")
    r("for i,x in enumerate((290,1630)):man_(c,'dg%d'%i,","for i,x in enumerate((290,1630)):P_dig(c,i,'dg%d'%i,")
    r("def P_dot(","def P_dig(c,i,n,*a,**k):\n    with part(c,'digger:%d'%i) as c:man_(c,n,*a,**k)\ndef P_dot(")
    r("a=t-.4*i;__import__('readable').news(c,x,","a=t-.4*i;P_news(c,i,x,");r("def P_dot(","def P_news(c,i,*a):\n    with part(c,'paper:%d'%i) as c:__import__('readable').news(c,*a)\ndef P_lab(c,*a):\n    with part(c,'examples') as c:label(c,*a)\ndef P_dot(")
    r("label(c,'DRAWN EXAMPLES',1560,690,t-.6,40)","P_lab(c,'DRAWN EXAMPLES',1560,690,t-.6,40)")
    return s
def versions(s):
    def sub(s,*q):
        for a,b in q:assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
        return s
    M=marked(s);FIG='P_giant(c,1040,650,1.1)';UP=(FIG,'P_giant(c,1040,716,1.1)');CLOTH="rect(c,-331,-152,113,68,'D8C9A8');";HI=(CLOTH,'');HAND=('((0,0),(62,-6))[i]','((0,0),(0,0))[i]');LAB=("'DRAWN EXAMPLES',1560,690","'DRAWN EXAMPLES',1560,985");M0=M;M=sub(M,HAND,LAB);good=sub(M,UP,HI)
    small=lambda s:sub(s,("def show(c,t,T):","def show(c,t,T):\n    c.translate(420,330);c.scale(.6,.6)"),("    if T<b:\n        c.drawPaint","    if T<b:\n        c.translate(300,300);c.scale(.6,.6)\n        c.drawPaint"))
    return dict(
        planted=M0,hand_only=sub(good,HAND[::-1]),hand_near=sub(good,(HAND[1],'((0,0),(4,-3))[i]')),label_only=sub(good,LAB[::-1]),label_under=sub(good,LAB[::-1],(";P_lab(c,'DRAWN EXAMPLES',1560,690,t-.6,40)",''),("dots(c,'5E3E4E','6A4858',t)","dots(c,'5E3E4E','6A4858',t);P_lab(c,'DRAWN EXAMPLES',1560,690,t-.6,40)")),good=good,
        door_only=sub(M,UP),bench_only=sub(M,HI),
        raised_bench=sub(M,HI,('P_bench(c);','P_bench(c,667);')),
        small_planted=small(M),small_good=small(good),small_door=small(sub(M,UP)),small_bench=small(sub(M,HI)),
        half_low=sub(M,UP,(CLOTH,"rect(c,-331,-152,113,48,'D8C9A8');")),
        strip=sub(M,UP,(CLOTH,"rect(c,-331,-152,113,8,'D8C9A8');")),
        children=sub(M,UP,('x,968,2.3,C_[k]','x,972,1.3,C_[k]')),
        just_inside=sub(M,HI,(FIG,'P_giant(c,1040,724,1.1)')),just_outside=sub(M,HI,(FIG,'P_giant(c,1040,729,1.1)')),
        small_just_inside=small(sub(M,HI,(FIG,'P_giant(c,1040,724,1.1)'))),small_just_outside=small(sub(M,HI,(FIG,'P_giant(c,1040,729,1.1)'))),
        sinking=sub(M,HI,(FIG,'P_giant(c,1040,716+30*max(0,t),1.1)')),
        both_gone=sub(good,('P_bench(c);'+UP[1],'t<1 and (P_bench(c),'+UP[1]+')')),
        no_tools=sub(good,('hold=spade(','hold=None if t>3 else spade(')),
        label_gone=sub(good,("P_lab(c,'DRAWN","t<3 and P_lab(c,'DRAWN")),
        too_deep=sub(M,HI,(FIG,'P_giant(c,1040,760,1.1)')),
        off_the_end=sub(M,HI,(FIG,'P_giant(c,1800,716,1.1)')),
        lifted=sub(M,HI,(FIG,'P_giant(c,1040,716-90*hump((t-.6)/.8),1.1)')),
        front_crate=sub(good,('P_man(c,\'cv\',t,370',"rect(c,900,640,260,260,'5B4334');P_man(c,'cv',t,370")),
        hidden_fault=sub(sub(M,HI),('P_man(c,\'cv\',t,370',"rect(c,480,640,1140,130,'5B4334');P_man(c,'cv',t,370")),
        other_depth=sub(good,('x,968,2.3,C_[k]','x,860,2.3,C_[k]')),
        no_mark=sub(good,('P_bench(c);',"rr(c,500,700,1100,40,10,pt('A8703E'));")))
