"""what the finished video must be, taken from the source and not from the video itself. In src/, right after making it:
    python export_plan.py <video.mp4>     -> <video.mp4>.plan.json"""
import sys,json,hashlib,subprocess,os
sys.path.insert(0,os.getcwd());import run
V=sys.argv[1];intro=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',os.environ.get('PARTS','../parts')+'/logo-intro.mp4'],capture_output=True,text=True,check=True).stdout.strip().strip(','))
json.dump(dict(sha256=hashlib.sha256(open(V,'rb').read()).hexdigest(),fps=run.FPS,intro_frames=intro,voice_frames=round(run.END*run.FPS),width=1920,height=1080),open(V+'.plan.json','w'),indent=1);print(open(V+'.plan.json').read())
