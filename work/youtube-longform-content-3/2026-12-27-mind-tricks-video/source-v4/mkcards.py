"""photos/cards.json from the chosen photos. A photo that has not been downloaded yet gets a grey stand-in and is reported."""
import json,hashlib,os,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
W='https://commons.wikimedia.org/wiki/File:'
MK=json.load(open('makers.json'))
A={10:('THE WRONG WORD','Example photo: colored pencils','Evan-Amos','public domain','Colored-Pencils.jpg'),
9:('TWO CIRCLES','Example photo: buttons of different sizes','Jorge Barrios','public domain','Botones.jpg'),
8:('TWO SQUARES','Example photo: a chessboard with shadows','che, Nolanus, Danny B.','CC BY-SA 2.5','Chess_board_0957.jpg'),
7:('THE LATE FLASH','Example photo: an old clock',MK['7'],'CC BY-SA 4.0','Old_Clock_Close_Up.jpg'),
6:('THE WRONG BALLOON','Example photo: a balloon over Napa Valley',MK['6'],'CC0','Hot_Air_Balloon_(Unsplash).jpg'),
5:('THE VANISHING DOT','Example photo: a human eye, close up',MK['5'],'CC BY 2.0','Iris_Macro,_Eye_close-up_(11622304153).jpg'),
4:('THE TOWN','Example photo: a spiral staircase',MK['4'],MK['4l'],'Spiral_staircase_at_Melville_Castle.jpg'),
3:('WHAT CHANGED?','Example photo: a living room',MK['3'],'CC0','Couch-furniture-living-room-sofa_(24300293356).jpg'),
2:('TWELVE SPOTS','Example photo: city lights, out of focus',MK['2'],'CC0','Lights-night-unsharp-blured_(23700092723).jpg'),
1:('JUST COUNT','Example photo: a basketball court','Aphaxia','CC BY-SA 4.0','Basketball_court_view.jpg')}
OLDP={10:'card4',9:'card9',8:'card8',1:'card1'}
CR=json.load(open('crops.json')) if os.path.exists('crops.json') else {}
C={};miss=[]
for n,(a,b,m,l,f) in A.items():
    p=f'../s593/photos/{OLDP[n]}.jpg' if n in OLDP else f'../ph593/{n}.img';o=f'photos/card{n}.jpg'
    try:im=Image.open(p).convert('RGB');im.load()
    except Exception:miss.append(n);im=Image.new('RGB',(1200,800),(150+n,)*3)
    im.thumbnail((1920,1920),1);im.save(o,quality=93,subsampling=0);C[str(n)]=dict(kind={}.get(n,'REAL PHOTO'),name=a,place=b,photo=f'card{n}.jpg',maker=m,licence=l,source=W+f,crop=dict(dict(cx=.5,cy=.5,z=1.,fit=False),**CR.get(str(n),{})),sha256=hashlib.sha256(open(o,'rb').read()).hexdigest())
json.dump(dict(video='s593w',cards=C),open('photos/cards.json','w'),indent=1);print('missing',miss)
