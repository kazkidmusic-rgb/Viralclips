"""photos/cards.json from the chosen photos. A photo that has not been downloaded yet gets a grey stand-in and is reported."""
import json,hashlib,os,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
W='https://commons.wikimedia.org/wiki/File:'
A={10:('THE SHELF','An ordinary shelf, not the invention','Stewart Butterfield','CC BY 2.0','Bookshelf.jpg'),
9:('THE TINY OUTFIT','Ordinary laundry, not the outfit','Al Silonov','CC BY-SA 3.0','Drying_clothes.jpg'),
8:('THE WORST WHEEL','A normal, round wheel','denisbin','CC0','Belalie_North._Old_steel_ringed_wooden_bullock_cart_wheel_from_the_19th_century._(44257616134).jpg'),
7:('THE CABLE IN THE SLEEVE','Example photo: steel cable','Spring9910','CC BY-SA 4.0','Stainless_steel_wire_rope.jpg'),
6:('NOTHING HOLDING IT UP','Example photo: empty air','Jeffrey Betts','CC0','Blue_Sky_with_Clouds.jpg'),
5:('THE SHIP','A steamship from the 1890s','Library of Congress, Photochrom Prints Collection','Public domain','RMS_Campania.jpg'),
4:('THE LONG SHOES','Normal shoes, for comparison','Menswear Market','CC BY 2.0','Wingtips.jpg'),
3:('THE TAIL','A real tail, not the invention','Roswitha Budde','CC BY-SA 3.0','Siberian_cat_tail.JPG'),
2:('THE SWING','An ordinary swing','Mateusz Giełczyński','CC BY-SA 3.0','Filipowice_-_swing_on_a_tree.jpg'),
1:('THE THING WITH FOUR LEGS','This has four legs too. It isn’t the answer','epSos.de','CC BY 2.0','Beautiful_Chair_from_Wood.jpg')}
PH={8:'8b'}
CR=json.load(open('crops.json')) if os.path.exists('crops.json') else {}
C={};miss=[]
for n,(a,b,m,l,f) in A.items():
    p=f'../ph600/{PH.get(n,n)}.img';o=f'photos/card{n}.jpg';m=m or '?';l=l or '?'
    try:im=Image.open(p).convert('RGB');im.load()
    except Exception:miss.append(n);im=Image.new('RGB',(1200,800),(150+n,)*3)
    im.thumbnail((1920,1920),1);im.save(o,quality=93,subsampling=0);C[str(n)]=dict(kind='REAL PHOTO',name=a,place=b,photo=f'card{n}.jpg',maker=m,licence=l,source=W+f if f else 'own drawing',crop=dict(dict(cx=.5,cy=.5,z=1.,fit=False),**CR.get(str(n),{})),sha256=hashlib.sha256(open(o,'rb').read()).hexdigest())
if '5' in C:C['5'].update(kind='HISTORICAL PRINT',place='A steamship, print from about 1890 to 1900')
json.dump(dict(video='s600w',cards=C),open('photos/cards.json','w'),indent=1);print('missing',miss)
