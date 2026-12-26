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
music(562,'dark',.42,0)
dr(open=.13,marks=.12,but=.18,name=.3,people=.24,science=.04,single=.07,grown=.12,last=.22)
wind([(0,.42),(C['marks'],.2),(C['but'],.38),(C['name'],.25),(C['people'],.35),(C['science'],.08),(C['single'],.02),(C['grown'],.15),(C['last'],.42),(C['end'],.02),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('science','single')];bell(1.0,50,.09);creak(at('open','people open')+.1,1,34,60,.6);creak(at('open','people open')+.45,.9,40,64,.4);[crunch(C['marks']+.1+i*.35,.6) for i in range(4)];rev(C['marks'],1,.1)
[crunch(C['but']+.4+i*.33,.4) for i in range(9)];Q=at('but','it stops');[crunch(Q+.4+i*.2,.5) for i in range(5)];swell(Q+.2,1.5,.07)
def bark(a,g):
    for k in(0,.33,.9):
        x=X(.16);put(fx,lp(np.sign(np.sin(2*np.pi*(330*x-600*x*x)))*.6+nz(.16)[:len(x)]*.5,1400)*np.exp(-x*16),a+k,g)
bark(C['but']+2,.04);bark(C['people']+1.2,.035);W=at('name','Some people');whisper(W,1.2,.4);swell(W-.2,2,.13);thud(at('name','the Devil')+.05,1.3,44,6);bow(at('name','the Devil')+.1,1.6,.02,277,262,5)
[crunch(C['people']+.5+i*.7,.6) for i in range(4)];breath(C['people']+1.2,.07,1.3);page(at('people','The newspapers')+.1,.7);[thud(at('science','Maybe donkeys')+.1+i*.3,.6,150,24) for i in range(4)];[crunch(at('science','Maybe mice')+.2+i*1.1,.3) for i in range(2)]
[drip(at('science','And melting')+.3+i*.55,.14) for i in range(4)];[page(C['single']+.1+i*.3,.35) for i in range(4)];scr(at('grown','and people made'),2,.26);[crunch(C['last']+.3+i*.62,.55+i*.05) for i in range(7)];swell(at('last','And one very'),2.2,.12);bow(at('last','And one very')+.6,2,.018,277,262,4)
done('dark')
