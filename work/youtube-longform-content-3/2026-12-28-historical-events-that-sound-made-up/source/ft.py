import run,skia,subprocess,sys,numpy as np
a,b=map(float,sys.argv[1:3]);sf=skia.Surface(1920,1080);p=subprocess.Popen('ffmpeg -v error -f rawvideo -pix_fmt rgba -s 1920x1080 -i - -vf scale=480:270:flags=area -f rawvideo -pix_fmt rgb24 - | ../flashc/flash 480 270',shell=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=False)
import threading;o=[];th=threading.Thread(target=lambda:o.append(p.stdout.read()));th.start()
for n in range(round((a-3.25)*24),round((b-3.25)*24)):run.frame(n,sf.getCanvas());p.stdin.write(sf.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
p.stdin.close();th.join();print(max(int(l.split()[0]) for l in o[0].decode().split('\n') if l))
