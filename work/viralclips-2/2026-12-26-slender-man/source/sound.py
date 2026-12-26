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
music(554,'dark',.38,0)
dr(open=.19,contest=.05,maker=.1,caption=.12,name=.28,others=.08,soon=.12,someone=.22,invented=.02,last=.2)
wind([(0,.35),(C['contest'],.03),(C['caption'],.05),(C['name']-.1,.08),(C['name']+.3,.5),(C['others'],.04),(C['last'],.3),(C['end'],.02),(D,0)])
scr(0,1.1,.09);[scr(C[k],.35,.045) for k in('contest','caption','soon')];swell(at('open','He is tall')-.6,2.4,.12);bow(at('open','He is tall')+.6,2.2,.02,311,294,5);typew(C['contest']+.3,10,.13,.25);bell(at('contest','for an online')+.1,76,.05)
page(C['maker']+.2,.5);scr(at('maker','He adds'),1.4,.26);bow(at('maker','He adds')+.6,1.6,.016,277,262,5);typew(C['caption']+.4,24,.105,.35);thud(at('caption','Like a real')+.3,1,120,14);crack(C['name']+.15,.8);swell(C['name']+.3,2,.14);bow(C['name']+.7,2,.022,233,220,5);thud(at('name','Slender Man')+.05,1.3,46,6)
typew(C['others']+.2,20,.12,.2);[tick(at('others',w)+.05,3,1500+i*200) for i,w in enumerate(('They make','New stories','Even games'))];scr(C['soon']+.2,2.3,.2);thud(at('soon','So it seems')+.1,1,115,15);swell(C['someone']+.3,2.2,.09);breath(at('someone','They do not'),.08,1.4);whisper(at('someone','They do not')+.4,1.3,.3)
scr(C['invented'],1.5,.26);thud(C['invented']+1.55,1.3,110,14);crack(C['last']+.5,.5);swell(C['last']+.8,2,.09);breath(C['last']+2.2,.06,1.3);static(at('last','needed the internet')+.85,.3,.08)
done('dark')
