exec(open('src/sfx.py').read())
music(565,'sad' if 'sad' in open('../k2/sfx2.py').read() else 'odd',.5,-2)
drone([(0,.07),(C['five'],.09),(C['parents'],.05),(C['search'],.08),(C['sign'],.04),(C['lasting'],.07),(C['last'],.05),(C['end'],.01),(D,0)])
wind([(0,.22),(C['escaped'],.26),(C['five'],.2),(C['parents'],.06),(at('search','and searched'),.28),(C['reports'],.02),(C['sign'],.2),(C['noconf'],.02),(C['them'],.28),(C['years'],.05),(C['last'],.18),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('reports','noconf')];fire([(at('open','a fire')+.2,C['five'],.18)])
[bell(1.2+i*.42,m,.035) for i,m in enumerate((76,76,79,76,74,72))];[bell(C['five']+.3+i*.55,m,.05) for i,m in enumerate((72,71,69,67,64))]
[crunch(at('search','and searched')+.3+i*.55,.4) for i in range(7)];murmur(C['search'],1.6,.18);[tick(C['reports']+.3+i*.35,2.2,900) for i in range(5)];[page(C['reports']+.9+i*.4,.3) for i in range(4)];motor(C['sign']+.6,2.4,.06,70)
Q=at('noconf','had escaped');thud(Q+.05,1,112,15);thud(Q+.75,1,112,15);scr(at('lasting','because')+1,.8,.26);[crunch(C['them']+.2+i*.55,.4) for i in range(7)];[page(C['years']+.1+i*.35,.35) for i in range(9)]
[bell(C['last']+.4+i*.62,m,.045) for i,m in enumerate((72,71,69,67,64))]
done('odd')
