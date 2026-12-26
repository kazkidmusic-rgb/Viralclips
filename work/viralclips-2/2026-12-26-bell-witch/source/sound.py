exec(open('src/sfx.py').read())
music(557,'dark',.38,2)
dr(open=.14,noises=.19,focus=.27,voice=.3,died=.15,name=.28,spread=.07,but=.05,verify=.05,last=.2)
V=at('open','The Bell');Q=at('noises','the knocking')
wind([(0,.4),(V,.05),(C['noises'],.08),(C['focus'],.2),(C['voice'],.35),(C['died'],.12),(C['name'],.35),(C['spread'],.02),(C['last'],.42),(C['end'],.02),(D,0)]);crickets([(.5,V,.06)]);birds([(V,C['noises'],.04)]);murmur(V+.2,1.8,.18)
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('but','verify')]
knock(Q,3,1.1,.36);knock(at('noises','On the doors'),3,.9,.32);knock(at('noises','On the walls'),4,1.1,.28);nails(at('noises','On the walls')+.7,.5,.12);whisper(at('noises','But nobody')+.1,1.4,.45);breath(at('noises','But nobody')+.6,.06,1.2)
creak(C['focus']+.3,1.1,42,70,.6);whoosh(C['focus']+.9,1.6,.4);nails(C['focus']+1.6,.8,.12);breath(C['focus']+2.4,.07,1.3);[whisper(C['voice']+.1+i*.6,.9,.45) for i in range(5)];swell(C['voice']+.3,2.2,.12);thud(at('voice','it hates')+.05,1.2,46,6)
P_=at('died','And people say');bell(C['died']+.5,55,.08);whoosh(P_-.12,.3,.45);whisper(P_+.4,1.4,.35);[whisper(C['name']+.1+i*.55,.9,.35) for i in range(3)];swell(C['name']+.2,1.8,.11);thud(at('name','the Bell Witch')+.05,1.2,46,6);[murmur(C['spread']+i*.4,.8,.2) for i in range(5)]
page(C['but']+.3,.5);thud(at('but','is from')+.05,1,120,14);scr(at('but','That is'),1,.2);page(C['verify']+.3,.5);thud(at('verify','what really')+.45,1.1,112,15);whisper(C['last']+.6,1.6,.35);whoosh(at('last','sleep in')+1.2,.3,.4);knock(at('last','sleep in')+1.7,3,.7,.42)
done('dark')
