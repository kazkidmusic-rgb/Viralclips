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
def split(x,D):
    """borders between the sentences: the pauses in the recording that fit best with how long each sentence takes on its own"""
    if len(D)==1:return []
    h=120;e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same')[::h]);q=e<.010*max(1,e.max()/.25);G=[];a=None
    for i,z in enumerate(q):
        if z and a is None:a=i
        if not z and a is not None:
            if (i-a)*h/SR>.10 and a>0:G.append((a*h,i*h))
            a=None
    C=np.cumsum(D)[:-1]/sum(D)*len(x);n=len(C);best={(-1,-1):(0,[])}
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
        B=split(x,[len(q[2]) for _,q in g]);c=[0]+[(a+b)//2 for a,b in B]+[len(x)]
        for k,(n,q) in enumerate(g):
            y=x[c[k]:c[k+1]];s=(500 if k==0 else B[k-1][1]-c[k]);f=(len(y)-1200 if k==len(g)-1 else B[k][0]-c[k]);J.append(dict(sec=names[n],par=ip,text=q[1],start=round(T+s/SR,3),end=round(T+f/SR,3)));add(y)
            if k<len(g)-1:
                gap=(B[k][1]-B[k][0])/SR;want=max(gap,.36)
                if n in EXTRA:want=max(want,EXTRA[n])
                sil(want-gap)
        last=g[-1][0]
        if z+1<len(P):sil((3.75 if last in GUESS else 3.95 if P[z+1][0]!=i else EXTRA.get(last,1.))-.05)
    sil(2.);sf.write('vo.wav',np.concatenate(o),SR);json.dump(J,open('vo.json','w'),indent=0,ensure_ascii=False);print(round(T/60,2),'min',len(J))
# a little more time where something has to happen on the screen
EXTRA={1:.5,2:1.0,11:1.3,13:1.3,16:1.,24:1.4,26:1.1,29:1.4,40:1.1,43:1.3,53:1.5,56:1.4,57:.9,58:1.,65:1.3,70:1.2,73:.9,74:1.5,76:.6,80:1.4,87:.7,88:1.2,89:1.4,93:1.2,94:.8,95:1.4,103:1.2,104:.5,105:1.,106:1.1,116:1.4,117:.7,119:1.2,120:1.1,132:1.4,134:1.3,136:.7,137:.8,138:.5,139:1.2,141:1.2,143:.9,144:1.4,147:.6,155:1.4,157:.6,159:.6,160:1.3,163:1.5,164:1.2,166:.7,167:.9,168:1.4,171:.7}
if __name__=='__main__':join() if sys.argv[1]=='join' else rec(int(sys.argv[2]))
