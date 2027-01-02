"""photos/cards.json for this video: real photos, opened and looked at, each marked as an example"""
import json,hashlib,os
from PIL import Image
P='../ph593/';C={};U='https://commons.wikimedia.org/wiki/File:'
def a(n,name,place,src,maker,lic,page,cx=.5,cy=.5,z=1.):
    f=f'card{n}.jpg';m=Image.open(P+src).convert('RGB');m.thumbnail((1920,2600));m.save('photos/'+f,quality=93)
    C[str(n)]=dict(name=name,place=place,photo=f,maker=maker,licence=lic,source=U+page,crop=dict(cx=cx,cy=cy,z=z,fit=False),sha256=hashlib.sha256(open('photos/'+f,'rb').read()).hexdigest())
a(10,'TWO VOICES AT ONCE','Example photo: headphones','10.jpg','Lirazelf','CC BY-SA 3.0','Headphones_on_desk.jpg',.45)
if os.path.exists(P+'9.jpg'):exec(open('card9.py').read())
else:C['9']=json.load(open('photos/cards.json'))['cards']['9']
a(8,'WHICH IS LIGHTER?','Example photo: a chessboard with shadows','8a.jpg','che','CC BY-SA 2.5','Chess_board_0957.jpg')
a(7,'WHERE IS THE FLASH?','Example photo: a moving train','7.jpg','DeltaS4no7','CC BY-SA 4.0','Moving_Train_in_White_Rock,_B.C.jpg')
a(6,'THE RUBBER HAND','Example photo: a 3D-printed hand, not from the study','6.jpg','M.R.Nuckels','CC BY-SA 4.0','ZPFC_Hand.jpg',.55)
a(5,'WHAT DO YOU HEAR?','Example photo: a studio microphone','5a.jpg','Lucasbosch','CC BY-SA 3.0','AKG_C214_condenser_microphone_with_shock_mount_and_pop_filter.jpg',.4,.62)
a(4,'SAY THE COLOR','Example photo: colored pencils','4.jpg','Evan-Amos','public domain','Colored-Pencils.jpg',.5,.7)
a(3,'WHAT DID YOU SEE?','Example photo: city traffic, not from the study','3.jpg','Tbatb','CC BY-SA 4.0','Traffic_at_an_Intersection_in_downtown_Taichung_after_People_Getting_off_work.jpg',.5,.6)
a(2,'TWO PEOPLE TALKING','Example photo: a hallway, not from the study','2.jpg','Luckytent','CC BY 4.0','Hallway_05-03-2025.jpg',.5,.6)
a(1,'COUNT THE PASSES','Example photo: a basketball court, not from the study','1.jpg','Aphaxia','CC BY-SA 4.0','Basketball_court_view.jpg',.5,.6)
json.dump(dict(video=json.load(open('photos/cards.json'))['video'],cards=C),open('photos/cards.json','w'),indent=1,ensure_ascii=False)
