import json,sys,urllib.parse,subprocess,time
def api(**k):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(format='json',maxlag=5,**k))
    for i in range(5):
        r=subprocess.run(['curl','-s','-A','PhotoSearch/1.0 (generic client)',u],capture_output=True,text=True).stdout
        try:return json.loads(r)
        except Exception:time.sleep(4+4*i)
    return {}
if __name__=='__main__':
    for q in sys.argv[1:]:
        print('##',q);d=api(action='query',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=9,prop='imageinfo',iiprop='size|extmetadata',iiextmetadatafilter='LicenseShortName|Artist|DateTimeOriginal')
        for p in d.get('query',{}).get('pages',{}).values():
            i=p['imageinfo'][0];m=i.get('extmetadata',{});print(' ',p['title'][5:95],i['width'],i['height'],m.get('LicenseShortName',{}).get('value'),'|',__import__('re').sub('<[^>]+>','',m.get('DateTimeOriginal',{}).get('value',''))[:20])
        time.sleep(1.5)
