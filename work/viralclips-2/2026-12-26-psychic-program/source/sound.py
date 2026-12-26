exec(open('src/sfx.py').read())
# cold open: the story's sounds move up by H; the hook borrows the sounds of the pieces it shows
import copy
_t=t;_N,_D,_T0=N,D,T0;H=t['cuts'][1]['at'];HK=json.load(open('src/hook.json'));_nl=sum(l['start']<H for l in t['lines'])
t=copy.deepcopy(t);t['cuts']=[{**c,'at':max(0,c['at']-H)} for c in t['cuts'][1:]];t['chunks']=[{**c,'a':c['a']-H,'b':c['b']-H} for c in t['chunks'] if c['a']>=H-.1];q=t['lines']=[{**l,'start':l['start']-H,'end':l['end']-H} for l in t['lines'][_nl:]]
D=_D-H;N=int(D*sr);T0=np.arange(N)/sr;C={c['scene']:c['at'] for c in t['cuts']};fx=np.zeros(N);_music=music if 'music' in globals() else None
def music(*a,**k):
    global N,D,T0;s=(N,D,T0);C['end']+=H;N,D,T0=_N,_D,_T0;r=_music(*a,**k);C['end']-=H;N,D,T0=s;return r
_mix=mix
def mix(h,end,ch=(60,67,72,75,79)):
    global N,D,T0,t,fx,q
    st=fx;hc=[c for c in _t['chunks'] if c['a']<H-.1];f=np.zeros(_N);k=int(H*sr);f[k:k+len(st)]=st[:_N-k];w=lambda x:next(c['a'] for c in hc if x in c['t'])
    b=[0]+[max(0,w(p['w'])-.12) for p in HK[1:]]+[H]
    for i,p in enumerate(HK):
        n=int((b[i+1]-b[i])*sr);s=p.get('snd',p['s'])
        if s not in C:continue
        o=p['o'] if p.get('o') is not None else max(0,next(c['a'] for c in t['chunks'] if c['a']>=C[s]-.1 and p['a'] in c['t'])-C[s]-w(p['b'])+b[i]+p.get('x',0))
        j=int((C[s]+o)*sr);y=st[j:j+n].copy();m=int(.12*sr);y[:m]*=np.linspace(0,1,m);y[-m:]*=np.linspace(1,0,m);f[int(b[i]*sr):int(b[i]*sr)+len(y)]+=y
    N,D,T0,t=_N,_D,_T0,_t;fx=f;scr(0,1.1,.09)
    for x in b[1:-1]+[H]:whoosh(x-.18,.4,.12)
    _mix(h+H if h else h,end+H,ch)
def done(c=None,h=None):mix(h,C['end'],dict(dark=(62,65,69,74,77),sad=(57,64,69,72,76),odd=(59,64,67,71,76),warm=(60,64,67,72,79)).get(c,(60,67,72,75,79)))
music(550,'odd',.5,0)
dr(open=.1,could=.15,asked=.07,name=.12,fund=.04,hits=.05,gate=.16,stories=.1,later=.05,stop=.08,last=.07)
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('fund','hits','later')];murmur(1,2.6,.2);clock(.3,C['could']-.2,.6)
def dream(a,d,m,g=.02):
    x=X(d)
    for q in(0,7,12,16):put(fx,np.sin(2*np.pi*hz(m+q)*x)*(.7+.3*np.sin(2*np.pi*(.5+q*.05)*x))*np.sin(np.linspace(0,np.pi,len(x))),a,g)
dream(C['could'],C['asked']-C['could'],57,.018);dream(C['gate'],C['later']-C['gate'],55,.018);dream(at('last','But testing'),3.5,57,.012)
breath(C['could']+.6,.07,1.5);steps(C['asked']+.1,4,.35,.4,90);door(at('asked','They sit')-.1,.5,.6);breath(at('asked','They sit')+.5,.07,1.4);scr(at('asked','and draw a place')+.1,1.8,.22);bell(at('name','remote'),79,.05)
[page(C['fund']+.6+i*.4,.4) for i in range(4)];bell(C['hits']+.8,79,.05);thud(at('hits','But many')+.3,1,110,16);rev(at('gate','Stargate')-1.1,1.1,.14);thud(at('gate','Stargate')+.05,1.2,52,8);wind([(0,0),(C['stories']-.1,.02),(C['stories']+.4,.35),(C['later'],.02),(D,0)])
[(page(C['later']+.35+i*.385,.35),tick(C['later']+.5+i*.385,2,1500)) for i in range(8)];thud(at('later','it was never')+.25,1.2,110,15);clock(C['stop']+.1,C['stop']+1.2,.7);thud(C['stop']+1.5,1,130,14);page(C['last']+.2,.5);thud(C['last']+.65,1.1,120,16)
done('odd')
