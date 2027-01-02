"""the finished video in small pictures, one every <step> seconds: python dense.py video step out"""
import subprocess,sys,numpy as np
from PIL import Image,ImageDraw
V,st,o=sys.argv[1],float(sys.argv[2]),sys.argv[3];W,H=384,216
p=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',f'fps=1/{st},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
F=np.frombuffer(p,np.uint8).reshape(-1,H,W,3);n=5*11
print(len(F),'pictures')
for k in range(0,len(F),n):
    Z=Image.new('RGB',(W*5,H*11));d=ImageDraw.Draw(Z)
    for i,f in enumerate(F[k:k+n]):Z.paste(Image.fromarray(f),(i%5*W,i//5*H));s=(k+i+.5)*st;d.rectangle((i%5*W,i//5*H,i%5*W+44,i//5*H+13),fill='black');d.text((i%5*W+3,i//5*H+1),'%d:%04.1f'%(s//60,s%60),fill='white')
    Z.save(f'{o}{k//n}.jpg',quality=88);print(f'{o}{k//n}.jpg')
