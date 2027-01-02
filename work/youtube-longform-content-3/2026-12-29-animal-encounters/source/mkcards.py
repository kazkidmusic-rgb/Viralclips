"""photos/cards.json. cards_src.json (when there) holds the chosen real photos: {"10":{"file","place","maker","licence","source","crop","kind"}}; every other card gets our own drawing"""
import json,hashlib,os,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
N={10:'THE BEAVERS WITH PARACHUTES',9:'THE OCTOPUS THAT GOT OUT',8:'HAPPY FEET',7:'THE ORANGUTAN AND THE PLANT',6:'DELTA AND DAWN',5:'SIR NILS OLAV',4:'THE CROWS THAT KNOW A FACE',3:'THE WHALE IN A HARNESS',2:'THE LEOPARD SEAL AND THE DIVER',1:'THE RACCOON ON THE TOWER'}
PL={10:'Idaho · 1948',9:'Napier, New Zealand · 2016',8:'New Zealand · 2011',7:'Sumatra · 2022',6:'Sacramento River, California · 2007',5:'Edinburgh, Scotland',4:'Seattle, Washington',3:'Northern Norway · 2019',2:'Antarctica',1:'St. Paul, Minnesota · 2018'}
S=json.load(open('cards_src.json')) if os.path.exists('cards_src.json') else {}
C={}
for n,a in N.items():
    q=S.get(str(n));o=f'photos/card{n}.jpg'
    im=Image.open(q['file'] if q else f'own/{n}.png').convert('RGB');im.load();im.thumbnail((1920,1920),1);im.save(o,quality=93,subsampling=0)
    C[str(n)]=dict(kind=q.get('kind','REAL PHOTO') if q else 'ORIGINAL ILLUSTRATION',name=a,place=q['place'] if q else PL[n],photo=f'card{n}.jpg',maker=q['maker'] if q else 'Top10Flipbook',licence=q['licence'] if q else 'own drawing',source=q['source'] if q else 'own drawing',crop=dict(cx=.5,cy=.5,z=1.,fit=False,**{}) if not q else dict(dict(cx=.5,cy=.5,z=1.,fit=False),**q.get('crop',{})),sha256=hashlib.sha256(open(o,'rb').read()).hexdigest())
json.dump(dict(video='s616',cards=C),open('photos/cards.json','w'),indent=1);print('real',sorted(S,key=int),'own',[n for n in N if str(n) not in S])
