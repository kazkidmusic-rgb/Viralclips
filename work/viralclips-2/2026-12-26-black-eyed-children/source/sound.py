exec(open('src/sfx.py').read())
music(560,'dark',.35,0)
drone([(0,.15),(C['ordinary'],.12),(C['notices'],.3),(C['black']-.15,.0),(C['black'],.36),(C['dread'],.32),(C['enter'],.28),(C['online'],.1),(C['noev'],.03),(C['works'],.06),(C['someone'],.16),(C['closer'],.3),(C['last'],.24),(C['end']-.6,0),(D,0)])
crickets([(0,at('open','who appear'),.16),(C['someone'],C['closer']-.6,.12)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('online','noev')]
wind([(0,.1),(at('open','who appear'),.35),(C['ask'],.2),(C['notices'],.35),(C['dread'],.2),(C['online'],.02),(C['someone'],.2),(C['last'],.15),(C['end'],.01),(D,0)])
knock(C['ordinary']-.25,3,1.2,.62);creak(C['ask']+.1,1.4,30,62,.6);whisper(at('ask','to use')-.1,1,.35);whisper(at('ask','or request'),1.3,.35);creak(C['notices']+.2,1.1,38,55,.5);breath(C['notices']+1.3,.08,1.3);swell(C['notices']+.9,1.9,.12)
thud(C['black']+.02,1.2,44,5);bow(C['black']+.1,1.9,.028,277,262,5);hh=C['dread']+.1
while hh<C['enter']-.2:thud(hh,1,48,9);thud(hh+.23,.6,44,9);hh+=.8
[breath(C['dread']+.4+i*1.3,.08,1.1) for i in range(3)];creak(C['enter']+.3,1.8,26,50,.6);whisper(at('enter','the children'),1,.45);whisper(at('enter','for permission')-.1,1.3,.55)
typew(C['online']+.15,40,.09,.32);thud(at('noev','that these')+.35,1.1,112,15);clock(C['works'],C['works']+1.6,.5);knock(C['works']+1.75,3,1.1,.42);whisper(C['someone']+.4,1,.35);swell(C['closer']+.3,2.6,.13);breath(C['closer']+1.6,.08,1.3);bow(C['closer']+2,1.8,.02,294,277,5)
creak(C['last']+.3,1,34,48,.4);knock(at('last','if you')+.8,3,1.3,.62)
done('dark')
