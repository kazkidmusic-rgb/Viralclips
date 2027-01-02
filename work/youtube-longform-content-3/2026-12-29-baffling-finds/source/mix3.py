# sound of version 3: the sound of version 1, with the new effects in the 21 redrawn scenes only. Each join is a 60 ms crossfade at the quietest difference near the cut.
import soundfile as sf,numpy as np,run
from scipy.ndimage import maximum_filter1d
a,r=sf.read('m4_v1.wav');b,_=sf.read('m4.wav');f=int(.06*r)
N='rov0 gold0 wait0 cat0 beach10 phone10 storm10 memory10 clue9 open9 pot8 sig8 gchq7 code7 coins4 back1 view1 guess1 pick1 base1 behind1'.split()
K=sorted(run.NAME.index(x) for x in N);R=[]
for k in K:
    if R and R[-1][1]==k:R[-1][1]=k+1
    else:R.append([k,k+1])
D=maximum_filter1d(np.abs(a-b).max(1),f)
def q(k):
    t=run.T0[k]+3.25;i=int((t-.3)*r);j=int((t+.38)*r);z=D[i:j];c=np.flatnonzero(z<=max(z.min()*1.3,.004));s=i+c[np.argmin(abs(c+i-t*r))];print(run.NAME[k],round(t,2),'join at',round(s/r,2),'difference',round(D[s],4));return s
h=np.zeros(len(a))
for x,y in R:
    i,j=q(x),q(y);h[i:j]=1;h[i-f//2:i+f//2]=np.linspace(0,1,f//2*2);h[j-f//2:j+f//2]=np.linspace(1,0,f//2*2)
sf.write('m5.wav',(a*(1-h[:,None])+b*h[:,None]).astype('float32'),r);print(round(h.mean(),3))
