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
music(558,'dark',.35,0)
dr(open=.15,dare=.08,story=.25,women=.08,spread=.1,test=.05,dark=.26,brain=.05,last=.28)
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('women','test')]
for q0,q1 in((at('open','She lights'),C['dare']),(C['story'],C['women']),(C['dark'],C['brain']),(C['last'],C['end']-.4)):
    tt=q0+.5
    while tt<q1:drip(tt,.12);tt+=1.43
steps(C['open']+.3,4,.38,.4,85);creak(C['open']+.8,1,34,58,.4);tick(at('open','She lights')+.45,3,900);murmur(C['dare']+.1,2.8,.28);breath(C['story']+.2,.08,1.1)
def says(a,g=.3):whisper(a,.7,g);tone(a+.08,.32,g*.05,235,205)
Q=at('story','Bloody Mary');[says(Q+.1+i*1.0,.45+i*.05) for i in range(3)];swell(at('story','a face appears')-.4,2.2,.14);bow(at('story','a face appears')+.2,2,.022,311,294,5)
[thud(C['women']+.25+i*.4,.8,130,16) for i in range(3)];murmur(C['spread']+.3,1.8,.2);whisper(C['spread']+.5,1.2,.3);[tick(at('spread','and on the')+i*.12,2.4,1700+i*90) for i in range(7)];scr(at('test','Not the')+.15,.4,.3)
[breath(C['dark']+.6+i*1.5,.07+.008*i,1.3) for i in range(4)];hb=C['dark']+.4
while hb<C['brain']-.4:thud(hb,.7,48,9);thud(hb+.22,.45,44,9);hb+=1.05
bow(at('dark','becomes a')-.6,2.4,.014,294,277,5);bell(at('brain','and fills')+.6,74,.05);creak(C['last']+.3,1.5,28,52,.6);swell(C['last']+1.6,1.6,.08)
done('dark')
