"""quiet suspense for ten true cases, version 2: no plucked strings anywhere. Low bowed strings, a slow deep pulse, trembling high strings before a reveal, horn, wooden flute, low reed, glass tones and rain, clock, ice, piano alone, and a fairground organ only at the funhouse. Written for this video."""
import numpy as np,math
from scipy.signal import butter,sosfilt,oaconvolve,lfilter
SR=48000;pi=np.pi;rng=np.random.default_rng(614);_m={}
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
MIN=[(45,[57,60,64]),(41,[57,60,65]),(43,[55,59,62]),(40,[56,59,64]),(45,[57,60,64]),(38,[57,62,65]),(41,[57,60,65]),(40,[56,59,62])]
MAJ=[(48,[55,60,64]),(45,[57,60,64]),(41,[57,60,65]),(43,[55,59,62]),(48,[55,60,64]),(40,[55,59,64]),(41,[57,60,65]),(43,[55,59,62])]
#       number: sound, key, bpm, metre, minor, pattern of the leading notes (beat, chord note, length)
P=dict(card10=('cello',2,66,4,1,[(0,0),(1,0),(2,1),(3,0)]),card9=('horn',-2,60,4,1,[(0,2),(2,1)]),card8=('siren',0,72,4,1,[(0,0),(.5,0),(1,0),(1.5,0),(2,0),(2.5,0),(3,0),(3.5,0)]),card7=('flute',-4,66,3,1,[(0,2),(1.5,1),(2.25,2)]),card6=('reed',1,58,4,1,[(0,0),(1.5,1),(2.5,0)]),card5=('bells',0,76,3,1,[(0,2),(1,1),(2,0)]),card4=('clock',-3,60,4,1,[(0,0),(2.5,0)]),card3=('ice',-1,54,4,1,[(1,2),(3,1)]),card2=('piano',-3,56,4,1,[(0,0),(1,1),(2,2),(3,1)]),card1=('organ',0,88,3,1,[(0,0),(1,1),(1,2),(2,1),(2,2)]))
def make(R,D,N):
    M=np.zeros((N,2));T=dict(zip(R.NAME,R.T0));tt=np.arange(N)/SR;arc=[(0,.9)]
    from base import v,ve,wd
    def put(t,x,g=1.,p=0.):
        i=int(t*SR);j=max(0,-i);i=max(0,i)
        if i<N:x=x[j:j+N-i];M[i:i+len(x),0]+=x*g*math.sqrt((1-p)/2)*1.41;M[i:i+len(x),1]+=x*g*math.sqrt((1+p)/2)*1.41
    def part(a,b,n,key,bpm,met,mn,pat,slow=0.):
        q0=60/bpm;t=a;bar=0;S=MIN if mn else MAJ
        while t<b-1.:
            q=q0*(1+slow*max(0,(t-a)/(b-a)-.35)*1.4);d=met*q;L,C=S[bar%8];L+=key;C=[x+key for x in C];late=bar>=4;room=min(d+1.2,b-t+1.)
            for j,m in enumerate(C[:2] if n in('piano',) else C):put(t,strings(m,room),(.05 if n in('piano','organ') else .075)*(1.15 if late else .85),-.35+.35*j)
            put(t,bass(L if L>38 else L+12,2.),.20 if n!='piano' else .08)
            for be,i in pat:
                s=t+be*q+float(rng.uniform(-.008,.008));m=C[i]
                if s>b-.6:continue
                if n=='cello':put(s,cello(m-12,.8*q),.17,.2-.1*be);be==0 and (put(s,heart(),.30),put(s+.32,heart(1),.30));be==0 and bar%4==2 and put(s,trem(C[2]+12,min(d*1.6,b-s)),.11,-.3)
                elif n=='horn':(bar%2==0 or late) and put(s,horn(m-(0 if i<2 else 0),1.8*q),.13,-.2)
                elif n=='siren':put(s,heart(int(be%1>0)),.34);be==0 and put(s,cello(L if L>38 else L+12,.9*d),.13);be==0 and late and bar%2==0 and put(s,trem(C[bar%3]+12,min(d*1.8,b-s)),.12,.3)
                elif n=='flute':(bar%4!=3) and put(s,flute(m+12,1.3*q),.10,.2)
                elif n=='reed':put(s,reed(m-12,1.1*q),.10,.25);be==0 and bar%2==1 and put(s,glass(C[1]+24,min(d*1.5,b-s)),.045,-.3)
                elif n=='bells':put(s,bells(m+24),.055,-.4+.4*i);be==0 and bar%2==0 and put(s,glass(m+12,min(d*1.6,b-s)),.05,.2)
                elif n=='clock':[put(t+z*q,clockt(z%2),.07,.3-.6*(z%2)) for z in range(met)] if be==0 else None;put(s,bass(L if L>38 else L+12,1.2),.20);late and be==0 and bar%2==0 and put(s,trem(C[2]+12,min(d*1.7,b-s)),.12,.3)
                elif n=='ice':put(s,bells(m+24,3.4),.045,.5-.5*i);late and be==1 and put(s,horn(C[0],2.4*q),.07,-.3)
                elif n=='piano':put(s,piano(m+(12 if bar%4==2 else 0)),.20,-.1+.1*i)
                elif n=='organ':put(s,organ(m+12,.7*q),.055,-.2+.2*i) if bar<10 else put(s,piano(m+(0 if i else 0)),.17,.1*i-.1)
            t+=d;bar+=1
    part(.2,T['tenreal'],'cello',0,58,4,1,[(0,0),(2,0)]);[put(t_,trem(m_,d_),g_,p_) for t_,m_,d_,g_,p_ in((1.5,76,6.,.10,.3),(T['number1']-2.4,77,4.6,.15,-.2))];part(T['tenreal'],T['card10'],'cello',0,72,4,1,P['card10'][5])
    for i,c in enumerate(CARDS):
        a=T[c];b=T[CARDS[i+1]] if i<9 else T['shelf10'];n,k,bp,me,mn,pa=P[c]
        for j,m in enumerate((57,60,64)):put(a+.05,strings(m+k,3.2),.09,-.3+.3*j)
        put(a+.05,bass(45+k,2.6),.30);put(a+.35,bells(81+k),.06,.3);part(a+1.6,b,n,k,bp,me,mn,pa,.55 if n=='organ' else 0.)
        arc+=[(a-1.2,.9),(a,1.05),(a+2.5,.95)]
    part(T['shelf10'],D-3.,'ending',0,60,4,1,[]);[put(D-3.4+.12*j,strings(m,3.3),.10,-.2+.2*j) for j,m in enumerate((45,57,60,64))]
    # the moment before something is revealed: the music steps back slowly, a soft trembling string leads to it
    for z,m_ in((wd(50,'was red'),76),(wd(61,'a figure'),77),(wd(71,'was gone'),76),(wd(76,'and saw'),79),(wd(97,'Elmer'),76)):
        put(z-2.2,trem(m_,2.9),.15,.2);put(z,heart(),.42);arc=[p for p in arc if not z-3<p[0]<z+2]+[(z-2.6,.9),(z-1.2,.62),(z-.2,.62),(z+1.1,.95)]
    # room for the words: they realise it is a person, the graves, the last burial
    for a,b,lo in((v(92)+1.5,v(94)-.3,.55),(v(85)-.2,v(88)+2.5,.6),(v(101)-.2,ve(102),.75)):arc=[p for p in arc if not a-1<p[0]<b+1];arc+=[(a-1.,.9),(a+.4,lo),(b-.4,lo),(b+1.,.95)]
    ir=rng.normal(size=(int(2*SR),2))*np.exp(-np.arange(int(2*SR))/SR*3.)[:,None];ir/=np.sqrt((ir**2).sum(0));M=M+.40*np.stack([flt(oaconvolve(M[:,c],ir[:,c])[:N],'hp',200) for c in(0,1)],1)
    arc.sort();M*=np.interp(tt,[p[0] for p in arc],[p[1] for p in arc])[:,None];r=np.sqrt((M**2).mean());return (np.tanh(M/r*.42)/.42).astype(np.float32)
