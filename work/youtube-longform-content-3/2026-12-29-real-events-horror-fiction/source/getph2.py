import urllib.request,urllib.parse,time,json,io,hashlib
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
F={9:'Brown Mountain, North Carolina viewed from Beacon Heights, October 2016.jpg',4:'IL Central depot in Mattoon.jpg',3:'Le "Baychimo" (CNews) - btv1b53253629g.jpg'}
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'photo-check/1.0'}),timeout=60).read()
for n,f in F.items():
    f_=f.replace(' ','_');h=hashlib.md5(f_.encode()).hexdigest();e=urllib.parse.quote(f_)
    for k in range(5):
        try:r=g(f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{e}/1920px-{e}');im=Image.open(io.BytesIO(r));open(f'phsrc/{n}.img','wb').write(r);print(n,im.size,flush=True);break
        except Exception as x:print(n,str(x)[:90],flush=True);time.sleep(15+10*k)
for n,f in F.items():
    for k in range(5):
        try:
            d=json.loads(g('https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=extmetadata&titles='+urllib.parse.quote('File:'+f)));p=list(d['query']['pages'].values())[0]['imageinfo'][0]['extmetadata'];print(n,{q:str(p.get(q,{}).get('value'))[:300] for q in('LicenseShortName','Artist','ImageDescription','DateTimeOriginal','Copyrighted')},flush=True);break
        except Exception as x:print(n,'meta',str(x)[:60],flush=True);time.sleep(15+10*k)
