exec(open('src/sfx.py').read())
music(526,'sad',.56,-2)
drone([(0,.15),(C['name'],.06),(C['jack'],.24),(C['letters'],.05),(C['doctor'],.17),(C['others'],.15),(C['debate'],.03),(C['nobody'],.12),(C['women'],.03),(D,0)])
wind([span('open',.16),span('doctor',.14),span('others',.14),(D,0)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('letters','press','debate','hoax','nobody')]
[gong(.5+i*1.5,57,.13) for i in range(2)]
def hooves(a,b,g=.3):
    while a<b:[thud(a+x,g,430,55) for x in(0,.13,.3,.43)];a+=.62
hooves(1.4,C['name']-.2,.26);scr(C['name']+.4,1.6,.14);scr(C['jack'],1,.2);swell(C['jack']+.2,1.4,.07);gong(C['jack']+.2,45,.14)
[thud(C['letters']+.55+i*.42,.5,150,22) for i in range(8)];page(C['letters']+2,.4)
murmur(C['press']+.2,C['doctor']-C['press']-.5,.25);[thud(C['press']+2.2+i*.18,1,130,18) for i in range(2)];page(C['press']+.3,.5)
steps(C['doctor']+.1,7,.42,.6,85);bow(C['others']+.3,3,.013,277,262,4);steps(C['others']+.2,8,.44,.45,85)
clock(C['debate']+.2,C['hoax']-.2,.7);murmur(C['debate']+.2,2.6,.16);[scr(C['hoax']+.3+i*.45,.35,.14) for i in range(7)];creak(C['hoax']+2,.8,50,70,.2)
thud(C['nobody']+1.6,1.1,70,10);fire([span('women',.16),span('back',.2)]);[bell(C['women']+.5+i*.45,67+[0,3,5,7,10][i],.05) for i in range(5)]
[page(C['famous']+.1+i*.25,.4) for i in range(4)];[bell(C['back']+1.8+i*.5,67+[0,3,5,7,12][i],.05) for i in range(5)];gong(C['end']-.3,60,.08)
done('sad')
