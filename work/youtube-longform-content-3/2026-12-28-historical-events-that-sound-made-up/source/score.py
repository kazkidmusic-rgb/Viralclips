"""curious little chamber orchestra for true history: plucked strings, clarinet, glockenspiel and warm bowed strings, half of it as a light waltz. A story starts sparse; when it turns, the whole group plays. The molasses flood is quiet and serious."""
import numpy as np,math
from scipy.signal import butter,sosfilt,oaconvolve,lfilter
SR=48000;pi=np.pi;rng=np.random.default_rng(23)
flt=lambda x,k,*f:sosfilt(butter(2,f if len(f)>1 else f[0],k,fs=SR,output='sos'),x);tm=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12);_m={}
def memo(f):
    def g(*a):
        k=(f.__name__,)+tuple(round(float(x),3) for x in a)
        if k not in _m:_m[k]=f(*a)
        return _m[k]
    return g
@memo
def pizz(m,d=1.1):
    n=int(d*SR);P_=SR/hz(m);N_=int(P_);b=np.zeros(n);b[:N_]=flt(np.random.default_rng(int(m)).uniform(-1,1,N_),'lp',3200);a=np.zeros(N_+2);a[0]=1;g=.990 if m>55 else .994;fr=P_-N_;a[N_]=-g*(1-fr*.5)*.5-g*.0;a[N_+1]=-g*(.5+fr*.25)+0.;x=lfilter([1],a,b);t=tm(d)[:n];x=x*np.exp(-t*2.6)*np.clip((d-t)/.1,0,1)+.5*np.sin(2*pi*hz(m)*t)*np.exp(-t*6);return x/abs(x).max()
@memo
def clar(m,d):t=tm(d);p=2*pi*np.cumsum(hz(m)*(1+.003*np.sin(2*pi*4.8*t)*np.clip((t-.3)*2,0,1)))/SR;x=np.sin(p)+.35*np.sin(3*p)+.14*np.sin(5*p)+.06*np.sin(2*p);return flt(x,'lp',1800)*np.minimum(1,t/.06)*np.clip((d-t)/.12,0,1)
@memo
def glock(m,d=2.2):t=tm(d);f=hz(m);return (np.sin(2*pi*f*t)+.3*np.sin(2*pi*f*2.76*t)*np.exp(-t*9))*np.exp(-t*2.6)*np.minimum(1,t/.003)
@memo
def strings(m,d):
    t=tm(d);x=0
    for i,q in enumerate((.996,1.,1.004)):p=2*pi*np.cumsum(hz(m)*q*(1+.003*np.sin(2*pi*(5.1+.3*i)*t+i)))/SR;x=x+sum(np.sin(k*p+i)/k for k in range(1,7))
    return flt(x,'lp',1300)/3*np.minimum(1,t/.45)*np.clip((d-t)/.6,0,1)
