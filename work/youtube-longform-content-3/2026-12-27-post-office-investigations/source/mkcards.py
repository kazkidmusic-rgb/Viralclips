"""photos/cards.json from the chosen photos. A photo that has not been downloaded yet gets a grey stand-in and is reported."""
import json,hashlib,os,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
W='https://commons.wikimedia.org/wiki/File:'
A={10:('THE PSYCHIC WHO WROTE TO EVERYBODY','Example photo: blank envelopes','Martin Vorel','public domain','Stack_of_Envelopes_by_Martin_Vorel.jpeg'),
9:('THE BARGAIN','Our own drawing, not a real stamp','Top10Flipbook','own drawing',''),
8:('A VERY IMPORTANT LETTER','Denver, around 1898','W. H. Jackson / Detroit Publishing Co., Library of Congress','no known restrictions','Denver_Colorado_1898_LOC_09570u.jpg'),
7:('THE REPORTED ROBBERY','Another Maryland post office','Nyttend','public domain','Snow_Hill_post_office_21863.jpg'),
6:('THE WOMAN IN THE WILL','A Virginia farmhouse, not the real one','Nyttend','public domain','Echols_Farmhouse_from_the_road.jpg'),
5:('THE DINER ENCOUNTER','The station in St. Louis, not the diner','w_lemay','CC BY-SA 2.0','Grand_Hall,_St._Louis_Union_Station,_Market_Street,_St._Louis,_MO.jpg'),
4:('THE FRUIT SELLERS','Example photo: bananas, not from this case','Wilfredo Rodríguez','CC0','Bunch_of_bananas_on_sale.jpg'),
3:('THE INSPECTOR ON THE CASE','A train at Rondout, Illinois, in 1983','Tim_kd5urs','CC BY-SA 2.0','Empire_Builder_at_Rondout_station,_July_1983.jpg'),
2:('SOMETHING HEAVY','A mailbox in California, not from this case','Fluffy89502','CC BY-SA 4.0','Old_USPS_Collection_Box.jpg'),
1:('THE COFFIN','An old mail car, not the one in this case','BenFranske','CC BY-SA 3.0','Interior_of_Great_Northern_Railway_Post_Office_Car_42.jpg')}
PH={2:'10a',10:'10b',7:'7b',3:'3a',1:'1b'}
CR=json.load(open('crops.json')) if os.path.exists('crops.json') else {}
C={};miss=[]
for n,(a,b,m,l,f) in A.items():
    p=f'../ph599/{PH.get(n,n)}.img';o=f'photos/card{n}.jpg'
    if n==9:p='stampcard.png'
    if n in(10,5,4,1):p=f'../ph599b/{n}.img'
    try:im=Image.open(p).convert('RGB');im.load()
    except Exception:miss.append(n);im=Image.new('RGB',(1200,800),(150+n,)*3)
    im.thumbnail((1920,1920),1);im.save(o,quality=93,subsampling=0);C[str(n)]=dict(kind={9:'DRAWING',8:'OLD COLOR PRINT'}.get(n,'REAL PHOTO'),name=a,place=b,photo=f'card{n}.jpg',maker=m,licence=l,source=W+f if f else 'own drawing',crop=dict(dict(cx=.5,cy=.5,z=1.,fit=False),**CR.get(str(n),{})),sha256=hashlib.sha256(open(o,'rb').read()).hexdigest())
json.dump(dict(video='s599v',cards=C),open('photos/cards.json','w'),indent=1);print('missing',miss)
