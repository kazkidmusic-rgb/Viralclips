"""photos/cards.json. cards_src.json (when there) holds the chosen real photos: {"10":{"file","place","maker","licence","source","crop","kind"}}; every other card gets our own drawing"""
import json,hashlib,os,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
N={10:'THE PITTED WINDSHIELDS',9:'THE BROWN MOUNTAIN LIGHTS',8:'THE NIGHT OF THE SEARCHLIGHTS',7:'THE DARK DAY',6:'THE STRANGE SHOWER',5:'THE RED RAIN',4:'THE SWEET SMELL',3:'THE GHOST SHIP',2:'THE FEAR OF THE NEIGHBORS',1:'THE MAN IN THE FUNHOUSE'}
PL={10:'Washington State · 1954',9:'North Carolina · 1916 and 1922',8:'Los Angeles · 1942',7:'New England · 1780',6:'Bath County, Kentucky · 1876',5:'Changanasserry, India · 2001',4:'Mattoon, Illinois · 1944',3:'Northern Alaska · 1931',2:'Exeter, Rhode Island · 1892',1:'Long Beach, California · 1976'}
S=json.load(open('cards_src.json')) if os.path.exists('cards_src.json') else {}
C={}
for n,a in N.items():
    q=S.get(str(n));o=f'photos/card{n}.jpg'
    im=Image.open(q['file'] if q else f'own/{n}.png').convert('RGB');im.load();im.thumbnail((1920,1920),1);im.save(o,quality=93,subsampling=0)
    C[str(n)]=dict(kind=q.get('kind','REAL PHOTO') if q else 'ORIGINAL ILLUSTRATION',name=a,place=q['place'] if q else PL[n],photo=f'card{n}.jpg',maker=q['maker'] if q else 'Top10Flipbook',licence=q['licence'] if q else 'own drawing',source=q['source'] if q else 'own drawing',crop=dict(cx=.5,cy=.5,z=1.,fit=False,**{}) if not q else dict(dict(cx=.5,cy=.5,z=1.,fit=False),**q.get('crop',{})),sha256=hashlib.sha256(open(o,'rb').read()).hexdigest())
json.dump(dict(video='s614',cards=C),open('photos/cards.json','w'),indent=1);print('real',sorted(S,key=int),'own',[n for n in N if str(n) not in S])
