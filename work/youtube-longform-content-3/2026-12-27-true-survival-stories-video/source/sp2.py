import sys,os,subprocess as sp;sys.path.insert(0,'.')
import run,pieces as p
from multiprocessing import Pool
old='video-v6.mp4';R=[('f_spot',8778,9017),('m_hang',10858,11316),('e_ship',13136,13610)];K=[run.NAME.index(r[0]) for r in R];os.makedirs('pieces',exist_ok=True)

r=lambda *a:sp.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True);F=[];a=0
def cnt(f):return int(sp.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
def keep(a,b):
    f=f'pieces/keep{a}.mp4';r('-ss',f'{(a+.01)/24 if a else 0}','-i',old,'-map','0:v','-c','copy','-frames:v',b-a,'-avoid_negative_ts','make_zero',f);assert cnt(f)==b-a,(a,b,cnt(f));F.append(f)
for (n,x,y),k in zip(R,K):
    keep(a,x);s=p.OFF+p.first(k);e=p.OFF+p.last(k);f=f'pieces/mix{k}.mp4'
    parts=[];fl=[];I=['-i',old,'-i',f'pieces/new{k}.mp4']
    if s>x:fl.append(f'[0:v]trim=start_frame={x}:end_frame={s},setpts=PTS-STARTPTS[a]');parts.append('[a]')
    fl.append('[1:v]setpts=PTS-STARTPTS[b]');parts.append('[b]')
    if y>e:fl.append(f'[0:v]trim=start_frame={e}:end_frame={y},setpts=PTS-STARTPTS[c]');parts.append('[c]')
    if s>x and y>e:fl.insert(0,'[0:v]split[o1][o2]');fl=[q.replace('[0:v]trim=start_frame=%d'%x,'[o1]trim=start_frame=%d'%x).replace('[0:v]trim=start_frame=%d'%e,'[o2]trim=start_frame=%d'%e) for q in fl]
    r(*I,'-filter_complex',';'.join(fl)+';'+''.join(parts)+f'concat=n={len(parts)}:v=1[v]','-map','[v]','-c:v','libx264','-preset','medium','-tune','animation','-crf','23','-g','240','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-r','24',f);assert cnt(f)==y-x,(cnt(f),y-x);F.append(f);a=y
keep(a,14464)
print({sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=time_base,color_space,extradata_hash','-show_data_hash','md5','-of','csv=p=0',f],capture_output=True,text=True).stdout for f in F})
open('pieces/l.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in F))
r('-f','concat','-safe','0','-i','pieces/l.txt','-i',old,'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart','video-v7.mp4')
