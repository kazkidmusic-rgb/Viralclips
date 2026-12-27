import pickle,glob,re,sys
W='lives live record records recorded close closes closed wind winds use uses used read lead leads tear tears minute minutes object objects present presents content contents conduct project projects desert deserts separate separates estimate estimates estimated bow row bass dove sow wound does invalid produce permit perfect subject subjects excuse house houses moderate appropriate deliberate elaborate alternate attribute contract contrast increase decrease import export insult rebel refuse research resume polish aged learned blessed bowed number graduate duplicate associate coordinate intimate conflict conflicting conflict'.split()
for d in sys.argv[1:]:
    print('##',d);n=0
    for f in sorted(glob.glob(d+'/v_*.pkl'),key=lambda f:int(re.findall(r'\d+',f)[-1])):
        for q in pickle.load(open(f,'rb')):
            w=re.findall(r"[A-Za-z']+",q[1]);h=[x for x in w if x.lower() in W]
            if h:print(n,h,'|',q[1][:110],'|',q[3][:260])
            n+=1
