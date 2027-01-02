import sys,run,skia,land,subprocess
back,tn=sys.argv[1],float(sys.argv[2]);src=open('land.py').read()
dim=sys.argv[4]
if back!='-':
    ns=vars(land);code=src[src.index('def pageturn('):];code=code[:code.index('\ndef ',5)] if '\ndef ' in code[5:] else code;exec(code.replace("FFF8E8",back if back!="x" else "FFF8E8").replace(".35*(1-u)",dim+"*(1-u)"),ns);run.pageturn=land.pageturn
for k in run.TURN:run.TURN[k]*=tn
P=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1920x1080 -r 24 -i - -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p ft{sys.argv[3]}.mp4",shell=True,stdin=subprocess.PIPE)
sf=skia.Surface(1920,1080)
for a in(29,234.4,281.8,142.4,387.6):
    for n in range(int(a*24)-78,int(a*24)-78+66):run.frame(n,sf.getCanvas());P.stdin.write(sf.makeImageSnapshot().tobytes())
P.stdin.close();P.wait()
