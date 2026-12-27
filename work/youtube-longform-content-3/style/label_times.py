import sys,json
import run,base,skia,a1,a2,a3,a4   # the scene files of the video being checked
mods=[m for m in list(sys.modules.values()) if hasattr(m,'__dict__') and getattr(m,'__file__',None) and str(m.__file__).startswith(sys.path[0])]
cur=[0];rec={}
for nm in('label','text'):
    for m in mods:
        f=m.__dict__.get(nm)
        if callable(f) and not hasattr(f,'_w'):
            def w(c,s,*a,_f=f,_n=nm,**k):
                ok=not(_n=='label' and len(a)>2 and a[2]<=0)
                if ok:rec.setdefault((cur[1],str(s)),[]).append(cur[0])
                return _f(c,s,*a,**k)
            w._w=1;m.__dict__[nm]=w
cur.append('');sf=skia.Surface(1920,1080);C=sf.getCanvas()
for n in range(*map(int,sys.argv[1].split(':')),4):
    k=0;T=n/24
    while k<len(run.SHOTS)-1 and T>=run.T0[k+1]-1e-6:k+=1
    cur[0]=n;cur[1]=run.NAME[k];C.save();run.shot_(k).draw(C,T-run.T0[k],n);C.restore()
json.dump([[a,b,v[0],v[-1]] for (a,b),v in rec.items()],open('aud_%s.json'%sys.argv[1].split(':')[0],'w'))
