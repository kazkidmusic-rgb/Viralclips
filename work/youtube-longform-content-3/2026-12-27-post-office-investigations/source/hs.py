import subprocess,re,sys,time,html,urllib.parse
for q in sys.argv[1:]:
    u='https://commons.wikimedia.org/w/index.php?'+(urllib.parse.urlencode(dict(title=q)) if q.startswith('Category:') else urllib.parse.urlencode(dict(title='Special:Search',fulltext=1,search=q,ns6=1,limit=20)))
    for _ in range(4):
        r=subprocess.run(['curl','-s','-A','PhotoSearch/1.0 (generic client)',u],capture_output=True,text=True).stdout
        if len(r)>9000:break
        time.sleep(31)
    t=[];[t.append(x) for x in re.findall(r'href="/wiki/File:([^"]+?\.(?:jpe?g|png|tiff?))"',r,re.I) if x not in t]
    print('##',q,len(r));[print('  ',html.unescape(urllib.parse.unquote(x))) for x in t[:24]];sys.stdout.flush();time.sleep(6)
