import urllib.request,urllib.parse,time,json,io
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
F={9:'Brown Mountain, North Carolina viewed from Beacon Heights, October 2016.jpg',4:'IL Central depot in Mattoon.jpg',3:'Le "Baychimo" (CNews) - btv1b53253629g.jpg'}
for n,f in F.items():
    for k in range(12):
        try:
            r=urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/index.php?title=Special:Redirect/file/'+urllib.parse.quote(f)+'&width=1920',headers={'User-Agent':'photo-check/1.0'}),timeout=60).read();im=Image.open(io.BytesIO(r));open(f'phsrc/{n}.img','wb').write(r);print(n,im.size);break
        except Exception as e:print(n,e);time.sleep(20+15*k)
    time.sleep(8)
    for k in range(8):
        try:
            u='https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=extmetadata|url&titles='+urllib.parse.quote('File:'+f);d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'photo-check/1.0'}),timeout=60));p=list(d['query']['pages'].values())[0]['imageinfo'][0]['extmetadata'];print(n,{q:str(p.get(q,{}).get('value'))[:400] for q in('LicenseShortName','Artist','ImageDescription','DateTimeOriginal','Copyrighted','UsageTerms','Permission')});break
        except Exception as e:time.sleep(20+15*k)
    time.sleep(8)
