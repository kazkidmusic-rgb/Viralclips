exec(open('src/sfx.py').read())
music(535,'dark',.56,0)
drone([(0,.15),(C['name'],.2),(C['rooms'],.12),(C['confess'],.18),(C['problems'],.06),(C['alive'],.02),(C['exagg'],.04),(C['real'],.12),(C['bigger'],.19),(C['twist'],.18),(C['end'],.02),(D,0)])
wind([span('open',.16),span('name',.25),span('bigger',.2)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('rooms','problems','alive','exagg')]
[thud(1.4+x,.25,430,55) for x in(0,.13,.3,.43,.75,.88,1.05,1.18)];gong(at('name','the Murder'),45,.14);creak(C['name']+.3,1.6,20,32,.45)
[(thud(C['rooms']+1.2+i*.3,.7,120,18),tick(C['rooms']+1.3+i*.3,1.4,900)) for i in range(12)];[creak(C['rooms']+x,1,24,40,.4) for x in(1.5,3.5)];[drip(C['rooms']+.8+i*.9) for i in range(5)]
[scr(C['confess']+.2+i*.45,.35,.14) for i in range(10)];swell(C['confess']+2.4,2.4,.07);growl(C['confess']+3,1.8,.18)
page(C['problems']+.3,.5);[bell(C['problems']+1.4+i*.5,74+i,.04) for i in range(3)];[scr(C['alive']+.6+i*.45,.25,.25) for i in range(4)];bell(C['alive']+2,79);bell(C['alive']+2.15,83)
page(C['exagg']+1.8,.6);fire([span('real',.16)]);gong(C['real']+.8,53,.08)
swell(C['bigger']+.5,2.4,.08);bow(C['bigger']+.8,2.4,.014,311,294,4);[scr(C['twist']+.3+i*.45,.35,.16) for i in range(8)]
a=at('twist','amplified');[(thud(a+i*.12,.9,110,16),page(a+i*.12,.3)) for i in range(9)];door(C['end']-.7,.35,1.3)
done('dark')
