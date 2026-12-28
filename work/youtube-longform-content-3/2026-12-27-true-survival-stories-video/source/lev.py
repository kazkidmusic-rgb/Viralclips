import numpy as np
from scipy.ndimage import uniform_filter1d as u
for f in('old_parts.npz','parts.npz'):
    d=np.load(f);m=d['m'];SR=8000;L=10*np.log10(u(m**2,SR)+1e-10);k=np.arange(0,len(m),SR//2);x=L[k]
    print(f,'music level spread',np.round(np.percentile(x,[1,5,50,95,99]),1),'largest change in 1 s',round(abs(x[2:]-x[:-2])[4:-8].max(),1),'n>8dB',int((abs(x[2:]-x[:-2])>8).sum()));a=int((104-3.25-6)*2);print(' around 1:44',np.round(x[a:a+30:2],1))
