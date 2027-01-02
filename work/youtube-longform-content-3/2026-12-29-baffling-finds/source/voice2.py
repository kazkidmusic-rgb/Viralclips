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
NUDGE={11:-1.1,54:-.9}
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
                gap=(B[k][1]-B[k][0])/SR;want=max(gap,.42)
                if n in EXTRA:want=max(want,EXTRA[n])
                sil(want-gap)
        last=g[-1][0]
        if z+1<len(P):sil((2.2 if i==10 and P[z+1][0]==11 else 3.75 if last in GUESS else 3.95 if P[z+1][0]!=i else EXTRA.get(last,1.3))-.05)
    sil(2.);sf.write('vo.wav',np.concatenate(o),SR);json.dump(J,open('vo.json','w'),indent=0,ensure_ascii=False);print(round(T/60,2),'min',len(J))
# a little more time where something has to happen on the screen
EXTRA={1:0.93,2:0.93,3:0.75,6:0.8,8:0.93,9:0.75,10:1.55,11:0.8,12:1.05,16:1.05,17:0.75,19:0.93,21:0.8,22:1.05,25:0.68,28:0.8,29:1.05,30:0.8,32:0.75,33:1.05,35:0.93,36:0.8,37:1.18,39:1.05,41:0.8,42:0.93,44:0.75,45:0.8,46:0.93,48:0.93,50:0.75,51:0.8,52:0.75,53:1.05,54:1.2,55:1.3,56:0.75,57:0.93,58:0.93,59:0.8,61:0.8,62:1.18,63:0.75,64:0.93,65:0.75,66:1.3,68:0.93,69:0.93,70:0.68,72:0.68,73:0.93,75:0.8,76:0.93,77:0.8,78:0.8,79:0.75,81:1.18,83:0.93,84:0.68,85:0.68,86:1.05,87:0.75,88:0.8,89:1.18,90:0.75,91:0.93,92:0.8,93:0.75,94:0.93,96:0.75,97:0.68}
if __name__=='__main__':join() if sys.argv[1]=='join' else rec(int(sys.argv[2]))
