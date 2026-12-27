import json,subprocess,urllib.parse,re
F={'10':'Tokay gecko (Gekko gecko) adult male and juvenile.jpg','9':'Lateral view of Electrophorus voltai.png','8':'Pheropsophus jessoensis.jpg','7':'Octopus vulgaris - Gewone octopus - Oceanium - Diergaarde Blijdorp - Rotterdam - hiding between the rocks.jpg','6b':'Bar-tailed Godwit.jpg','5':'Alpheus heterochaelis (I0651) (13048410675).jpg','4':'Ambystoma mexicanum photo.jpg','4b':'Ambystoma mexicanum.jpg','3':'Wood frog.JPG','2':'Turritopsisdohrnii.jpeg','1':'SEM image of Milnesium tardigradum in active state - journal.pone.0045682.g001-2.png','1b':'BeautifulTardigrade.png'}
UA='AnimalVideoPhotoCheck/1.0'
def get(u,o=None):
    return subprocess.run(['curl','-sSL','-m','60','-A',UA]+(['-o',o] if o else [])+[u],capture_output=True,text=True)
out={}
for k,f in F.items():
    q=urllib.parse.urlencode(dict(action='query',format='json',prop='imageinfo',iiprop='url|size|extmetadata',titles='File:'+f))
    r=get('https://commons.wikimedia.org/w/api.php?'+q)
    try:p=list(json.loads(r.stdout)['query']['pages'].values())[0]
    except Exception as e:print(k,'ERR',r.stdout[:200],r.stderr[:200]);continue
    if 'imageinfo' not in p:print(k,'MISSING',f);continue
    i=p['imageinfo'][0];m=i['extmetadata'];c=lambda n:re.sub(r'<[^>]+>|\s+',' ',m.get(n,{}).get('value',''))[:260]
    out[k]=dict(file=f,url=i['url'],page=i['descriptionurl'],w=i['width'],h=i['height'],**{n:c(n) for n in('Artist','LicenseShortName','LicenseUrl','ImageDescription','Credit','Restrictions','DateTimeOriginal')})
    print(k,i['width'],i['height'],c('LicenseShortName'),'|',c('Artist'),'|',c('ImageDescription'),'|',c('Credit')[:120])
    e=f.rsplit('.',1)[1].lower();get(i['url'],f'photos/{k}.{e}')
json.dump(out,open('photos/meta.json','w'),indent=1)
