"""music for ten true animal stories. No plucked strings. Reed, flute and bells where a story is light; low bowed strings, horn, glass and a slow pulse where it is tense, sad or unsolved. Written for this video."""
import numpy as np,math
from scipy.signal import butter,sosfilt,oaconvolve,lfilter
SR=48000;pi=np.pi;rng=np.random.default_rng(616);_m={}
flt=lambda x,k,*f:sosfilt(butter(2,f if len(f)>1 else f[0],k,fs=SR,output='sos'),x);tm=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12)
ed_=lambda t,d,a,r:np.minimum(1,t/a)*np.clip((d-t)/r,0,1)
def memo(f):
    def g(*a):
        k=(f.__name__,)+tuple(round(float(x),3) for x in a)
        if k not in _m:_m[k]=f(*a)
        return _m[k]
    return g
@memo
def cello(m,d):
    """bowed low string, soft start, no plucked attack"""
    t=tm(d);x=0
    for i,q in enumerate((.997,1.003)):p=2*pi*np.cumsum(hz(m)*q*(1+.0025*np.sin(2*pi*4.9*t+i)))/SR;x=x+sum(np.sin(k*p+i)/k for k in range(1,8))
    return flt(x,'lp',620)/2*ed_(t,d,.09,.22)
@memo
def trem(m,d):
    """high strings that tremble softly and swell"""
    t=tm(d);x=0
    for i,q in enumerate((.996,1.,1.005)):p=2*pi*hz(m)*q*t;x=x+sum(np.sin(k*p+i*1.7)/k for k in range(1,5))
    return flt(x,'lp',2300)/3*(.62+.38*np.sin(2*pi*9.5*t+.6))*np.sin(pi*np.clip(t/d,0,1))**1.3
@memo
def glass(m,d):t=tm(d);p=2*pi*np.cumsum(hz(m)*(1+.0015*np.sin(2*pi*.7*t)))/SR;return (np.sin(p)+.12*np.sin(2.01*p))*np.sin(pi*np.clip(t/d,0,1))
@memo
def heart(k=0):
    """a slow, deep pulse"""
    t=tm(.55);return np.sin(2*pi*np.cumsum(44+26*np.exp(-t*26))/SR)*np.exp(-t*9)*np.minimum(1,t/.012)*(1. if k==0 else .6)
@memo
def reed(m,d):t=tm(d);p=2*pi*hz(m)*t;return flt(sum(np.sin(k*p)/k**1.2 for k in(1,3,5,7)),'lp',1100)*ed_(t,d,.14,.3)
@memo
def horn(m,d):t=tm(d);p=2*pi*hz(m)*t;return flt(np.sin(p)+.45*np.sin(2*p)+.2*np.sin(3*p)+.08*np.sin(4*p),'lp',900)*ed_(t,d,.18,.4)*.8
@memo
def flute(m,d):t=tm(d);p=2*pi*np.cumsum(hz(m)*(1+.004*np.sin(2*pi*4.6*t)*np.clip(t*2-.5,0,1)))/SR;w=flt(np.random.default_rng(int(m)).normal(size=len(t)),'bp',hz(m)*.9,hz(m)*1.8);return (np.sin(p)+.18*np.sin(2*p)+.05*np.sin(3*p)+.05*w)*ed_(t,d,.09,.18)
@memo
def fiddle(m,d):
    t=tm(d);x=0
    for i,q in enumerate((.998,1.002)):p=2*pi*np.cumsum(hz(m)*q*(1+.004*np.sin(2*pi*5.3*t+i)*np.clip(t*3-.5,0,1)))/SR;x=x+sum(np.sin(k*p+i)/k for k in range(1,6))
    return flt(x,'lp',2000)/2.2*ed_(t,d,.10,.16)
@memo
def strings(m,d):
    t=tm(d);x=0
    for i,q in enumerate((.996,1.,1.004)):p=2*pi*np.cumsum(hz(m)*q*(1+.002*np.sin(2*pi*(4.7+.3*i)*t+i)))/SR;x=x+sum(np.sin(k*p+i)/k for k in range(1,6))
    return flt(x,'lp',900)/3*ed_(t,d,min(1.,d*.3),min(1.2,d*.35))
