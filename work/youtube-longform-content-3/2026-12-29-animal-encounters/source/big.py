import subprocess,sys
from PIL import Image,ImageDraw
import io
V=sys.argv[1];o=sys.argv[2];L=[float(x) for x in sys.argv[3:]]
Z=Image.new('RGB',(640*3,360*((len(L)+2)//3)));d=ImageDraw.Draw(Z)
for i,s in enumerate(L):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-i',V,'-frames:v','1','-vf','scale=640:-1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    Z.paste(Image.open(io.BytesIO(b)),(i%3*640,i//3*360));d.text((i%3*640+4,i//3*360+4),str(s),fill='red')
Z.save(o,quality=90)
