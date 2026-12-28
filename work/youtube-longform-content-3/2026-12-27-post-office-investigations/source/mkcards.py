"""photos/cards.json from the chosen photos. A photo that has not been downloaded yet gets a grey stand-in and is reported."""
import json,hashlib,os,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
W='https://commons.wikimedia.org/wiki/File:'
A={10:('THE PSYCHIC WHO WROTE TO EVERYBODY','A pile of junk mail','Dvortygirl','CC BY-SA 3.0','Pile_of_junk_mail.jpg'),
9:('THE BARGAIN','A real two-cent stamp from the 1890s','R. A. Nonenmacher (scan)','public domain','US_stamp_1894_2c_Washington.jpg'),
8:('A VERY IMPORTANT LETTER','Denver, around 1898','William Henry Jackson','public domain','Denver_Colorado_1898_LOC_09570u.jpg'),
7:('THE ROBBERY IN MARBURY','Another Maryland post office','Nyttend','public domain','Snow_Hill_post_office_21863.jpg'),
6:('THE WOMAN IN THE WILL','A Virginia farmhouse, not the real one','Nyttend','public domain','Echols_Farmhouse_from_the_road.jpg'),
5:('THE DINER ENCOUNTER','The train station in St. Louis, 1909','unknown, 1909','public domain in the US','PostcardGrandHallOfUnionStationStLouis1909.jpg'),
4:('THE FRUIT SELLERS','A banana cart, not linked to this case','Detroit Photographic Co.','public domain','A_banana_cart-LCCN2008678154.jpg'),
3:('THE BEST MAN FOR THE JOB','A train at Rondout, Illinois, in 1983','Tim_kd5urs','CC BY-SA 2.0','Empire_Builder_at_Rondout_station,_July_1983.jpg'),
2:('SOMETHING HEAVY','A mailbox in California, not from this case','Fluffy89502','CC BY-SA 4.0','Old_USPS_Collection_Box.jpg'),
1:('THE COFFIN','Inside a real mail car, 1905','National Postal Museum','no known restrictions','Interior_of_Railway_Post_Office_Car_(2550262405).jpg')}
PH={2:'10a',10:'10b',7:'7b',3:'3a',1:'1b'}
CR=json.load(open('crops.json')) if os.path.exists('crops.json') else {}
C={};miss=[]
for n,(a,b,m,l,f) in A.items():
    p=f'../ph599/{PH.get(n,n)}.img';o=f'photos/card{n}.jpg'
    try:im=Image.open(p).convert('RGB');im.load()
    except Exception:miss.append(n);im=Image.new('RGB',(1200,800),(150+n,)*3)
    im.thumbnail((1920,1920),1);im.save(o,quality=93,subsampling=0);C[str(n)]=dict(kind={9:'REAL STAMP',8:'OLD COLOR PRINT',5:'OLD POSTCARD',4:'OLD COLOR PRINT'}.get(n,'REAL PHOTO'),name=a,place=b,photo=f'card{n}.jpg',maker=m,licence=l,source=W+f,crop=dict(dict(cx=.5,cy=.5,z=1.,fit=False),**CR.get(str(n),{})),sha256=hashlib.sha256(open(o,'rb').read()).hexdigest())
json.dump(dict(video='s599v',cards=C),open('photos/cards.json','w'),indent=1);print('missing',miss)
