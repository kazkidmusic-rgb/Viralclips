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
music(561,'dark',.42,2)
dr(open=.17,distress=.13,rescue=.24,explode=.2,theories=.15,but=.05,versions=.05,developed=.07,last=.18)
waves([span('open',.4),span('rescue',.3),span('explode',.3),span('last',.35)]);wind([(0,.3),(C['distress'],.06),(C['rescue'],.35),(C['explode'],.25),(C['theories'],.05),(C['but'],.01),(C['last'],.3),(C['end'],.01),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('but','versions','developed')];horn(1.2,2.2,.09,82);creak(C['open']+3,1.1,24,36,.4)
A=at('distress','All officers');morse(C['distress']+.15,'... --- ...',.05);static(C['distress']+.05,.4,.07);static(A-.1,.5,.1);swell(A,1.8,.09);morse(at('distress','I die')-.1,'.. -.. .. .',.04);bow(at('distress','I die')+.2,2,.016,277,262,5)
motor(C['rescue']+.1,1.8,.05,60);steps(at('rescue','Sailors')+.1,4,.35,.4,95);Q=at('rescue','The deck');[(creak(Q+.1+i*.9,.6,40+i*5,60,.4),steps(Q+.3+i*.9,1,.5,.35)) for i in range(3)];breath(Q+1,.08,1.3)
rev(C['explode']+.1,1.4,.16);steps(at('explode','They run'),6,.2,.5,95);boom(at('explode','and the ship')+.7,.9);[thud(at('theories',w)+.05,1,120,15) for w in('Poison','Ghosts','Pirates')];whisper(at('theories','Ghosts')+.2,1.2,.3)
[page(C['but']+.3+i*1.2,.4) for i in range(3)];thud(at('but','But no such')+.05,1.2,112,15);[page(C['versions']+.2+i*.5,.6) for i in range(2)];tick(at('versions','One puts')+.1,2.6,900);tick(at('versions','Another')+.1,2.6,900)
[page(C['developed']+.4+i*.55,.35) for i in range(5)];murmur(C['developed']+.3,3,.18);horn(C['last']+.3,1.8,.07,78);page(at('last','It was always')+.3,.7)
done('dark')
