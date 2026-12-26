exec(open('src/sfx.py').read())
music(566,'dark',.35,0)
dr(open=.06,figure=.26,mask=.12,ended=.0,again=.14,moved=.25,how=.08,invest=.07,wonder=.1,last=.18)
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('mask','invest')];B=at('open','the picture');murmur(.6,B-1.2,.2)
[bell(.9+i*.22,m,.03) for i,m in enumerate((72,76,79))];static(B,C['figure']+.45-B,.24)
def bent(a,d,g):
    x=X(d);f=190+60*np.sin(2*np.pi*.8*x)+35*np.sin(2*np.pi*3.3*x);p=2*np.pi*np.cumsum(f)/sr;put(fx,lp(np.sin(p)+.5*np.sign(np.sin(1.51*p)),1500)*fade(len(x),.1,.15),a,g)
def laugh(a,g):
    for k in range(7):
        x=X(.15);f0=(300-k*17)*(1+.05*(k%2));p=2*np.pi*(f0*x-420*x*x);y=lp(np.sign(np.sin(p))*.6+np.sin(2.02*p)*.5+nz(.15)[:len(x)]*.25,1700)*np.sin(np.linspace(0,np.pi,len(x)));put(fx,y*(.6+.4*np.sin(2*np.pi*38*x)),a+k*.2,g)
bent(C['figure']+.45,C['mask']-C['figure']-.5,.03);tick(C['ended']+.02,3.5,900);thud(C['ended']+.02,1,90,14)
A=at('again','it happens');clock(C['again']+.1,A,.7);static(A+.02,.9,.2);[tick(A+.3+i*.16,2.6,1200+(i%3)*200) for i in range(12)];bent(at('again','On another'),C['moved']-at('again','On another'),.03)
bent(C['moved'],C['how']-C['moved'],.034);laugh(at('moved','It laughs')+.1,.07);laugh(at('moved','This time')+.4,.055);[static(C['moved']+.5+i*1.3,.18,.1) for i in range(5)]
[beep(at('how','A TV')+.3+i*.5,760,.02) for i in range(6)];Z=at('how','someone sent');swell(Z,2,.12);bent(Z+.4,2.2,.02);thud(at('how','So their')+.05,1.2,90,12);static(at('how','So their'),.4,.16);laugh(at('how','So their')+.5,.04)
[beep(C['invest']+.4+i*.9,900,.02) for i in range(2)];page(at('invest','But they')+.05,.5);breath(C['wonder']+.4,.06,1.2);bow(at('last','Maybe')+.1,2.2,.018,277,262,5);laugh(at('last','this video')+.7,.05)
done('dark')
