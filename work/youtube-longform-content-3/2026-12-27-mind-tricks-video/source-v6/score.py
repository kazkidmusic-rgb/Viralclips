"""relaxed background: warm electric piano, a soft round bass, a quiet shaker and now and then a few notes. Same easy pulse all the way, no drones, no hits, no build-ups"""
import numpy as np,math
from scipy.signal import butter,sosfilt,oaconvolve
SR=48000;pi=np.pi;rng=np.random.default_rng(5)
flt=lambda x,k,*f:sosfilt(butter(2,f if len(f)>1 else f[0],k,fs=SR,output='sos'),x);tm=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12)
def ep(m,d,g=1.):
    t=tm(d+.5);f=hz(m);e=np.minimum(1,t/.012)*np.exp(-t*(.55+.004*(m-50)))*np.clip((d+.5-t)/.5,0,1)
    return g*e*(np.sin(2*pi*f*t+.55*np.exp(-t*3.)*np.sin(2*pi*f*2*t))+.16*np.sin(2*pi*f*2*t)*np.exp(-t*2)+.03*np.sin(2*pi*f*7*t)*np.exp(-t*14))*(1+.10*np.sin(2*pi*3.4*t))
def bass(m,d):t=tm(d+.12);f=hz(m);return (np.sin(2*pi*f*t)+.22*np.sin(4*pi*f*t))*np.minimum(1,t/.025)*np.exp(-t*.7)*np.clip((d+.12-t)/.12,0,1)
def shak(g):t=tm(.11);return flt(rng.normal(size=len(t)),'bp',4200,9000)*np.minimum(1,t/.018)*np.exp(-t*42)*g
def kick():t=tm(.28);return np.sin(2*pi*np.cumsum(48+34*np.exp(-t*26))/SR)*np.exp(-t*13)*np.minimum(1,t/.006)
def pad(m,d):t=tm(d);f=hz(m);return sum(np.sin(2*pi*f*q*t+i) for i,q in enumerate((1.,1.003,.997)))/3*np.sin(pi*np.clip(t/d,0,1))**.6
C=[[(38,(57,61,64,66)),(35,(54,57,62,66)),(43,(54,59,62,66)),(45,(55,59,62,64))],[(43,(54,59,62,66)),(38,(54,57,61,66)),(40,(55,59,62,66)),(45,(55,59,61,64))]]   # warm major sevenths and ninths
MEL=[(0,None),(1.5,78),(2.,76),(3.,73),(5.,71),(6.5,69)],[(1.,74),(1.5,76),(3.,78),(4.5,76),(6.,71)],[(.5,69),(2.,71),(2.5,73),(4.,76),(6.,74)]
KEY=[0,-2,3,0,-4,1,-2,3,0,-2,0]
def make(R,D,N):
    M=np.zeros((N,2));T=dict(zip(R.NAME,R.T0));B=60/78.;cut=[T['card%d'%n] for n in range(10,0,-1)]
    def put(t,x,g=1.,p=0.):
        i=int(t*SR)
        if 0<=i<N:x=x[:N-i];M[i:i+len(x),0]+=x*g*math.sqrt((1-p)/2)*1.41;M[i:i+len(x),1]+=x*g*math.sqrt((1+p)/2)*1.41
    t=.4;bar=0
    while t<D-3.:
        s=sum(t+.5>=q for q in cut);k=KEY[s%len(KEY)];b,ch=C[(bar//8)%2][bar%4];L=4*B
        for j,m in enumerate(ch):
            put(t+.012*j,ep(m+k,2.4*B),.17,.35*(-1)**j);put(t+2.5*B+.010*j,ep(m+k,1.4*B),.10,.35*(-1)**j)
            put(t-.2,pad(m+k-(12 if j==0 else 0),L+.9),.035,.4*(j%3-1))
        put(t,bass(b+k,1.6*B),.34);put(t+2.5*B,bass(b+k+(7 if bar%2 else 0),1.2*B),.24);put(t,kick(),.16);put(t+2.5*B,kick(),.10)
        for z in range(8):put(t+z*B/2+(.045 if z%2 else 0),shak((.030,.018,.045,.018)[z%4]),1.,.25*(-1)**z)
        if bar%4 in(1,2) and bar%8!=5:
            for q,m in MEL[(bar//4)%3]:
                if m:put(t+q*B/2*1.,ep(m+k,1.6*B),.10,.2)
        t+=L;bar+=1
    ir=rng.normal(size=(int(1.6*SR),2))*np.exp(-np.arange(int(1.6*SR))/SR*3.4)[:,None];ir/=np.sqrt((ir**2).sum(0));M=M+.28*np.stack([flt(oaconvolve(M[:,c],ir[:,c])[:N],'hp',180) for c in(0,1)],1)
    M=np.stack([flt(M[:,c],'lp',5200)+.5*(M[:,c]-flt(M[:,c],'lp',5200)) for c in(0,1)],1);r=np.sqrt((M**2).mean());return (np.tanh(M/r*.4)/.4).astype(np.float32)
