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
J=at('jump','And then')
dr(open=.04,note=.15,met=.08,released=.03,remain=.14,jump=.22,fbi=.1,child=.02,real=.03,how=.14,never=.13)
music(527,'odd',.46,-1)
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('note','met','child','real')]
rainb([span('open',.1),span('met',.2),span('remain',.18),(C['jump'],C['jump']+2.5,.2),span('fbi',.25),span('how',.15)])
noisebed(lp(nz(D+.1)[:N],420)*1.6,[span('open',.25),span('note',.16),span('met',.14),(C['remain'],C['jump'],.55),(C['jump'],J+1.1,.42),(J+1.1,J+2.6,.08)]);tone(C['remain'],C['jump']-C['remain'],.02,420,900)
steps(.2,4,.4,.4,95);murmur(at('open','He says'),1.6,.2);tie_=at('jump','He has tied');creak(tie_+.2,.6,60,90,.3);creak(tie_+.9,.5,70,100,.3);thud(C['never']+1.5,1.1,80,12);[bell(C['note']+.1+i*.45,79-i*4,.07) for i in range(2)];page(C['note']+1,.6);swell(C['note']+1.4,2.4,.06)
[thud(C['met']+1.5+i*.15,.9,90,14) for i in range(4)];steps(C['released']+.1,9,.24,.3);bell(C['released']+.7,76)
wind([(C['jump']-.1,.05),(C['jump']+.3,.7),(J+1,.85),(J+1.5,.12),(C['fbi'],.08),(C['how'],.2),(D,0)]);creak(C['jump']+.2,1,50,30,.4);whoosh(J,1.1,1);bow(J+1.6,2,.012,349,330,4)
steps(C['fbi']+.2,8,.36,.35);[beep(C['fbi']+.5+i*.9,1040,.03,.12) for i in range(3)]
waves([span('child',.18)]);birds([span('child',.5)]);[crunch(C['child']+.4+i*.38,.35) for i in range(6)];page(C['child']+2.7,.6);bell(C['child']+3,81);bell(C['child']+3.2,84)
page(C['real']+.1,.5);thud(C['real']+.5,1,75,11);steps(at('how','Or did')+.3,6,.4,.3,85);clock(C['never']+.2,C['end']-.2,.8);creak(C['never']+1,1,60,45,.2)
noisebed(lp(nz(D+.1)[:N],300)*(.5+.5*np.sin(2*np.pi*11*T0)),[span('fbi',.6)])
for k in(.7,1.0,2.2):
    x=X(.16);put(fx,bp(nz(.16),350,1500)[:len(x)]*np.exp(-x*22)+.7*np.sin(2*np.pi*(420-900*x)*x)*np.exp(-x*20),C['fbi']+k,.16)
done('odd')
