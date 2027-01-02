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
music(544,'dark',.5,-4)
dr(open=.12,girls=.04,gossip=.12,raid=.16,trial=.09,locked=.15,legend=.12,long=.05,doubt=.05,last=.1)
wind([(0,.4),(C['girls'],.1),(C['gossip'],.15),(C['raid'],.3),(C['trial'],.03),(C['locked'],.35),(C['legend'],.05),(C['doubt'],.03),(at('last','But the missing'),.3),(C['end'],.03),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('legend','long','doubt')];[gong(.5+i*2.2,50,.09) for i in range(2)]
def raven(a):
    for k in(0,.33):
        x=X(.24);put(fx,bp(nz(.24),500,1900)[:len(x)]*(.5+.5*np.sign(np.sin(2*np.pi*95*x)))*fade(len(x),.02,.12),a+k,.22)
raven(1.7);raven(C['gossip']+.3);birds([(C['girls'],at('girls','But some'),.03)]);[crunch(C['girls']+.1+i*.33,.3) for i in range(6)];fire([(at('girls','But some'),C['gossip'],.2),(C['legend'],at('legend','They say'),.2),(at('last','But the missing'),C['end'],.08)])
clock(at('girls','But some')+.1,C['gossip']-.1,.5);murmur(C['gossip']+.1,3,.35);whisper(at('gossip','The countess')+.1,1.5,.2)
E_=at('raid','He enters');creak(E_,1.2,40,70,.7);thud(E_+.05,1.3,60,9);steps(E_+.4,5,.35,.5,80);thud(at('raid','and arrests')+.25,1.2,115,15);murmur(C['trial']+.1,2.6,.35);thud(at('trial','Three of')+.1,1.3,46,6);bow(at('trial','Three of')+.4,1.5,.013,349,330,4)
[thud(at('locked','She is')+.05+i*.2,.8,150,20) for i in range(4)];gong(at('locked','In 1614')+.2,48,.1);bubbles([(at('legend','They say'),C['long']-.2,.12)]);swell(at('legend','They say'),2,.06);[tick(C['long']+.6+i*.11,2,900+i*30) for i in range(20)];bell(C['long']+2.8,67,.06)
[scr(C['doubt']+.7+i*.4,.25,.2) for i in range(3)];bell(at('doubt','The king owed')+.3,79,.05);bell(at('doubt','The king owed')+.5,83,.05);scr(at('doubt','The king owed')+.95,.4,.25);thud(C['last']+.85,1.1,115,16);[bell(at('last','But the missing')+.3+i*.4,[60,63,67,63][i],.045) for i in range(4)]
done('dark')
