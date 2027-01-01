import run,skia,man
o=man.draw;L=[]
def d(c,f,m,*a,**k):L.append(round(f['X']));return o(c,f,m,*a,**k)
man.draw=d;sf=skia.Surface(1920,1080)
for n,ts in(('edin5',(-.05,)),('notice5',(0.01,))):
    k=run.NAME.index(n)
    for t in ts:
        t=t if t>0 else run.T0[k+1]-run.T0[k]+t;L.clear();run.paint(sf.getCanvas(),k,t);print(n,L)
