"""python ../splice.py old.mp4 sound.wav out.mp4 scene...   only the named scenes (and page turns after them) are drawn again; the rest is copied from old.mp4 without re-encoding. sound.wav = new sound; the word  same  keeps the sound of old.mp4"""
import sys,os,subprocess;sys.path.insert(0,'.')
import run,pieces as p
old,wav,out,*N=sys.argv[1:];K=[run.NAME.index(n) for n in N];K+= [k+1 for k in K if k+1 in run.TURN and k+1 not in K];K=sorted(set(K));os.makedirs('pieces',exist_ok=True)
print('again:',[(run.NAME[k],p.first(k),p.last(k)) for k in K])
from multiprocessing import Pool
with Pool(min(4,len(K))) as q:q.map(p.one,K)
S='/'.join(['pieces']);F=[];a=0;tot=p.OFF+p.last(len(run.NAME)-1)
def cut(a,b,i):
    f=f'{S}/keep{i}.mp4';subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{(a+.01)/24 if a else 0}','-i',old,'-map','0:v','-c','copy','-frames:v',str(b-a),'-avoid_negative_ts','make_zero','-video_track_timescale','24000',f],check=True)
    n=int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','));assert n==b-a,(n,b-a);return f
for i,k in enumerate(K):
    x=p.OFF+p.first(k);y=p.OFF+p.last(k)
    if x>a:F.append(cut(a,x,i))
    F.append(f'pieces/new{k}.mp4');a=y
if a<tot:F.append(cut(a,tot,99))
open('pieces/l.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in F))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','pieces/l.txt','-i',old if wav=='same' else wav,'-map','0:v','-map','1:a','-c:v','copy',*(['-c:a','copy'] if wav=='same' else ['-c:a','aac','-b:a','144k','-af','apad','-t',f'{tot/24:.6f}']),'-movflags','+faststart',out],check=True)
print(subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v','-show_entries','stream=nb_read_frames','-of','csv=p=0',out],capture_output=True,text=True).stdout,tot)