@memo
def bells(m,d=2.8):t=tm(d);f=hz(m);return (np.sin(2*pi*f*t)+.3*np.sin(2*pi*f*2.76*t)*np.exp(-t*7))*np.exp(-t*2.)*np.minimum(1,t/.006)
@memo
def piano(m,d=3.6):t=tm(d);f=hz(m);return sum(a*np.sin(2*pi*f*k*t)*np.exp(-t*(.8+.7*k)) for k,a in((1,1.),(2,.35),(3,.12),(4,.05)))*np.minimum(1,t/.012)*np.clip((d-t)/.3,0,1)
@memo
def organ(m,d):t=tm(d);f=hz(m);return sum(a*np.sin(2*pi*f*k*t*(1+.0012*(k>1))) for k,a in((1,1.),(2,.5),(3,.28),(4,.2)))*ed_(t,d,.04,.08)*(1+.10*np.sin(2*pi*5.6*t))*.6
@memo
def bass(m,d=1.6):t=tm(d);return (np.sin(2*pi*hz(m)*t)+.25*np.sin(4*pi*hz(m)*t))*np.exp(-t*.8)*np.minimum(1,t/.10)*np.clip((d-t)/.2,0,1)
@memo
def clockt(k):t=tm(.12);return (np.sin(2*pi*(950 if k else 760)*t)+.3*flt(np.random.default_rng(5).normal(size=len(t)),'bp',900,2600))*np.exp(-t*60)*np.minimum(1,t/.002)
CARDS=['card%d'%n for n in range(10,0,-1)]
MAJ=[(48,[55,60,64]),(41,[57,60,65]),(43,[55,59,62]),(45,[57,60,64]),(50,[57,62,65]),(43,[55,59,65]),(48,[55,60,64]),(43,[55,59,62])]
MIN=[(38,[57,62,65]),(46,[58,62,65]),(41,[57,60,65]),(45,[57,61,64]),(43,[58,62,67]),(38,[57,62,65]),(46,[58,62,65]),(45,[57,60,64])]
#        colour, key, bpm, beats, minor, leading notes (beat, note of the chord, length), pulse 0..1
P=dict(card10=('reed',2,92,3,0,[(0,0,.5),(1,1,.4),(2,2,.4)],0),card9=('glassy',-1,80,4,1,[(0,2,1.4),(2,0,1.)],.3),card8=('horn',3,60,4,0,[(0,1,2.),(2.5,2,1.2)],0),card7=('flute',0,58,3,1,[(0,2,1.4),(2,1,.9)],0),card6=('cello',-2,52,4,1,[(0,0,1.8),(2,1,1.6)],0),
 card5=('march',5,96,4,0,[(0,0,.5),(1,2,.4),(2,1,.5),(3,2,.4)],0),card4=('watch',2,72,4,1,[(0,0,.8),(2.5,1,.7)],.7),card3=('cold',-3,54,4,1,[(1,2,2.),(3,1,1.4)],.25),card2=('deep',1,58,4,1,[(0,0,1.6),(2,2,1.4)],.6),card1=('climb',0,76,4,1,[(0,0,.5),(1,1,.5),(2,2,.5),(3,1,.5)],.5))
