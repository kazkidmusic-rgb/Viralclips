import subprocess,re,time,html,urllib.parse,hashlib,json,os
D='/tmp/claude-0/s/629162358882/scratchpad/ph599/'
F={'10a':'Old_USPS_Collection_Box.jpg','10b':'Pile_of_junk_mail.jpg','9':'US_stamp_1894_2c_Washington.jpg','8':'Denver_Colorado_1898_LOC_09570u.jpg','7a':'Port_Deposit_MD_Post_Office.JPG','7b':'Snow_Hill_post_office_21863.jpg','6':'Echols_Farmhouse_from_the_road.jpg','5':'PostcardGrandHallOfUnionStationStLouis1909.jpg','4':'A_banana_cart-LCCN2008678154.jpg','3a':'Empire_Builder_at_Rondout_station,_July_1983.jpg','3b':'Metra_train,_Rondout,_Illinois.png','2':'The_Lake_at_Frances_Slocum_State_Park.jpg','1a':'Railway_Post_Office_Clerks_at_Work_(2551070330).jpg','1b':'Interior_of_Railway_Post_Office_Car_(2550262405).jpg'}
g=lambda u,o:subprocess.run(['curl','-sL','-A','PhotoSearch/1.0 (generic client)','-w','%{http_code}','-o',o,u],capture_output=True,text=True).stdout
def tr(u,o,mn):
    for i in range(12):
        if g(u,o)=='200' and os.path.getsize(o)>mn:return 1
        time.sleep(31)
    return 0
import sys
def im(k,f):
    h=hashlib.md5(f.encode()).hexdigest();q=urllib.parse.quote(f);o=D+k+'.img'
    if os.path.exists(o) and open(o,'rb').read(3) in (b'\xff\xd8\xff',b'\x89PN'):return 'have'
    for w in (1920,1280,960):
        for i in range(3):
            c=g(f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}',o)
            if c=='200':return w
            if c!='429':break
            time.sleep(35)
        time.sleep(5)
    return c
for k,f in F.items():print('#',k,f,im(k,f),flush=True);time.sleep(6)
for k,f in F.items():
    o=D+k+'.html'
    if not(os.path.exists(o) and os.path.getsize(o)>9000):tr('https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f),o,9000);time.sleep(6)
    t=open(o,errors='ignore').read();p=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',t))));i=p.find('Description');print('##',k,p[i:i+1100],flush=True)
