exec(open('src/sfx.py').read())
music(542,'dark',.48,-2)
dr(open=.06,ad=.03,letters=.08,men=.15,fire=.2,body=.14,brother=.08,search=.16,some=.12,dna=.06,last=.16)
crickets([span('open',.1),span('search',.1)]);wind([(0,.06),(C['men'],.2),(C['fire'],.25),(C['body'],.2),(C['brother'],.12),(C['search'],.2),(C['dna'],.02),(C['last'],.25),(C['end'],.03),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('ad','letters','dna')];page(C['ad']+.1,.5);scr(C['ad']+1,.5,.2);[page(C['letters']+.5+i*.22,.35) for i in range(8)];scr(at('letters','Come to me')+.1,2.4,.1);fire([(C['letters'],at('letters','Come to me'),.2)])
L_=at('men','He is never');[crunch(C['men']+.2+i*.3,.45) for i in range(9)];[whoosh(L_+i*.18,.5,.3) for i in range(3)];bow(L_+.5,1.8,.014,349,330,4)
fire([span('fire',.75),span('body',.12),(C['some'],at('some','Others'),.3),(C['last'],at('last','Or did'),.4)]);crack(C['fire']+.8,.6);crack(C['fire']+2,.5);thud(at('body','But the head')+.2,1.1,55,8);murmur(at('body','So is it')+.1,1.5,.25)
steps(C['brother']+.1,5,.38,.4,95);thud(at('brother','Dig in')+.1,.8,110,16);[(thud(C['search']+.4+i*.8,.55,110,18),crunch(C['search']+.55+i*.8,.6)) for i in range(5)];swell(at('search','Then they'),1.8,.06)
def train(a1,b1,g=.26):
    while a1<b1:[thud(a1+xx,g,150,30) for xx in(0,.16)];a1+=.62
O=at('some','Others');train(O+.2,C['dna']-.2);tone(O+.3,1.1,.03,620,590,3);[bubbles([span('dna',.15)])];thud(at('dna','The answer')+.05,1.1,112,15);steps(at('last','Or did')+.3,6,.5,.4,80);swell(at('last','Or did'),1.8,.06)
done('dark')
