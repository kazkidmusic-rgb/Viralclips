exec(open('src/sfx.py').read())
# cold open: the story's sounds move up by _H0; the hook borrows the sounds of the pieces it shows
import copy
_t=t;_N,_D,_T0=N,D,T0;_H0=t['cuts'][1]['at'];_HKS=json.load(open('src/hook.json'));_nl=sum(l['start']<_H0 for l in t['lines'])
t=copy.deepcopy(t);t['cuts']=[{**c,'at':max(0,c['at']-_H0)} for c in t['cuts'][1:]];t['chunks']=[{**c,'a':c['a']-_H0,'b':c['b']-_H0} for c in t['chunks'] if c['a']>=_H0-.1];q=t['lines']=[{**l,'start':l['start']-_H0,'end':l['end']-_H0} for l in t['lines'][_nl:]]
D=_D-_H0;N=int(D*sr);T0=np.arange(N)/sr;C={c['scene']:c['at'] for c in t['cuts']};fx=np.zeros(N);_music=music if 'music' in globals() else None
def music(*a,**k):
    global N,D,T0;s=(N,D,T0);C['end']+=_H0;N,D,T0=_N,_D,_T0;r=_music(*a,**k);C['end']-=_H0;N,D,T0=s;return r
_mix=mix
def mix(h,end,ch=(60,67,72,75,79)):
    global N,D,T0,t,fx,q
    st=fx;hc=[c for c in _t['chunks'] if c['a']<_H0-.1];f=np.zeros(_N);k=int(_H0*sr);f[k:k+len(st)]=st[:_N-k];w=lambda x:next(c['a'] for c in hc if x in c['t'])
    b=[0]+[max(0,w(p['w'])-.12) for p in _HKS[1:]]+[_H0]
    for i,p in enumerate(_HKS):
        n=int((b[i+1]-b[i])*sr);s=p.get('snd',p['s'])
        if s not in C:continue
        o=p['o'] if p.get('o') is not None else max(0,next(c['a'] for c in t['chunks'] if c['a']>=C[s]-.1 and p['a'] in c['t'])-C[s]-w(p['b'])+b[i]+p.get('x',0))
        j=int((C[s]+o)*sr);y=st[j:j+n].copy();m=int(.12*sr);y[:m]*=np.linspace(0,1,m);y[-m:]*=np.linspace(1,0,m);f[int(b[i]*sr):int(b[i]*sr)+len(y)]+=y
    N,D,T0,t=_N,_D,_T0,_t;fx=f;scr(0,1.1,.09)
    for x in b[1:-1]+[_H0]:whoosh(x-.18,.4,.12)
    _mix(h+_H0 if h else h,end+_H0,ch)
def done(c=None,h=None):mix(h,C['end'],dict(dark=(62,65,69,74,77),sad=(57,64,69,72,76),odd=(59,64,67,71,76),warm=(60,64,67,72,79)).get(c,(60,67,72,75,79)))
music(555,'dark',.4,0)
dr(open=.17,moved=.05,claimed=.24,flee=.26,book=.08,talk=.03,conflict=.06,unver=.2,last=.12)
wind([(0,.35),(C['moved'],.05),(C['claimed'],.12),(C['flee'],.35),(C['book'],.03),(C['unver'],.1),(C['last'],.12),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('talk','last')];crickets([span('open',.05),span('flee',.05)]);bell(at('open','That part'),55,.07);birds([span('moved',.025)]);murmur(C['moved']+.3,1.6,.2);thud(C['moved']+2.2,.7,120,16)
A=at('claimed','They hear');B=at('claimed','They feel');clock(C['claimed']+.1,A,.7,1);creak(A+.1,2,30,64,.8);whisper(A+1.2,1.4,.4);[creak(B+.2+i*.7,.55,45+i*4,68+i*5,.6) for i in range(3)];swell(B+.1,2,.1);breath(B+1.2,.07,1.3)
def growl(a,d,g):
    x=X(d);put(fx,(np.sign(np.sin(2*np.pi*41*x+2*np.sin(2*np.pi*6*x)))*.5+np.sin(2*np.pi*82*x))*(.6+.4*np.sin(2*np.pi*17*x))*np.sin(np.linspace(0,np.pi,len(x))),a,g)
growl(B+.7,1.8,.035);steps(C['flee']+.1,9,.21,.5,95);breath(C['flee']+.5,.09,.8);breath(C['flee']+1.3,.09,.8);motor(C['flee']+1.6,1.8,.1,60)
thud(C['book']+1.05,1.1,115,15);applause(at('book','And then')+1.1,1.4,.15);swell(at('book','And then')+.2,1.5,.05);murmur(at('talk','they made'),2.4,.25);[bell(at('talk','over many')-.2+i*.33,84+i%2*3,.03) for i in range(6)];thud(at('conflict','it really'),1,100,12)
creak(C['unver']+.4,.9,40,62,.5);whisper(C['unver']+.5,1.2,.25);thud(at('unver','has ever')+.35,1.1,112,15);crack(C['last']+.25,.7);[page(at('last','The other')+.1+i*.35,.35) for i in range(6)]
done('dark')
