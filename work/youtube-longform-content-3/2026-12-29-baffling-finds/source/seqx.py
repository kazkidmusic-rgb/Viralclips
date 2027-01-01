import run,subprocess,sys,os,shutil
shutil.rmtree('sx',ignore_errors=True);os.mkdir('sx');i=0
for a in sys.argv[1:]:
    n,x0,x1,k=a.split(':');j=run.NAME.index(n);x0,x1,k=float(x0),float(x1),int(k)
    for q in range(k):
        t=run.T0[j]+3.25+x0+(x1-x0)*q/max(1,k-1);subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',f'{t:.3f}','-i','video-v2.mp4','-frames:v','1','-vf','scale=640:-1',f'sx/{i:03d}_{n}_{x0+(x1-x0)*q/max(1,k-1):.2f}.jpg']);i+=1
