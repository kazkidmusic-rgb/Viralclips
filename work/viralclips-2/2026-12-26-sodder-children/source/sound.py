exec(open('src/sfx.py').read())
music(565,'sad' if 'sad' in open('../k2/sfx2.py').read() else 'odd',.5,-2)
drone([(0,.08),(C['escaped'],.08),(C['try'],.13),(C['five'],.08),(C['parents'],.05),(C['search'],.08),(C['reports'],.03),(C['sign'],.04),(C['noconf'],.05),(C['last'],.05),(C['end'],.01),(D,0)])
wind([(0,.22),(C['escaped'],.26),(C['try'],.24),(C['five'],.2),(C['parents'],.06),(C['search'],.28),(C['reports'],.02),(C['sign'],.2),(C['noconf'],.02),(C['last'],.18),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('reports','noconf')];fire([(at('open','A house')+.2,C['escaped'],.16),(C['escaped'],C['five'],.08)])
[bell(1.0+i*.42,m,.035) for i,m in enumerate((76,76,79,76,74,72))];[crunch(C['try']+.2+i*.3,.4) for i in range(4)];thud(at('try','It is gone'),.9,70,9);W=at('try','They will')
for a in(W-.3,W+.5):
    x=X(.5);put(fx,lp(nz(.5)[:len(x)],900)*(.5+.5*np.sign(np.sin(2*np.pi*11*x)))*fade(len(x),.05,.15),a,.12);tick(a+.5,2.4,700)
O=at('five','The officials');[bell(O+.2+i*.55,m,.05) for i,m in enumerate((72,71,69,67,64))]
[crunch(C['search']+.3+i*.55,.4) for i in range(5)];[tick(C['reports']+.3+i*.35,2.2,900) for i in range(5)];[page(C['reports']+.9+i*.4,.3) for i in range(4)];motor(C['sign']+.6,2.4,.06,70)
murmur(C['noconf']+.2,1.8,.18);Q=at('noconf','But there');thud(Q+.05,1,112,15);thud(Q+.75,1,112,15)
[bell(C['last']+.4+i*.62,m,.045) for i,m in enumerate((72,71,69,67,64))]
done('odd')
