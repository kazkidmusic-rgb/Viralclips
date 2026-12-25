exec(open('src/sfx.py').read())
music(525,'dark',.58,-3)
drone([(0,.12),(C['camp'],.14),(C['cut'],.22),(C['found'],.14),(C['theories'],.2),(C['slab'],.06),(C['model'],.04),(C['unsure'],.16),(C['last'],.2),(C['end'],.02),(D,0)])
wind([(0,.25),(C['open']+4,.4),(C['camp'],.5),(C['left'],.6),(C['cut'],.35),(C['found'],.35),(C['theories'],.35),(C['slab'],.1),(C['model'],.05),(C['unsure'],.45),(C['last'],.7),(C['end']-.4,.5),(C['end']+.5,.05),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('slab','model','cut')]
def snowsteps(at,n,dt,g=.5):[crunch(at+i*dt,g) for i in range(n)]
snowsteps(.3,16,.34,.3);snowsteps(C['camp']+.1,7,.37,.6);snowsteps(C['left']+.2,10,.3,.45);snowsteps(C['found']+.3,5,.6,.35)
def flapc(a,b,g=.3):
    while a<b:put(fx,bp(nz(.12),150,1200)*np.hanning(int(.12*sr))[:len(nz(.12))],a,g*(.5+R.random()));a+=.12+R.random()*.3
flapc(C['camp']+1,C['left'],.35);flapc(C['left'],C['cut'],.25);flapc(C['cut'],C['found'],.5);flapc(C['last'],C['end'],.45)
swell(C['camp']+1.5,2.6,.05);thud(C['left']+1.5,.6,90,14)
noisebed(bp(nz(D+.1)[:N],1200,5200)*(.6+.4*np.sin(2*np.pi*19*T0)),[(C['cut']+.5,C['cut']+1.9,.4)]);bow(C['cut']+1.2,1.6,.02,392,370,4);thud(C['cut']+1.85,.9,60,9)
gong(C['found']+.4,53,.12);gong(C['found']+2.4,53,.09)
boom(C['theories']+.8,.35);growl(C['theories']+2.5,1.4,.5,36);[thud(C['theories']+2.5+i*.45,1,45,8) for i in range(3)];tone(C['theories']+4,1.9,.03,560,640,.06);whisper(C['theories']+4,1.7,.12)
crack(C['slab']+2,1);noisebed(lp(nz(D+.1)[:N],140)*2.2,[(C['slab']+2,C['slab']+4.4,.7)]);keys(C['model']+.2,16,.15,.3);bell(C['model']+1.7,79)
snowsteps(C['last']+.3,12,.42,.45);bow(C['last']+2.5,4.5,.014,370,349,4);[creak(C['last']+x,1,18,26,.2) for x in(1,3.6)]
done('dark')
