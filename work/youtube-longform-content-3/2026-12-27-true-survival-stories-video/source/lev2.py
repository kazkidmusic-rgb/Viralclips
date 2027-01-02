import sys,subprocess,numpy as np
from scipy.ndimage import uniform_filter1d as u
d=np.load('parts.npz');v=d['v'];q=u(np.abs(v),1600)<.004
for f in('m4_v5.wav','m4.wav'):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout,'f4');o=len(a)-len(v);a=a[o:];n=min(len(a),len(v));L=10*np.log10(u(a[:n]**2,2400)+1e-10);k=[i for i in range(0,n,2400) if q[i]]
    x=L[k];print(f,'sound level in voice pauses',np.round(np.percentile(x,[1,10,50,90,99]),1));print('  98-116 s:',[(round(i/8000+3.25,1),round(float(L[i]),0)) for i in k if 98<i/8000+3.25<118])
