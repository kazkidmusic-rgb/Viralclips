"""photos/cards.json from the chosen photos. A photo that has not been downloaded yet gets a grey stand-in and is reported."""
import json,hashlib,os,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
W='https://commons.wikimedia.org/wiki/File:'
A={10:('TENAYA CANYON','The canyon around 1914','A. C. Pillsbury','public domain in the US','TenayaCanyon.jpg'),
9:('LOWER ECHO CANYON','Echo Canyon, not the exact spot','brewbooks','CC BY-SA 2.0','Echo_Canyon_-_Flickr_-_brewbooks.jpg'),
8:('BIG BEND','The park from space','Jesse Allen, Robert Simmon / NASA','public domain','Big_Bend_National_Park.jpg'),
7:('JOSHUA TREE','The park, not the rescue site','Marcus Winter','CC BY-SA 2.0','Joshua_Tree_National_Park_(CA).jpg'),
6:('MOUNT RAINIER','The mountain in better weather','Murali Dhanakoti','CC BY 2.5','Mount_Rainier_National_Park.jpg'),
5:('SOL DUC','The river, not the rescue site','Niagara66','CC BY-SA 4.0','Olympic_National_Park,_Sol_Duc_River.jpg'),
4:('SEVEN STREAM','Same park: Seven Lakes Basin','Jason Pratt','CC BY 2.0','Seven_Lakes_Basin.jpg'),
3:('DENALI','The mountain','Radu Vasilescu','CC BY-SA 4.0','Mount_Denali.jpg'),
2:('DOUGLAS MAWSON','Douglas Mawson in 1914','J. Thompson','public domain','Douglas_Mawson_1914_1.jpeg'),
1:('ELEPHANT ISLAND','The real group, 24 April 1916','Frank Hurley','public domain','AllSafeAllWell.jpg')}
CR=json.load(open('crops.json')) if os.path.exists('crops.json') else {}
C={};miss=[]
for n,(a,b,m,l,f) in A.items():
    p=f'../ph595/{n}.jpg';o=f'photos/card{n}.jpg'
    try:im=Image.open(p).convert('RGB');im.load()
    except Exception:miss.append(n);im=Image.new('RGB',(1200,800),(150+n,)*3)
    im.thumbnail((1920,1920),1);im.save(o,quality=93,subsampling=0);C[str(n)]=dict(name=a,place=b,photo=f'card{n}.jpg',maker=m,licence=l,source=W+f,crop=dict(dict(cx=.5,cy=.5,z=1.,fit=False),**CR.get(str(n),{})),sha256=hashlib.sha256(open(o,'rb').read()).hexdigest())
json.dump(dict(video='s595',cards=C),open('photos/cards.json','w'),indent=1);print('missing',miss)
