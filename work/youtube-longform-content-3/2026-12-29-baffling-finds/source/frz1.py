import subprocess,re,run,collections
o=subprocess.run(['ffmpeg','-nostats','-i','video-v1.mp4','-an','-vf','freezedetect=n=0.0008:d=2.5','-f','null','-'],capture_output=True,text=True).stderr
a=[float(x) for x in re.findall(r'freeze_start: ([\d.]+)',o)];b=[float(x) for x in re.findall(r'freeze_duration: ([\d.]+)',o)];D=collections.defaultdict(list)
for s,d in zip(a,b):
    v=s-3.25;k=max(i for i,t in enumerate(run.T0) if t<=v+.05);D[(k,run.NAME[k])].append((round(v-run.T0[k],1),round(d,1)))
for k,v in D.items():print(k,round(run.T0[k[0]+1]-run.T0[k[0]],1),'s',v)
