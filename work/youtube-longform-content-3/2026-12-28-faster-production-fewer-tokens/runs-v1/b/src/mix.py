"""python mix.py out.wav : voice.flac + bed.flac (music and effects), both on the finished video's own time.
levels.json holds the volume changes in dB: {"master":x,"voice":[[from,to,dB],...],"bed":[[from,to,dB],...]}, with a 0.05 s ramp on both sides."""
from scipy.ndimage import minimum_filter1d,uniform_filter1d
import sys,json,numpy as np,soundfile as sf
L=json.load(open('levels.json'))
def g(n,SR,R):
    x=np.zeros(n);[x.__setitem__(slice(int(a*SR),int(b*SR)),x[int(a*SR):int(b*SR)]+d) for a,b,d in R];k=int(.05*SR);q=np.cumsum(np.pad(x,(k+1,k),mode='edge'));return 10**(((q[2*k+1:]-q[:-2*k-1])/(2*k+1))/20)
v,SR=sf.read('voice.flac');b,_=sf.read('bed.flac');y=(v*g(len(v),SR,L['voice']))[:,None]+b*g(len(b),SR,L['bed'])[:,None];y*=10**(L['master']/20)
k=2*int(.004*SR)+1;y*=uniform_filter1d(minimum_filter1d(np.minimum(1,.68/np.maximum(abs(y).max(1),1e-9)),k),k)[:,None]          # soft peak limiter
sf.write(sys.argv[1],y.astype(np.float32),SR,subtype='PCM_24');print(round(len(y)/SR,2),'s')
