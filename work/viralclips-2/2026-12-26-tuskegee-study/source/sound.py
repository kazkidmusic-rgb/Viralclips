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
music(549,'sad',.5,-2)
dr(open=.02,offer=.02,told=.08,watch=.1,pen=.05,forty=.1,family=.07,news=.04,sorry=.01,last=0)
crickets([span('open',.14),span('family',.1)]);birds([span('open',.015)]);scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('offer','news','last')]
[bell(.8+i*.55,[60,64,67,72,67,64][i],.05) for i in range(6)];[crunch(at('open','Government')-.1+i*.33,.3) for i in range(4)];[tick(C['offer']+.4+i*.4,2,2600) for i in range(5)];murmur(at('offer','About six'),1.6,.35)
thud(at('told','But most')+.1,1.1,90,12);page(at('told','But most')+.1,.5);breath(at('told','And nobody')+.4,.06,1.1);scr(C['watch']+.4,2,.12);clock(C['watch']+.1,C['pen']-.1,.5)
bell(C['pen']+.5,76,.05);bell(C['pen']+.75,79,.05);bell(C['pen']+1,84,.05);thud(at('pen','But the men')+.1,1.2,90,14);tick(at('pen','But the men')+.15,3,1500)
[page(C['forty']+.2+i*.145,.3) for i in range(16)];clock(C['forty']+.1,C['family']-.1,.7,.25);gong(C['family']+.2,50,.09);[bell(at('family','Some of')+.2+i*.5,[60,64,67,65,64][i],.045) for i in range(4)]
steps(C['news']+.1,3,.4,.3,90);murmur(at('news','a man')+.2,1.3,.25);page(at('news','Now the')+.05,.7);thud(at('news','Now the')+.4,.8,90,14);thud(at('news','and the study')+.06,1.3,110,14)
murmur(C['sorry']+.1,.8,.2);[bell(C['sorry']+.9+i*.4,[60,64,67,72][i],.05) for i in range(4)];page(C['last']+.4,.4);scr(at('last','to say no'),.5,.25);[bell(at('last','And you have')+.1+i*.3,[60,64,67,72][i],.05) for i in range(4)]
done('sad')
