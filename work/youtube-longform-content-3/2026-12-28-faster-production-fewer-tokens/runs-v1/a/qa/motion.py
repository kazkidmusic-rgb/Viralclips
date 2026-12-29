"""every movement step by step: python motion.py <video> <out.jpg> <start-end,start-end,...> [seconds between pictures, 0.2]"""
import subprocess,sys,io
from PIL import Image,ImageDraw
V,o,L=sys.argv[1:4];st=float(sys.argv[4]) if len(sys.argv)>4 else .2;I=[]
for r in L.split(','):
    a,b=map(float,r.split('-'));p=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',V,'-vf',f'fps={1/st},scale=480:270','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout
    n=len(p)//(480*270*3);assert n,'nothing decoded at '+r
    I+=[(a+i*st,Image.frombytes('RGB',(480,270),p[i*388800:(i+1)*388800])) for i in range(n)]
Z=Image.new('RGB',(1920,270*((len(I)+3)//4)));d=ImageDraw.Draw(Z)
for i,(t,m) in enumerate(I):Z.paste(m,(i%4*480,i//4*270));d.rectangle((i%4*480,i//4*270,i%4*480+56,i//4*270+14),fill='black');d.text((i%4*480+3,i//4*270+2),'%d:%05.2f'%(t//60,t%60),fill='white')
Z.save(o,quality=88);print(len(I),'pictures',o)
