"""after a change that only touches the label of number cards 10, 2 and 1: keep the old pieces of scenes whose own code did not change"""
import sys,json,os,shutil;import pieces,run;del sys.modules["__main__"].__file__
if sys.argv[1]=='old':
    o,_=pieces.code();K=pieces.static();M=json.load(open('pieces/map.json'));json.dump(dict(names=run.NAME,own=o,K=K,C=pieces.content(K,M),said=[M.get(k) for k in K]),open('keep.json','w'))
else:
    q=json.load(open('keep.json'));o,_=pieces.code();K=pieces.static();M=json.load(open('pieces/map.json'));same=[a==b and n not in('card10','card2','card1') for a,b,n in zip(q['own'],o,run.NAME)];n=0
    for k,s in enumerate(same):
        if s and q['said'][k] is not None:M[K[k]]=q['said'][k]
    C=pieces.content(K,M)
    for k,s in enumerate(same):
        bad=k in run.TURN and not same[k-1] or (k and run.NAME[k-1] in('card10','card2','card1'))
        if s and not bad and C[k] and q['C'][k] and os.path.exists(f"pieces/{q['C'][k]}.mp4"):shutil.copy(f"pieces/{q['C'][k]}.mp4",f"pieces/{C[k]}.mp4");n+=1
    json.dump(M,open('pieces/map.json','w'));print('kept',n,'of',len(K))
