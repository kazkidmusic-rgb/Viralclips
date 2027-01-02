exec(open('src/sfx.py').read())
music(560,'dark',.35,0)
drone([(0,.12),(C['ordinary'],.14),(C['notices'],.3),(C['black']-.15,.0),(C['black'],.36),(C['dread'],.32),(C['enter'],.28),(C['bethel'],.12),(at('bethel','They had'),.22),(C['online'],.1),(C['noev'],.03),(C['works'],.06),(C['last'],.24),(C['end']-.6,0),(D,0)])
K=at('open','knocks on');clock(.4,K-.1,.6);knock(K+.05,3,1.1,.42);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('online','noev')];crickets([span('bethel',.1)])
wind([(0,.02),(C['ordinary'],.3),(C['ask'],.2),(C['notices'],.35),(C['dread'],.2),(C['bethel'],.1),(C['online'],.02),(C['last'],.15),(C['end'],.01),(D,0)])
creak(C['ordinary']+.1,1.4,30,62,.6);whisper(at('ask','Can we')+.1,1,.35);whisper(at('ask','We want'),1.3,.35);creak(C['notices']+.2,1.1,38,55,.5);breath(C['notices']+1.1,.08,1.3);swell(C['notices']+.7,1.9,.12)
B=at('black','are completely')if 0 else C['black'];thud(B+.02,1.2,44,5);bow(B+.1,1.9,.028,277,262,5);hh=C['dread']+.1
while hh<C['enter']-.2:thud(hh,1,48,9);thud(hh+.23,.6,44,9);hh+=.8
[breath(C['dread']+.4+i*1.3,.08,1.1) for i in range(2)];creak(C['enter']+.3,1.8,26,50,.6);whisper(at('enter','you must'),1,.5);whisper(at('enter','let us in'),1.3,.55)
swell(at('bethel','They had')-.4,1.6,.1);thud(at('bethel','They had'),1,46,7);typew(C['online']+.15,30,.09,.32);thud(at('noev','Not one')+.35,1.1,112,15);clock(C['works'],C['works']+1.6,.5);knock(C['works']+1.75,3,1.1,.42)
creak(C['last']+.3,1,34,48,.4);knock(at('last','would you')+.8,3,1.3,.62)
done('dark')
