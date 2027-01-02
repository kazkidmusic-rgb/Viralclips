import json,subprocess,re,time,os
M=json.load(open('photos/meta.json'));UA='AnimalVideoPhotoCheck/1.0'
M={k:v for k,v in M.items()} if len(M)>3 else M
time.sleep(660)
for k in ('10','8','5','2','3','7','4','1'):
    o=M[k];u=o['url'].split('?')[0];n=u.rsplit('/',1)[1];w=1280 if o['w']>1280 else 960
    t=u.replace('/commons/','/commons/thumb/')+f'/{w}px-{n}';e=n.rsplit('.',1)[1].lower();f=f'photos/{k}.{e}'
    for a in range(4):
        r=subprocess.run(['curl','-sSL','-m','120','-A',UA,'-D','h.txt','-o',f,'-w','%{http_code}',t],capture_output=True,text=True)
        print(k,w,r.stdout,r.stderr[:100],flush=True)
        if r.stdout=='200':break
        os.path.exists(f) and os.remove(f);m=re.search(r'(?im)^retry-after: *(\d+)',open('h.txt').read());time.sleep((int(m[1]) if m else 600)+20)
    time.sleep(45)
print('END',flush=True)
