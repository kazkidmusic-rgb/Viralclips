"""the voice paragraph by paragraph, so that the sentences flow into each other; pauses only where the picture needs them. python voice2.py rec 0,4,8 | join"""
import sys,json,pickle,numpy as np,soundfile as sf
SR=24000;SPEED=.92;GUESS=set();N=12
SOLO=-1
def paras():
    o=[];n=0
    for i in range(N):
        L=pickle.load(open(f'v_{i}.pkl','rb'))
        for ip in sorted({q[0] for q in L}):
            g=[(n+k,q) for k,q in enumerate(L) if q[0]==ip];o.append((i,ip,g))
        n+=len(L)
    return o
NUDGE={39:-1.0,49:-.8}
def split(x,D,first=0):
    """borders between the sentences: the pauses in the recording that fit best with how long each sentence takes on its own"""
    if len(D)==1:return []
    h=120;e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same')[::h]);q=e<.010*max(1,e.max()/.25);G=[];a=None
    for i,z in enumerate(q):
        if z and a is None:a=i
        if not z and a is not None:
            if (i-a)*h/SR>.10 and a>0:G.append((a*h,i*h))
            a=None
    C=np.cumsum(D)[:-1]/sum(D)*len(x);C=C+np.array([NUDGE.get(first+q,0)*SR for q in range(len(C))]);n=len(C);best={(-1,-1):(0,[])}
    for k in range(n):
        new={}
        for (kk,j),(s,p) in best.items():
            for g in range(j+1,len(G)):
                a,b=G[g];v=s+min(.5,(b-a)/SR)*4-abs((a+b)/2-C[k])/SR*5
                if (k,g) not in new or new[k,g][0]<v:new[k,g]=(v,p+[G[g]])
        best=new
    if best:return max(best.values())[1]
    # too few clear pauses: take the quietest spot near each expected border
    print('soft border',len(D),len(G));o=[]
    for q in C:
        a=int(q/h);r=int(.45*SR/h);z=np.convolve(e,np.ones(9)/9,'same')[max(0,a-r):a+r];m=(max(0,a-r)+int(z.argmin()))*h;o.append((m-240,m+240))
    return o
def rec(k):
    from kokoro_onnx import Kokoro
    K=Kokoro('../m/k.onnx','../m/v.bin')
    for z,(i,ip,g) in enumerate(paras()):
        if z%4!=k:continue
        ph=' '.join(q[3].strip() for _,q in g);assert len(ph)<505,(i,ip,len(ph))
        x=K.create(ph,voice='am_michael',speed=SPEED,is_phonemes=True)[0];pickle.dump(x,open(f'p_{i}_{ip}.pkl','wb'))
def join():
    P=paras();o=[];T=0.;J=[]
    def add(x):
        nonlocal T
        o.append(x);T+=len(x)/SR
    names=[q['sec'] for q in json.load(open('names.json'))];sil=lambda d:add(np.zeros(int(round(max(0,d)*SR))));sil(.6)
    for z,(i,ip,g) in enumerate(P):
        x=(np.concatenate([np.concatenate([q[2].astype(float),np.zeros(5000)]) for _,q in g]) if g[0][0]==SOLO else pickle.load(open(f'p_{i}_{ip}.pkl','rb')).astype(float));e=np.where(np.abs(x)>.012)[0];x=x[max(0,e[0]-500):e[-1]+1200]
        B=split(x,[len(q[2]) for _,q in g],g[0][0]);c=[0]+[(a+b)//2 for a,b in B]+[len(x)]
        for k,(n,q) in enumerate(g):
            y=x[c[k]:c[k+1]];s=(500 if k==0 else B[k-1][1]-c[k]);f=(len(y)-1200 if k==len(g)-1 else B[k][0]-c[k]);J.append(dict(sec=names[n],par=ip,text=q[1],start=round(T+s/SR,3),end=round(T+f/SR,3)));add(y)
            if k<len(g)-1:
                gap=(B[k][1]-B[k][0])/SR;want=max(gap,.36)
                if n in EXTRA:want=max(want,EXTRA[n])
                sil(want-gap)
        last=g[-1][0]
        if z+1<len(P):sil((2.2 if i==10 and P[z+1][0]==11 else 3.75 if last in GUESS else 3.95 if P[z+1][0]!=i else EXTRA.get(last,1.))-.05)
    sil(2.);sf.write('vo.wav',np.concatenate(o),SR);json.dump(J,open('vo.json','w'),indent=0,ensure_ascii=False);print(round(T/60,2),'min',len(J))
# a little more time where something has to happen on the screen
EXTRA={2:.6,3:.55,6:1.1,8:.6,10:.7,16:.6,17:.7,18:1.3,19:.9,20:.6,24:.5,27:.55,31:.6,33:.9,34:.7,37:.6,40:.7,41:.7,45:1.1,47:1.1,49:.8,50:.7,51:1.2,55:.6,58:.7,59:.7,60:.7,64:1.,65:.6,66:.6,71:.7,72:.9,73:1.2,74:.9,75:.9,76:.6,79:.8,82:.6,83:1.3,84:.6,85:.8,86:.6,87:.6,88:.6,90:.6,92:.7,94:1.1,95:1.2,96:1.,97:.6,98:1.1,99:1.,100:.6,101:.8}
if __name__=='__main__':join() if sys.argv[1]=='join' else rec(int(sys.argv[2]))
