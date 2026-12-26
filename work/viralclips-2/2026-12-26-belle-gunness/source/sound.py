exec(open('src/sfx.py').read())
music(542,'dark',.52,-2)
drone([(0,.07),(C['ad'],.03),(C['men'],.15),(C['fire'],.2),(C['search'],.15),(C['body'],.08),(C['some'],.12),(C['news'],.04),(C['sight'],.06),(C['never'],.13),(C['last'],.16),(C['end'],.01),(D,0)])
crickets([span('open',.1),span('search',.1)]);wind([(0,.06),(C['men'],.2),(C['fire'],.25),(C['search'],.2),(C['body'],.03),(C['some'],.2),(C['news'],.02),(C['last'],.25),(C['end'],.03),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('ad','body','news','sight')];gong(C['open']+.4,38,.03);page(C['ad']+.1,.5);scr(C['ad']+1,.5,.22)
creak(C['men']+.1,.8,50,85,.5);[crunch(C['men']+.2+i*.27,.45) for i in range(11)];L_=at('men','later');[whoosh(L_+i*.18,.5,.3) for i in range(3)];bow(L_+.5,2.2,.016,349,330,4);thud(L_+.6,1,48,8)
fire([span('fire',.75),(C['some'],at('some','Others'),.3),(C['last'],at('last','or did'),.45)]);crack(C['fire']+.8,.6);crack(C['fire']+2,.5);siren(C['fire']+.5,.01,.001)
[(thud(C['search']+.5+i*.9,.55,110,18),crunch(C['search']+.65+i*.9,.6)) for i in range(4)];swell(C['search']+2.2,1.8,.05);clock(C['body']+.1,at('body','But its')-.1,.8);murmur(at('body','But its')+.1,3,.3)
def train(a,b,g=.28):
    while a<b:[thud(a+x,g,150,30) for x in(0,.16)];a+=.62
O=at('some','Others');train(O+.2,C['news']-.2);tone(O+.3,1.1,.04,620,590,.02);tone(O+.3,1.1,.03,740,705,.02);steps(C['last']+3,7,.5,.45,80)
[page(C['news']+.1+i*.22,.45) for i in range(6)];[tick(C['sight']+.3+i*.32,2,1000) for i in range(6)];tone(at('last','vanish')-.4,1.4,.02,620,590,.02);gong(C['never']+.1,45,.08)
done('dark')
