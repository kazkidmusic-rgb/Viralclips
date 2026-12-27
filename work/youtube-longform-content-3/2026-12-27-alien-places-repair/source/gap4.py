import run2,json,re,numpy as np,soundfile as sf
y,sr=sf.read('vo3.wav');J=json.load(open('vo.json'));C=[];
for k,f in run2.GAP.items():
    T=run2.OT0[k+1];g=[(a['end'],b['start']) for a,b in zip(J,J[1:]) if a['end']-.3<=T<=b['start']+.4 and b['start']-a['end']>.1]
    assert g,(k,T);e,s=min(g,key=lambda g:abs(sum(g)/2-T));w=int(.03*sr);best=min(range(int((e+.02)*sr),int((s-.02)*sr),w//3),key=lambda i:abs(y[i-w:i+w]).max());p=abs(y[best-w:best+w]).max();print(k,round(T,2),round(e,2),round(s,2),round(best/sr,2),round(float(p),4));C.append((best,round(f/24*sr)))
    assert p<.006
o=[];q=0
for b,n in sorted(C):o+=[y[q:b],np.zeros(n)];q=b
o.append(y[q:]);z=np.concatenate(o);sf.write('vo4.wav',z,sr);print(len(z)/sr-len(y)/sr,run2.END)
def m(h):
    a,b,c=re.split('[:,]',h)[0:3] if 0 else (0,0,0)
def t(s):h,mi,x=s.replace(',','.').split(':');return int(h)*3600+int(mi)*60+float(x)
def u(x):return f'{int(x//3600):02d}:{int(x//60%60):02d}:{x%60:06.3f}'.replace('.',',')
S=open('subs3.srt').read();off=t(re.search(r'(\S+) -->',S)[1])-J[0]['start'];print('srt offset',round(off,3))
def r(mm):
    a,b=t(mm[1])-off,t(mm[2])-off;d=run2.M(a+.35)-(a+.35);return f'{u(a+d+off)} --> {u(b+d+off)}'
open('video-v4.srt','w').write(re.sub(r'(\S+) --> (\S+)',r,S))
