"""photos/cards.json. cards_src.json (when there) holds the chosen real photos: {"10":{"file","place","maker","licence","source","crop","kind"}}; every other card gets our own drawing"""
import json,hashlib,os,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
N={10:'THE ORANGE PHONES',9:'THE FORGOTTEN TOOTH',8:'THE BLACK DUST',7:'THE LAST MESSAGE',6:'THE SEA MONSTER',5:'THE OTHER PORTRAIT',4:'THE EIGHT CANS',3:'THE HOLE IN THE ROOF',2:'THE TUNNEL',1:'THE GOLDEN ORB'}
PL={10:'Brittany, France',9:'Washington, D.C. · 2021',8:'Winchcombe, England · 2021',7:'Surrey, England',6:'Tasmania · 1960',5:'New York · 2019',4:'Northern California · 2013',3:'Naples, Florida · 2024',2:'Toronto · 2015',1:'Near Alaska · 2023'}
S=json.load(open('cards_src.json')) if os.path.exists('cards_src.json') else {}
C={}
for n,a in N.items():
    q=S.get(str(n));o=f'photos/card{n}.jpg'
    im=Image.open(q['file'] if q else f'own/{n}.png').convert('RGB');im.load();im.thumbnail((1920,1920),1);im.save(o,quality=93,subsampling=0)
    C[str(n)]=dict(kind=q.get('kind','REAL PHOTO') if q else 'ORIGINAL ILLUSTRATION',name=a,place=q['place'] if q else PL[n],photo=f'card{n}.jpg',maker=q['maker'] if q else 'Top10Flipbook',licence=q['licence'] if q else 'own drawing',source=q['source'] if q else 'own drawing',crop=dict(cx=.5,cy=.5,z=1.,fit=False,**{}) if not q else dict(dict(cx=.5,cy=.5,z=1.,fit=False),**q.get('crop',{})),sha256=hashlib.sha256(open(o,'rb').read()).hexdigest())
json.dump(dict(video='s617',cards=C),open('photos/cards.json','w'),indent=1);print('real',sorted(S,key=int),'own',[n for n in N if str(n) not in S])
