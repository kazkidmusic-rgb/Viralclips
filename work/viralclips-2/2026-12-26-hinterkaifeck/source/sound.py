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
music(543,'dark',.42,-5)
ALI.update({'had any':'up in the'})
dr(open=.15,prints=.17,attic=.24,look=.25,neigh=.06,maid=.2,school=.07,found=.18,remained=.26,suspects=.07,last=.24)
wind([(0,.4),(C['prints'],.6),(C['attic'],.3),(C['look'],.35),(C['neigh'],.04),(C['maid'],.6),(C['school'],.05),(C['found'],.5),(C['remained'],.6),(C['suspects'],.03),(C['last'],.35),(C['end'],.03),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('school','suspects')];creak(at('open','It is called'),.6,60,95,.3);[crunch(C['prints']+.1+i*.25,.6) for i in range(15)];swell(at('prints','But none')+.1,1.6,.07);a1=C['attic']
[(thud(a1+.1+i*.72,1.2,50,8),creak(a1+.18+i*.72,.5,40+i*5,58+i*4,.6)) for i in range(3)]
[creak(C['look']+.1+i*.35,.3,50+i*8,70+i*8,.5) for i in range(3)];breath(C['look']+1.2,.13,1.2);bow(at('look','Nobody')+.1,1.6,.016,392,372,5);fire([span('neigh',.2)]);murmur(C['neigh']+.2,2,.3);thud(at('neigh','But he')+.1,1,112,16)
[crunch(C['maid']+.1+i*.3,.4) for i in range(6)];M1=at('maid','That same');[tick(M1+.6+i*.5,2.6,700) for i in range(2)];gong(at('maid','all six'),45,.13);bow(M1+.3,2,.014,349,330,4)
clock(C['school']+.1,at('school','The family')-.1,.7);gong(at('school','The family')+.1,62,.08);gong(at('school','The family')+1,62,.06);creak(C['found']+.4,1.3,45,80,.6);[crunch(C['found']+.1+i*.3,.4) for i in range(4)];swell(at('found','They find')-.3,1.4,.08);thud(at('found','They find')+.3,1.3,46,7)
M=at('remained','may have');creak(M-.6,1,38,52,.6);whisper(M+.4,1.5,.25);thud(M+.3,1.3,44,6);swell(M+.2,2.2,.08)
[tick(C['suspects']+.1+i*.16,2.4,900) for i in range(8)];thud(at('suspects','No one')+.62,1.2,115,16)
H=at('last','up in the');[(thud(C['last']+.3+i*.8,.9,48,8),creak(C['last']+.4+i*.8,.5,40,55,.4)) for i in range(4)];breath(H+.1,.18,1.1);nails(H+.7,1,.1);bow(H+.6,1.5,.018,440,415,5)
done('dark')
