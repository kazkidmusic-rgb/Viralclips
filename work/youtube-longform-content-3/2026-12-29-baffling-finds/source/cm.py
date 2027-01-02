import time,sys,json,urllib.request,urllib.parse,re
def q(s,n=12):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',generator='search',gsrsearch=s,gsrnamespace=6,gsrlimit=n,prop='imageinfo',iiprop='extmetadata|size|url',iiurlwidth=700,format='json'))
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'flipbook-photo-search/1.0'}),timeout=30))
    for p in d.get('query',{}).get('pages',{}).values():
        i=p['imageinfo'][0];m=i['extmetadata'];g=lambda k:re.sub('<[^>]+>','',m.get(k,{}).get('value','')).strip().replace('\n',' ')[:60]
        print(' ',p['title'][5:90],'|',i['width'],i['height'],'|',g('LicenseShortName'),'|',g('Artist'),'|',g('DateTimeOriginal')[:25])
for s in sys.argv[1:]:
    print('##',s)
    for k in range(5):
        try:q(s);break
        except Exception as e:w=getattr(e,'headers',{}) and e.headers.get('Retry-After');print(e,w,flush=True);time.sleep(max(45,int(w or 0) if str(w or 0).isdigit() else 45))
    time.sleep(25)
