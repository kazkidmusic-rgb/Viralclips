"""fast.py video width [start dur] : flashes per second over the whole file, same rules as flash.py; writes flash-<w>.json next to it"""
import sys,subprocess,json,os
V=sys.argv[1];w=int(sys.argv[2]);h=w*9//16;o=sys.argv[3];sg=sys.argv[4:]
p=subprocess.run(f"ffmpeg -v error {'-ss %s -t %s'%tuple(sg) if sg else ''} -i {V} -vf scale={w}:{h}:flags=area -f rawvideo -pix_fmt rgb24 - | {os.path.dirname(os.path.abspath(__file__))}/flash {w} {h}",shell=True,capture_output=True,text=True)
d=[tuple(map(int,l.split())) for l in p.stdout.split('\n') if l];g=[a for a,_ in d];r=[b for _,b in d]
json.dump(dict(width=w,frames=len(d),limit='at most 3 flashes in any second',most_flashes_in_a_second=max(g),most_red=max(r),seconds_with_2_or_more=sorted({k//24 for k,x in enumerate(g) if x>=2}),seconds_with_3=sorted({k//24 for k,x in enumerate(g) if x>=3}),seconds_with_red=sorted({k//24 for k,x in enumerate(r) if x>=1}),**({'g':g,'r':r} if sg else {})),open(o,'w'));print(len(d),max(g),max(r))
