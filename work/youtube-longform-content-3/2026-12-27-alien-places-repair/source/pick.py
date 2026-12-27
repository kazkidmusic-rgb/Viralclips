import csv,json,shutil,re,urllib.parse
P={10:('bisti','8ec5481a50e81989'),9:('wadi-rum','dcc49e0a43546c70'),8:('landmannalaugar','bb83f6fde1f1e0b8'),7:('pamukkale','3b18f65f78fb9643'),6:('grand-prismatic','dd1a4b0bc7c7456c'),5:('lencois-maranhenses','ace8edf5982098f6'),4:('wulingyuan','edaaf199b8082b2e'),3:('deadvlei','5d8daf433d425549'),1:('uyuni','b0a3b567000fca16')}
R={r[0]:r for r in csv.reader(open('../gl/hits.csv',encoding='utf8')) if len(r)>4};C={};M=[]
for n,(k,i) in P.items():
    r=R[i];a=re.sub(r' from .*| \(.*','',r[2]).strip();lic,url=re.match(r'(.*?)\((.*)\)$',r[3]).groups();shutil.copy(f'../gl/img/{i}.jpg',f'photos/{n:02d}-{k}.jpg');C[n]=f'Photo: {a} · {lic}';M.append((n,k,a,r[4][5:].rsplit('.',1)[0],lic,url,r[1].replace('http:','https:')));print(M[-1])
json.dump(C,open('cred.json','w'),ensure_ascii=False);json.dump(M,open('meta.json','w'),ensure_ascii=False)
