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
music(545,'sad',.5,-3)
dr(open=.05,men=.03,mission=.03,stuck=.13,sick=.12,walk=.12,hunger=.18,inuit=.07,missing=.08,found=.15,wow=.04,last=.05)
wind([(0,.3),(C['mission'],.05),(C['stuck'],.6),(at('stuck','They wait'),.25),(at('stuck','The ice does'),.9),(C['sick'],.12),(C['walk'],.8),(C['hunger'],.7),(C['inuit'],.4),(at('inuit','They told'),.08),(C['missing'],.03),(at('missing','The ships'),.6),(C['found']-.05,.4),(C['found']+.1,.01),(C['wow'],.2),(C['last'],.3),(C['end'],.05),(D,0)])
waves([span('open',.35),span('men',.3),span('wow',.25)]);gull(1.5);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('mission','walk')];gong(1.1,67,.05);[creak(.8+i*1.5,1,60,90,.35) for i in range(2)]
murmur(C['men']+.1,1.6,.35);gong(C['men']+.2,72,.05);gong(C['men']+.55,72,.05);scr(C['mission']+.8,2,.16)
[creak(C['stuck']+.2+i*.8,1,30+i*4,46,.6) for i in range(3)];crack(C['stuck']+1,.8);crack(at('stuck','The ice does')+.2,.8);[creak(C['sick']+.3+i*1.4,1,40,60,.35) for i in range(3)];gong(C['sick']+.3,50,.09);breath(at('sick','More and')+.2,.08,1.2)
[crunch(C['walk']+.15+i*.36,.5) for i in range(int((C['hunger']-C['walk'])/.36))];creak(at('walk','They try')+.3,1.2,40,60,.5);[crunch(C['hunger']+.1+i*.4,max(.05,.45-i*.09)) for i in range(5)];bow(at('hunger','that some')-.1,1.8,.013,330,311,4)
[crunch(C['inuit']+.2+i*.36,.4) for i in range(5)];fire([(at('inuit','They told'),C['missing'],.25),span('last',.25)]);murmur(C['missing']+.1,2.4,.4);thud(C['missing']+.5,.9,110,16)
S_=at('missing','The ships');[tick(S_+.1+i*.08,1.4,1000) for i in range(int((C['found']-S_-.3)/.08))];bubbles([(C['found'],C['wow'],.12)]);[breath(C['found']+.4+i*1.7,.07,1.2) for i in range(2)];creak(C['found']+1.5,1.4,34,48,.4);bell(C['found']+.3,79,.05);bell(at('found','and two')+.2,81,.05);[bell(C['wow']+.2+i*.3,[74,78,81][i],.05) for i in range(3)]
murmur(C['last']+.2,2,.15)
done('sad')