def make(R,D,N):
    M=np.zeros((N,2));T=dict(zip(R.NAME,R.T0));tt=np.arange(N)/SR;arc=[(0,.9)]
    from base import v,ve,wd
    def put(t,x,g=1.,p=0.):
        i=int(t*SR);j=max(0,-i);i=max(0,i)
        if i<N:x=x[j:j+N-i];M[i:i+len(x),0]+=x*g*math.sqrt((1-p)/2)*1.41;M[i:i+len(x),1]+=x*g*math.sqrt((1+p)/2)*1.41
    def part(a,b,n,key,bpm,met,mn,pat,beat=0.,up=False):
        q=60/bpm;t=a;bar=0;S=MIN if mn else MAJ;d=met*q
        while t<b-1.:
            L,C=S[bar%8];k=key+(2 if up and bar>=8 else 0);L+=k;C=[x+k for x in C];late=bar>=4;room=min(d+1.2,b-t+1.);low=L if L>38 else L+12
            for j,m in enumerate(C):put(t,strings(m,room),.07*(1.1 if late else .85),-.35+.35*j)
            put(t,bass(low,2.),.18);dn=min(d*1.5,max(.6,b-t))
            if beat and (late or beat>.4):put(t,heart(),.42*beat);put(t+.3,heart(1),.42*beat)
            if n=='glassy' and bar%2==0:put(t+q,glass(C[1]+24,dn),.045,-.3)
            if n in('watch','deep','climb') and bar%4==2:put(t,trem(C[2]+12,dn),.09,.3)
            if n=='cold':put(t,glass(C[2]+12,dn),.05,.25)
            if n=='cello' and bar%4==3:put(t+q,horn(C[0],2*q),.06,-.3)
            if n=='march':[put(t+z*q,clockt(z%2),.03,.2) for z in range(met)]
            for be,i,le in pat:
                s=t+be*q+float(rng.uniform(-.008,.008));m=C[i];le=le*q
                if s>b-.6 or (bar%8==7 and be>1):continue
                if n=='reed':put(s,reed(m,le),.085,.2);bar%4>1 and be==2 and put(s+.5*q,flute(m+12,.45*q),.06,-.3)
                elif n=='glassy':put(s,reed(m-12,le),.09,-.2+.3*i)
                elif n=='horn':put(s,horn(m,le),.10,-.2);late and be==0 and put(s+q,piano(m+12,2.6),.07,.3)
                elif n=='flute':bar%4!=3 and put(s,flute(m+12,le),.085,.2)
                elif n=='cello':put(s,cello(m-12,le),.13,.2-.2*i)
                elif n=='march':put(s,reed(m,le),.07,-.2);be in(0,2) and put(s,horn(m-12 if m>62 else m,le),.08,.2)
                elif n=='watch':put(s,cello(m-12,le),.14,.2);late and be==0 and put(s+q,reed(C[2],.5*q),.05,-.35)
                elif n=='cold':put(s,horn(m,le),.075,-.2)
                elif n=='deep':put(s,cello(m-12,le),.13,-.1)
                elif n=='climb':put(s,cello(m-12,le),.12,.2-.1*be)
            t+=d;bar+=1
    part(.2,T['ten0'],'climb',0,72,4,1,[(0,0,.6),(2,1,.6)],.6);put(1.6,trem(76,5.),.10,.3);part(T['ten0'],T['card10'],'reed',2,88,3,0,P['card10'][5])
    for i,c in enumerate(CARDS):
        a=T[c];b=T[CARDS[i+1]] if i<9 else T['worked1'];n,k,bp,me,mn,pa,be=P[c]
        for j,m in enumerate((57,60,64)):put(a+.05,strings(m+k,3.2),.09,-.3+.3*j)
        put(a+.05,bass(45+k,2.6),.28);put(a+.35,bells(81+k),.05,.3)
        # a story that turns: the colour turns with it
        z={'card8':[('sick8','cello',1),('zoo8','horn',0),('track8','cold',1)],'card2':[('back2','glassy',1)],'card6':[('turn6','flute',0)],'card3':[('coast3','cello',1)]}.get(c,[])
        cuts=[(a+1.6,n,mn)]+[(T[x],y,w_) for x,y,w_ in z]+[(b,None,0)]
        for (s0,n0,m0),(s1,_,_) in zip(cuts,cuts[1:]):part(s0,s1,n0,k,bp,me,m0,pa if n0==n else [(0,1,1.8),(2 if me>3 else 1.5,2,1.2)],be if n0==n else 0.,n=='climb')
        arc+=[(a-1.2,.9),(a,1.05),(a+2.5,.95)]
    part(T['worked1'],D-3.,'horn',3,66,4,0,[(0,1,1.8),(2,2,1.4)]);[put(D-3.4+.12*j,strings(m,3.3),.10,-.2+.2*j) for j,m in enumerate((51,58,63,67))]
    for z,m_ in((wd(16,"he wasn't"),76),(wd(35,'Nobody knows') if 0 else v(83)+.2,77),(v(72)+.8,76),(v(97)+.2,79)):
        put(z-2.2,trem(m_,2.9),.13,.2);put(z,heart(),.36);arc=[p for p in arc if not z-3<p[0]<z+2]+[(z-2.6,.9),(z-1.2,.66),(z-.2,.66),(z+1.1,.95)]
    # room for the words where a story is sad or stays open
    for a,b,lo in((T['unk8'],ve(35),.7),(v(53),ve(53),.75),(T['sea79'],ve(79)+.3,.6),(T['guess2'],ve(89),.75)):arc=[p for p in arc if not a-1<p[0]<b+1];arc+=[(a-1.,.9),(a+.4,lo),(b-.4,lo),(b+1.,.95)]
    ir=rng.normal(size=(int(2*SR),2))*np.exp(-np.arange(int(2*SR))/SR*3.)[:,None];ir/=np.sqrt((ir**2).sum(0));M=M+.40*np.stack([flt(oaconvolve(M[:,c],ir[:,c])[:N],'hp',200) for c in(0,1)],1)
    arc.sort();M*=np.interp(tt,[p[0] for p in arc],[p[1] for p in arc])[:,None];r=np.sqrt((M**2).mean());return (np.tanh(M/r*.42)/.42).astype(np.float32)
