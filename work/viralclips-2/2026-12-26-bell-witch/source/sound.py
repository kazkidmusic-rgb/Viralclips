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
music(557,'dark',.38,2)
dr(open=.14,noises=.19,focus=.27,voice=.3,died=.15,name=.28,spread=.07,but=.05,verify=.05,last=.2)
V=at('open','The Bell');Q=at('noises','the knocking')
wind([(0,.4),(V,.05),(C['noises'],.08),(C['focus'],.2),(C['voice'],.35),(C['died'],.12),(C['name'],.35),(C['spread'],.02),(C['last'],.42),(C['end'],.02),(D,0)]);crickets([(.5,V,.06)]);birds([(V,C['noises'],.04)]);murmur(V+.2,1.8,.18)
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('but','verify')]
knock(Q,3,1.1,.36);knock(at('noises','On the doors'),3,.9,.32);knock(at('noises','On the walls'),4,1.1,.28);nails(at('noises','On the walls')+.7,.5,.12);whisper(at('noises','But nobody')+.1,1.4,.45);breath(at('noises','But nobody')+.6,.06,1.2)
creak(C['focus']+.3,1.1,42,70,.6);whoosh(C['focus']+.9,1.6,.4);nails(C['focus']+1.6,.8,.12);breath(C['focus']+2.4,.07,1.3);[whisper(C['voice']+.1+i*.6,.9,.45) for i in range(5)];swell(C['voice']+.3,2.2,.12);thud(at('voice','it hates')+.05,1.2,46,6)
P_=at('died','And people say');bell(C['died']+.5,55,.08);whoosh(P_-.12,.3,.45);whisper(P_+.4,1.4,.35);[whisper(C['name']+.1+i*.55,.9,.35) for i in range(3)];swell(C['name']+.2,1.8,.11);thud(at('name','the Bell Witch')+.05,1.2,46,6);[murmur(C['spread']+i*.4,.8,.2) for i in range(5)]
page(C['but']+.3,.5);thud(at('but','is from')+.05,1,120,14);scr(at('but','That is'),1,.2);page(C['verify']+.3,.5);thud(at('verify','what really')+.45,1.1,112,15);whisper(C['last']+.6,1.6,.35);whoosh(at('last','sleep in')+1.2,.3,.4);knock(at('last','sleep in')+1.7,3,.7,.42)
done('dark')
