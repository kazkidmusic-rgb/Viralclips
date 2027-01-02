"""photos/cards.json from the chosen photos. A photo that has not been downloaded yet gets a grey stand-in and is reported."""
import json,hashlib,os,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
W='https://commons.wikimedia.org/wiki/File:'
A={10:("EARTH'S SHAPE",'Earth from the space station','NASA','public domain','ISS075-E-190048_-_View_of_Earth.jpg'),
9:('GREAT MOON HOAX','A print of the story, around 1835','Thierry Frères','public domain','Great_Moon_Hoax.jpg'),
8:('LOCH NESS','The loch in Scotland','AyaanAhmed4Real','CC BY-SA 4.0','Loch_Ness_Lake.jpg'),
7:('BERMUDA TRIANGLE','The coast of Bermuda','Tomwsulcer','CC0','Bermuda_(UK)_Number_176_rock_in_Atlantic_Ocean.jpg'),
6:('FACE ON MARS','Viking 1, 25 July 1976','NASA / JPL','public domain','Martian_face_viking.jpg'),
5:('AREA 51','Groom Lake from the air','Doc Searls','CC BY 2.0','Groom_Lake_and_Papoose_Lake.jpg'),
4:('PILTDOWN MAN','A 1922 drawing of the claimed skull','J. Arthur Thomson','public domain','Piltdown_man.jpg'),
3:('CARDIFF GIANT','A photo marked 1869','C. O. Gott / Bain News Service','public domain','Cardiff_Giant_LCCN2014693762.jpg'),
2:('DONATION OF CONSTANTINE','A 1520s fresco, not the document','School of Raphael','public domain','Donationconstantine.jpg'),
1:('APOLLO','Apollo 17 Moon rock in a museum','Vysotsky','CC BY-SA 4.0','Apollo_17_lunar_sample_Leiden_Boerhaave.jpg')}
CR=json.load(open('crops.json')) if os.path.exists('crops.json') else {}
C={};miss=[]
for n,(a,b,m,l,f) in A.items():
    p=f'../ph596/{ {6:"6c",3:"3b"}.get(n,n)}.img';o=f'photos/card{n}.jpg'
    try:im=Image.open(p).convert('RGB');im.load()
    except Exception:miss.append(n);im=Image.new('RGB',(1200,800),(150+n,)*3)
    im.thumbnail((1920,1920),1);im.save(o,quality=93,subsampling=0);C[str(n)]=dict(kind={9:'OLD PRINT',4:'OLD DRAWING',2:'FRESCO'}.get(n,'REAL PHOTO'),name=a,place=b,photo=f'card{n}.jpg',maker=m,licence=l,source=W+f,crop=dict(dict(cx=.5,cy=.5,z=1.,fit=False),**CR.get(str(n),{})),sha256=hashlib.sha256(open(o,'rb').read()).hexdigest())
json.dump(dict(video='s596',cards=C),open('photos/cards.json','w'),indent=1);print('missing',miss)
