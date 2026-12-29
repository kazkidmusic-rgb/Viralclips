"""photos/cards.json. cards_src.json (when there) holds the chosen real photos: {"10":{"file","place","maker","licence","source","crop","kind"}}; every other card gets our own drawing"""
import json,hashlib,os,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
N={10:'THE GIANT CHEESE',9:'THE FAIR ON THE RIVER',8:'EMUS IN THE WHEAT',7:'THE LOST PATENTS',6:'THE YEAR WITHOUT A SUMMER',5:'THE LITTERING FINE',4:'THE MISSING MONA LISA',3:'THE MOLASSES FLOOD',2:'THE PIG AND THE BORDER',1:'THE TELEGRAPH AND THE SUN'}
PL={10:'Cheshire, Massachusetts · 1801',9:'London · 1814',8:'Western Australia · 1932',7:'Washington · 1836',6:'New England and beyond · 1816',5:'Esperance, Australia · 1979',4:'Paris and Florence · 1911',3:'Boston · 1919',2:'San Juan Island · 1859',1:'Boston and Portland · 1859'}
S=json.load(open('cards_src.json')) if os.path.exists('cards_src.json') else {}
C={}
for n,a in N.items():
    q=S.get(str(n));o=f'photos/card{n}.jpg'
    im=Image.open(q['file'] if q else f'own/{n}.png').convert('RGB');im.load();im.thumbnail((1920,1920),1);im.save(o,quality=93,subsampling=0)
    C[str(n)]=dict(kind=q.get('kind','REAL PHOTO') if q else 'ORIGINAL ILLUSTRATION',name=a,place=q['place'] if q else PL[n],photo=f'card{n}.jpg',maker=q['maker'] if q else 'Top10Flipbook',licence=q['licence'] if q else 'own drawing',source=q['source'] if q else 'own drawing',crop=dict(cx=.5,cy=.5,z=1.,fit=False,**{}) if not q else dict(dict(cx=.5,cy=.5,z=1.,fit=False),**q.get('crop',{})),sha256=hashlib.sha256(open(o,'rb').read()).hexdigest())
json.dump(dict(video='s606',cards=C),open('photos/cards.json','w'),indent=1);print('real',sorted(S,key=int),'own',[n for n in N if str(n) not in S])
