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
music(547,'odd',.52,-1)
dr(open=.12,hero=.03,closed=.12,books=.06,alleged=.17,spread=.07,but=.04,park=.01,last=.12)
waves([(0,at('open','beneath'),.35),span('hero',.1),span('last',.2)]);wind([(0,.2),(C['hero'],.08),(C['closed'],.35),(C['books'],.02),(C['but'],.12),(C['park'],.05),(C['last'],.2),(C['end'],.02),(D,0)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('books','spread','but')]
def radar(a,b,g=.04):
    while a<b:tone(a,.5,g,880,860);creak(a+.2,.9,30,38,.25);a+=1.9
radar(.7,at('open','beneath')-.4);radar(C['hero']+.4,C['closed']-.4,.03);radar(at('last','But on')+.2,C['end']-.5,.03)
B=at('open','beneath');motor(B,2,.08,85);[beep(B+.6+i*.6,1100,.025,.08) for i in range(3)]
thud(at('closed','The gates')+.1,1.2,90,10);creak(at('closed','The gates')-.4,.8,60,90,.5);steps(at('closed','And people')-.1,4,.35,.4,90);page(C['books']+.6,.6);scr(at('books','He said'),1.6,.15)
I=at('alleged','a strange');V=at('alleged','and even');noisebed(np.sign(np.sin(2*np.pi*60*T0))*.05+.05*np.sin(2*np.pi*120*T0),[(C['alleged'],I,.8)]);[thud(I+i*.17+.02,1.2,46,8) for i in range(7)];growl(I+.3,1.1,.09,38);rev(V-.1,1.4,.16);[tick(V+.2+i*.17,2.2,2200-i*110) for i in range(9)]
[tick(C['spread']+.1+i*.2,2,1300+i*90) for i in range(8)];Q=at('spread','and then to');[tick(Q+i*.055,.8,1800) for i in range(int((C['but']-Q)/.055))]
[thud(C['but']+.3+i*.5,.7,110,18) for i in range(3)];[crunch(C['but']+.4+i*.5,.5) for i in range(3)];thud(at('but','There is no')+.1,1,115,16);birds([span('park',.05)]);[crunch(C['park']+.2+i*.4,.25) for i in range(8)];gull(C['park']+.8)
rev(at('last','The secret'),1.2,.1);whisper(at('last','a legend')-.2,1.2,.17);[thud(at('last','why it')+.3+i*.3,.7,48,9) for i in range(3)]
done('odd')
