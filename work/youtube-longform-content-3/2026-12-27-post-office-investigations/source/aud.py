import sys,json,run,skia,builtins
mods=[m for m in list(sys.modules.values()) if getattr(m,'__file__',None) and '/s599v/' in str(m.__file__)]
cur=[0,''];rec={}
for nm in('label','text','sign'):
    for m in mods:
        f=m.__dict__.get(nm)
        if callable(f) and not hasattr(f,'_w'):
            def w(c,s,*a,_f=f,_n=nm,**k):
                if _n=='text':
                    if not(len(a)>4 and a[4]<.5):rec.setdefault((cur[1],str(s)),[]).append(cur[0])
                return _f(c,s,*a,**k)
            w._w=1;m.__dict__[nm]=w
sf=skia.Surface(1920,1080);C=sf.getCanvas()
lo,hi=map(int,sys.argv[1].split(':'))
for n in range(lo,hi,4):
    k=0;T=n/24
    while k<len(run.SHOTS)-1 and T>=run.T0[k+1]-1e-6:k+=1
    cur[0]=n;cur[1]=str(k);C.save();run.shot_(k).draw(C,T-run.T0[k],int(round((T-run.T0[k])*24)));C.restore()
json.dump([[a,b,v[0],v[-1]] for (a,b),v in rec.items()],open(f'aud_{lo}.json','w'))
