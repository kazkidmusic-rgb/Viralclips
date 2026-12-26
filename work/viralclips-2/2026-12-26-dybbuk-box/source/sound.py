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
music(559,'dark',.42,2)
dr(open=.08,claimed=.19,owners=.2,name=.27,passed=.1,fans=.16,then=.04,real=.05,example=.12,last=.2)
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('then','example')];murmur(.6,1.6,.2);tick(at('open','online')+.05,3.2,1200);bell(at('open','online')+.1,76,.05)
O=at('claimed','He says');creak(O,1.5,30,60,.7);whisper(O+.9,1.4,.4);swell(O+.6,1.8,.1);tick(C['owners']+.3,2,900);[tick(C['owners']+.3+i*.3,1.6,900) for i in range(4)];NM=at('owners','People get');breath(NM+.1,.09,1);whisper(NM+.3,1.2,.4);swell(NM,1.5,.09);crack(at('owners','Bad things')+.5,.7);breath(at('owners','Bad things')+.6,.07,1.2)
[creak(C['name']+.2+i*1.1,.9,28,54,.5) for i in range(2)];thud(at('name','as the Dybbuk')+.05,1.3,46,6);page(at('name','In old'),.6);whisper(at('name','In old')+.8,1.4,.3);[thud(C['passed']+.4+i*.9,.9,90-i*9,14) for i in range(4)]
crowdQ=C['fans'];murmur(crowdQ+.2,2.6,.25);whisper(at('fans','And a museum')+.8,1.2,.3);murmur(C['then']+.2,1.6,.18);thud(at('then','He made')+.1,1.2,112,15);rev(C['real']+.1,1.2,.14);tick(C['real']+1.35,2.4,700);thud(C['real']+1.3,.7,150,22)
swell(at('example','can change'),1.6,.1);whisper(at('example','can change')+.3,1.4,.35);creak(at('last','But would')+.4,1.8,26,48,.7);breath(at('last','But would')+.6,.07,1.2)
done('dark')
