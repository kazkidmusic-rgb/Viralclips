exec(open('src/sfx.py').read())
music(533,'sad',.52,-1)
drone([(0,.02),(C['war'],.09),(C['empty'],.12),(C['gone'],.12),(C['post'],.13),(C['word'],.22),(C['clue'],.05),(C['storm'],.14),(C['joined'],.01),(C['last'],.09),(C['end'],.01),(D,0)])
waves([span('open',.18),span('white',.35),span('empty',.12),span('storm',.65),span('last',.25)]);gull(.5);gull(C['white']+.5);gull(C['last']+1.5);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('war','clue','dig')]
murmur(1.5,3.5,.12);creak(C['white']+.6,1.4,40,55,.25);[page(C['war']+i*.75,.6) for i in range(4)]
wind([(0,.02),(C['empty'],.4),(C['houses'],.4),(C['gone'],.5),(C['post'],.35),(C['word'],.3),(C['clue'],.02),(C['storm'],.6),(C['joined'],.03),(C['last'],.4),(C['end'],.05),(D,0)])
steps(C['empty']+.2,6,.4,.35);[creak(C['houses']+x,.9,26,36,.35) for x in(.2,1.1)];rev(C['gone']+.3,1.2,.3)
[scr(C['post']+2+i*.33,.25,.35) for i in range(3)];[(scr(C['word']+i*.14,.12,.4),thud(C['word']+i*.14,.3,200,30)) for i in range(8)];gong(C['word']+1.1,50,.14)
scr(C['clue']+1.4,1.1,.14);rainb([span('storm',.4)])
def thunder(at,g):y=lp(nz(2.6),130)*np.exp(-1.5*X(2.6));put(fx,y/np.abs(y).max(),at,g)
thunder(C['storm']+.6,.45);thunder(C['storm']+2.6,.35);creak(C['storm']+1.5,1.4,50,75,.35);fire([span('joined',.2)]);murmur(C['joined']+.3,3,.13);[scr(C['dig']+.3+i*.45,.35,.13) for i in range(6)]
done('sad')
