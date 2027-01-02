# ba.py out.jpg oldpat newpat "label|oldframe|newframe" ... : before (left) / after (right)
import sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
o,a,b,*L=sys.argv[1:];W,H=800,450;G=54;I=Image.new('RGB',(2*W+30,len(L)*(H+G)+20),'#17204d');d=ImageDraw.Draw(I);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
for i,l in enumerate(L):
    t,x,y=l.split('|');Y=10+i*(H+G);d.text((12,Y+10),t,font=f,fill='#ffcd40');d.text((W+22,Y+10),'after / na',font=f,fill='#35e0f2')
    for p,n,X in((a,x,10),(b,y,W+20)):I.paste(Image.open(p%int(n)).resize((W,H),Image.LANCZOS),(X,Y+G-6))
I.save(o,quality=88)
