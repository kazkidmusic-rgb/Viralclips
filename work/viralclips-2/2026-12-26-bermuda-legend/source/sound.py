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
music(528,'odd',.48,3)
dr(open=.04,taylor=.1,lost=.12,none=.2,rescue=.16,name=.08,stories=.13,busy=.05,noaa=.02,last=.08)
waves([span('lost',.12),span('none',.4),span('rescue',.4),span('busy',.2),span('last',.2)]);wind([(0,.12),(C['taylor'],.2),(C['none'],.45),(C['rescue'],.3),(C['name'],.02),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('name','stories','noaa')];motor(.4,C['none']-.4,.08,92);motor(C['none'],at('none','The fuel')-C['none']+.6,.07,84);motor(C['rescue']+.1,2.6,.08,76)
bk_=at('taylor','Then both');[tick(bk_+.1+i*.17,3,1100+(i%2)*300) for i in range(10)];swell(bk_,1.6,.06);static(at('lost','and thinks'),.9,.07);whoosh(at('lost','So he turns'),1.2,.5)
W_=at('none','The weather');rainb([(W_,C['rescue'],.35)])
def thunder(a0,g):y=lp(nz(2.6),130)*np.exp(-1.5*X(2.6));put(fx,y/np.abs(y).max(),a0,g)
thunder(W_+.3,.42);[motor(at('none','The fuel')+.6+i*.35,.16,.07,70-i*8) for i in range(3)];thud(at('none','All five')+.6,1.3,46,7);static(at('rescue','It disapp')-.2,1.2,.1);bow(at('rescue','It disapp')+.3,1.4,.014,349,330,4)
scr(at('name','writers')+.1,1.8,.11);thud(at('name','The Bermuda'),1,110,18);tone(at('stories','aliens')+.1,.9,.03,500,760,6);bubbles([(at('stories','even a portal'),C['busy']-.1,.3)]);horn(C['busy']+.8,1.2,.06);thunder(at('busy','with sudden'),.3);gull(C['busy']+.3)
[thud(C['noaa']+.7+i*.3,.7,130,20) for i in range(2)];thud(at('noaa','more often')+.05,1.1,118,15);bell(at('noaa','more often')+.1,79);growl(at('last','The monster')+.1,.9,.1);thud(at('last','The monster')+.75,1.1,112,15)
done('odd')