@memo
def timp(m=38,d=1.8):t=tm(d);return np.sin(2*pi*hz(m)*t*(1+.03*np.exp(-t*20)))*np.exp(-t*3)*np.minimum(1,t/.006)
CARDS=['card%d'%n for n in range(10,0,-1)]
REVEAL=dict(card10='washington',card9='fair',card8='scatter',card7='law',card6='tambora',card5='burn',card4='florence',card3='helpers',card2='pickett',card1='unplug')
KEY=[0,2,-3,-5,-2,3,-4,-7,0,-1];BPM=(126,112,132,104,92,96,116,66,120,108);MET=(3,3,4,3,3,4,4,4,3,4)
MAJ=[(48,[64,67,72]),(53,[65,69,72]),(50,[62,65,69]),(55,[62,67,71]),(57,[64,69,72]),(53,[65,69,74]),(55,[65,67,71]),(48,[64,67,72])]
MIN=[(45,[60,64,69]),(50,[62,65,69]),(43,[59,62,67]),(48,[60,64,67]),(41,[60,65,69]),(50,[62,65,71]),(52,[59,64,68]),(45,[60,64,69])]
MEL=[[(0,76,1),(1,79,1),(2,77,.9)],[(0,81,1.8),(2,79,.9)],[(0,77,1),(1,74,1),(2,77,.9)],[(0,79,2.8)],[(0,76,1),(1,81,1),(2,79,.9)],[(0,77,1.8),(2,74,.9)],[(0,71,1),(1,74,1),(2,77,.9)],[(0,76,2.8)]]
MEM=[[(0,72,1),(1,76,1),(2,74,.9)],[(0,77,1.8),(2,76,.9)],[(0,74,1),(1,71,1),(2,74,.9)],[(0,72,2.8)],[(0,69,1),(1,72,1),(2,77,.9)],[(0,74,1.8),(2,71,.9)],[(0,68,1),(1,71,1),(2,76,.9)],[(0,69,2.8)]]
MINOR={3,4,5,7,9}
def make(R,D,N):
    M=np.zeros((N,2));T=dict(zip(R.NAME,R.T0));tt=np.arange(N)/SR;arc=[(0,.8)]
    def put(t,x,g=1.,p=0.):
        i=int(t*SR);j=max(0,-i);i=max(0,i)
        if i<N:x=x[j:j+N-i];M[i:i+len(x),0]+=x*g*math.sqrt((1-p)/2)*1.41;M[i:i+len(x),1]+=x*g*math.sqrt((1+p)/2)*1.41
    def band(a,b,k,bpm,met,full,v=0,mn=False,sad=False):
        q=60/bpm;n=int((b-a)/q+.85);CH=MIN if mn else MAJ;ML=MEM if mn else MEL
        for i in range(n):
            bar=i//met;z=i%met;t=a+i*q+rng.uniform(-.006,.006);L,C=CH[(bar+v)%8]
            if sad:
                if z==0:[put(t,strings(m+k,met*q+.6),.10,-.3+.3*j) for j,m in enumerate([L]+C[:2])]
                if z==0 and full:put(t,clar(C[(bar*2)%3]+k,q*(met-1)),.09,.2)
                continue
            if z==0:put(t,pizz(L-(0 if L>44 else -12)+k),.40 if full else .28,-.1)
            elif met==4 and z==2:put(t,pizz(L+7+k),.26 if full else .16,-.1)
            else:[put(t+.008*j,pizz(m+k),.16 if full else .10,-.3+.3*j) for j,m in enumerate(C)]
            if full and z==0:[put(t,strings(m-(12 if m>66 else 0)+k,met*q+.5),.055,-.35+.35*j) for j,m in enumerate(C)]
            if not full and z==met-1 and bar%2:put(t+q/2,glock(C[bar%3]+12+k),.055,.35)
            if full and z==0:
                for s,m,d in ML[(bar+v)%8]:
                    if t+s*q+d*q<b:(put(t+s*q,glock(m+12+k),.07,.3) if (bar//8)%2 else put(t+s*q,clar(m-12+k,d*q),.12,.22))
    band(.3,T['ten'],0,112,3,False);band(T['ten'],T['card10']-.1,0,126,3,True,0);arc+=[(T['ten']-.2,.75),(T['ten']+.4,1.),(T['card10']-1.4,.9),(T['card10']-.9,1.5),(T['card10']-.1,1.2)]
    for i,c in enumerate(CARDS):
        a=T[c];b=T[REVEAL[c]];e=T[CARDS[i+1]] if i<9 else T['allq'];k=KEY[i];mn=i in MINOR;sad=i==7;put(a+.02,timp(38+k%5),.4)
        for j,m in enumerate((69,72,76,81) if mn else (72,76,79,84)):put(a+.05+.10*j,glock(m+k,3.) if not sad else strings(m-12+k,3.4),.10,-.3+.2*j)
        band(a+1.3,b,k,BPM[i],MET[i],False,i%8,mn,sad);band(b+.03,e-.1,k,BPM[i],MET[i],True,(i*3)%8,mn and i not in(3,9),sad);arc+=[(a,.8),(a+3,.85),(b-.5,.8),(b+.2,1.05),(e-1.4,.95),(e-.9,1.5),(e-.1,1.2)]
    band(T['allq'],D-3.,0,126,3,True,0);[put(D-3.+.10*j,glock(m,2.9),.12,-.3+.2*j) for j,m in enumerate((72,76,79,84))];arc+=[(T['allq'],1.),(D-.8,.8),(D,.5)]
    from base import v,ve
    # the band makes room: the victims, the quiet test of the wire, the pig
    for a,b,lo,hi in((v(71)-.4,v(72)-.2,.25,.7),(v(98)+3.4,v(99)-.05,.3,1.2),(v(78)+4.6,v(79)-.1,.5,1.)):
        arc[:]=[p for p in arc if not a-.95<p[0]<b+.95];lo=max(lo,.5);arc.extend([(a-.9,.8),(a+.2,lo),(b-.5,lo),(b+.9,hi)])
    ir=rng.normal(size=(int(1.5*SR),2))*np.exp(-np.arange(int(1.5*SR))/SR*4.)[:,None];ir/=np.sqrt((ir**2).sum(0));M=M+.34*np.stack([flt(oaconvolve(M[:,c],ir[:,c])[:N],'hp',220) for c in(0,1)],1)
    arc.sort();M*=np.interp(tt,[p[0] for p in arc],[p[1] for p in arc])[:,None];r=np.sqrt((M**2).mean());return (np.tanh(M/r*.42)/.42).astype(np.float32)
