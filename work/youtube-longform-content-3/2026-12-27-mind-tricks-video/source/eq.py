"""replays: same pictures in the first watch and the replay? syllable: same sound with and without the mouth?"""
import subprocess,numpy as np,json,soundfile as sf
J=json.load(open('mt.json'));V='video-v1.mp4'
def seq(a,n,st=1):
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{(a-.5)/24:.5f}','-i',V,'-frames:v',str(n),'-vf','scale=960:540','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout;return np.frombuffer(b,np.uint8).reshape(-1,540,960,3)[::st].astype(int)
for k in('replay','court'):
    q=J[k];A,B=seq(q['one'],q['n'],6),seq(q['two'],q['n'],6)
    M=np.abs(A-B)[:,130:];print(k,len(A),'pictures compared, mean difference',M.mean().round(2),'worst picture',M.mean((1,2,3)).max().round(2),'at',int(M.mean((1,2,3)).argmax())*6)
subprocess.run('ffmpeg -v error -y -i video-v1.mp4 -vn -ar 48000 /tmp/fa.wav',shell=True);x,sr=sf.read('/tmp/fa.wav');x=x.mean(1)
import b2
f=[x[int((3.25+t-.02)*sr):int((3.25+t+.45)*sr)] for t in b2.BA1+b2.BA2+b2.BA3];r=f[0]
def cc(a,b):
    c=np.correlate(np.pad(b,2400),a,'valid');return round(float(c.max()/np.sqrt((a**2).sum()*(b**2).sum())),3)
print('syllable against the first one',[cc(r,g) for g in f],'level dB',[round(20*np.log10(np.sqrt((g**2).mean())/np.sqrt((r**2).mean())),1) for g in f])
i=int((3.25+__import__('b1').DM[0]+.5)*sr);y=sf.read('/tmp/fa.wav')[0][i:i+5*sr];print('stereo demo: left/right correlation',round(float(np.corrcoef(y[:,0],y[:,1])[0,1]),2),'peak',abs(y).max().round(2))
