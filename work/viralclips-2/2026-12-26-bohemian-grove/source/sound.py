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
music(552,'dark',.5,0)
dr(open=.12,name=.1,owl=.19,burn=.17,sneak=.12,footage=.12,theories=.1,theatre=.02,care=.03,claims=.04,last=.08)
S2=at('footage','The video')
crickets([span('open',.12),span('name',.1),span('owl',.08),span('sneak',.12),(C['footage'],S2,.1)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('theories','claims')]
def hoot(a,g=.09):
    for k,d in((0,.28),(.42,.16),(.62,.6)):
        x=X(d);put(fx,(np.sin(2*np.pi*(330-20*x/d)*x)+.25*np.sin(2*np.pi*(660-40*x/d)*x))*np.sin(np.linspace(0,np.pi,len(x))),a+k,g)
hoot(1.4);hoot(at('owl','stands a giant'),.12);hoot(at('last','and a giant'),.09);fire([span('name',.2),span('owl',.35),span('burn',.8),(C['sneak'],C['footage'],.12),(C['footage'],S2,.25),(at('care','They burn'),at('care','and the holiday'),.6)])
[crunch(.9+i*.4,.3) for i in range(7)];[crunch(C['sneak']+.2+i*.42,.35) for i in range(5)];murmur(at('name','Outsiders')+.1,1.2,.3)
a=C['owl']+.2
while a<C['sneak']:thud(a,.85,50,7);a+=.95
swell(at('owl','stands a giant')-.5,1.8,.07);whoosh(C['burn']+.4,1.2,.3);breath(C['sneak']+.6,.07,1.3);tick(at('sneak','with a hidden')+.1,3,1500);[tick(S2+i*.18,2.4,1700+i*100) for i in range(7)]
murmur(at('theories','Is it a cult'),.9,.25);murmur(at('theories','Is it a sac'),.9,.25);applause(C['theatre']+1.2,1.6,.2);thud(at('theatre','Its name')+.15,.7,130,18);birds([(at('care','and the holiday'),C['claims'],.05)])
thud(C['claims']+.4,.9,120,16);thud(at('claims','The fire')+.4,.9,120,16);thud(at('claims','But there')+.4,1.2,110,14);creak(at('last','closed'),.6,50,80,.4);thud(at('last','closed')+.5,1.1,70,10);murmur(at('last','Of course'),1.6,.25)
done('dark')
