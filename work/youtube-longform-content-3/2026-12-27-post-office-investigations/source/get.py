import subprocess,re,time,html,urllib.parse,hashlib,json,os
D='/tmp/claude-0/s/629162358882/scratchpad/ph599/'
F={'10a':'Old_USPS_Collection_Box.jpg','10b':'Pile_of_junk_mail.jpg','9':'US_stamp_1894_2c_Washington.jpg','8':'Denver_Colorado_1898_LOC_09570u.jpg','7a':'Port_Deposit_MD_Post_Office.JPG','7b':'Snow_Hill_post_office_21863.jpg','6':'Echols_Farmhouse_from_the_road.jpg','5':'PostcardGrandHallOfUnionStationStLouis1909.jpg','4':'A_banana_cart-LCCN2008678154.jpg','3a':'Empire_Builder_at_Rondout_station,_July_1983.jpg','3b':'Metra_train,_Rondout,_Illinois.png','2':'The_Lake_at_Frances_Slocum_State_Park.jpg','1a':'Railway_Post_Office_Clerks_at_Work_(2551070330).jpg','1b':'Interior_of_Railway_Post_Office_Car_(2550262405).jpg'}
g=lambda u,o:subprocess.run(['curl','-sL','-A','PhotoSearch/1.0 (generic client)','-w','%{http_code}','-o',o,u],capture_output=True,text=True).stdout
def tr(u,o,mn):
    for i in range(12):
        if g(u,o)=='200' and os.path.getsize(o)>mn:return 1
        time.sleep(31)
    return 0
for k,f in F.items():
    q=urllib.parse.quote(f)
    ok=tr('https://commons.wikimedia.org/wiki/File:'+q,D+k+'.html',9000)
    t=open(D+k+'.html',errors='ignore').read() if ok else ''
    m=re.search(r'https://upload\.wikimedia\.org/wikipedia/commons/[0-9a-f]/[0-9a-f]{2}/[^"\s]+',t);u=html.unescape(m.group(0)) if m else ''
    ok2=tr(u,D+k+'.img',9000) if u else 0
    p=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',t))));i=p.find('Description')
    print('##',k,f,ok,ok2,os.path.getsize(D+k+'.img') if ok2 else 0,u,'\n',p[i:i+1300],flush=True);time.sleep(5)
