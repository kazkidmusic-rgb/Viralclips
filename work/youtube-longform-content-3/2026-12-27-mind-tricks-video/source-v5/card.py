"""Number card with one REAL PHOTO, the same in every video. All that changes is in photos/cards.json:
{"video": "<name of this video's folder>", "cards": {"10": {"name","place","photo","maker","licence","source","crop":{"cx","cy","z","fit"},"sha256"}}}
check(video) stops with an error when something is missing, or when a photo is not the one that was chosen for this video."""
import json,os,hashlib,glob
from land import *
import s1
NEED=('name','place','photo','maker','licence','source','crop','sha256');CROP=dict(cx=.5,cy=.5,z=1.,fit=False)
sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
def check(video,path='photos/cards.json',n=10):
    d=json.load(open(path));C=d.get('cards',{});e=[]
    if d.get('video')!=video:e.append(f"cards.json belongs to {d.get('video')!r}, not to {video!r}")
    e+=[f'card {i} is missing' for i in range(1,n+1) if str(i) not in C]+[f'card {k} does not belong in this countdown' for k in C if k not in map(str,range(1,n+1))];seen={}
    for k,q in C.items():
        m=[x for x in NEED if x not in q or q[x] in ('',None)];e+=[f'card {k}: {x} is missing' for x in m]
        if 'crop' in q and set(CROP)-set(q['crop']):e.append(f'card {k}: crop needs cx, cy, z and fit')
        if 'photo' in m or 'sha256' in m:continue
        if os.path.basename(q['photo'])!=q['photo'] or os.path.islink('photos/'+q['photo']):e.append(f'card {k}: the photo has to be in the photos folder of this video');continue
        g={**CROP,**q['crop']}
        if not(0<=g['cx']<=1 and 0<=g['cy']<=1 and 1<=g['z']<=4 and isinstance(g['fit'],bool)):e.append(f'card {k}: crop values are not possible')
        p='photos/'+q['photo']
        if not os.path.exists(p):e.append(f'card {k}: {p} does not exist');continue
        if sha(p)!=q['sha256']:e.append(f'card {k}: {p} is not the photo that was checked')
        if q['sha256'] in seen:e.append(f"card {k}: same photo as card {seen[q['sha256']]}")
        seen[q['sha256']]=k
    if e:raise SystemExit('CARDS NOT RIGHT\n- '+'\n- '.join(e))
    return C
NOTE={'7':'A MARK FLASHES ONCE A SECOND','4':'A SPIRAL TURNS FOR 25 SECONDS','3':'THE PICTURE BLINKS'}
class Card2:
    """number card with one REAL PHOTO; long pictures are shown whole on white, pan = where to look"""
    def __init__(s,num,q):
        g={**CROP,**q['crop']};s.a=(str(num),q['name'],q['place'],q['maker']+' · '+q['licence']);s.im=skia.Image.open('photos/'+q['photo']);s.fit,s.cy,s.cx,s.z=g['fit'],g['cy'],g['cx'],g['z'];s.photo=True;s.kind=q.get('kind','REAL PHOTO')
    def draw(s,c,t,i):
        n,name,place,cr=s.a;c.drawPaint(pt(YE))
        for j in range(-3,16):c.drawPath(poly([(j*190+t*26,-20),(j*190+80+t*26,-20),(j*190-420+t*26,1100),(j*190-500+t*26,1100)]),pt('F9BE28'))
        k=back((t-.15)/.35)
        k=sm((t-.3)/.5)
        if k>0:c.saveLayerAlpha(None,int(255*k));c.translate(410,470);c.rotate(-4);text(c,n,20,300,860 if n!='10' else 800,dk(YE,.5),.45);text(c,n,0,280,860 if n!='10' else 800,NV);c.restore()
        e=sm((t-.3)/.5)
        if e>0:
            c.saveLayerAlpha(None,int(255*e));c.translate(1330,452);c.rotate(3.2+.4*sin(t*1.2));w,h=960,620;c.drawRect(skia.Rect.MakeXYWH(-w/2+14,-h/2+18,w,h+60),pt(NV,.25));c.drawRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h+60),pt('FFFFFF'));aw,ah=w-48,h-40;box=skia.Rect.MakeXYWH(-aw/2,-h/2+24,aw,ah)
            if not s.photo or s.im is None:c.drawRect(box,pt(NV));question(c,0,-h/2+24+ah/2,430,(t-1.0)/.4)
            else:
                iw,ih=s.im.width(),s.im.height();sp_=skia.SamplingOptions(skia.CubicResampler.Mitchell());c.save();c.clipRect(box)
                if s.fit:c.drawRect(box,pt('FFFFFF'));q=min(aw/iw,ah/ih)*(.97+.008*t);c.drawImageRect(s.im,skia.Rect.MakeXYWH(-iw*q/2,-h/2+24+ah/2-ih*q/2,iw*q,ih*q),sp_)
                else:q=max(aw/iw,ah/ih)*s.z*(1.02+.016*t);dw,dh=iw*q,ih*q;x=min(0,max(aw-dw,aw/2-dw*s.cx));y=min(0,max(ah-dh,ah/2-dh*s.cy));c.drawImageRect(s.im,skia.Rect.MakeXYWH(-aw/2+x,-h/2+24+y,dw,dh),sp_)
                c.restore();text(c,s.kind,-aw/2,h/2+38,36,NV,al='l')
                f=skia.Font(skia.Typeface.MakeFromFile('../fnt/bcs.ttf'),25);wd_=f.measureText(cr);c.drawString(cr,aw/2-wd_,h/2+37,f,pt('46507A'))
            c.restore()
        e=sm((t-.3)/.5)
        if e>0:
            x=0;w=max(font(104).measureText(name),font(46,600).measureText(place))+190;c.saveLayerAlpha(None,int(255*e));c.drawPath(poly([(0,862),(w+50,862),(w,1034),(0,1034)]),pt(NV));text(c,name,90,946,104,'FFFFFF',al='l');text(c,place,92,1008,46,CY,al='l',w=600);c.restore()
        if n in NOTE:
            import run,math;T0=dict(zip(run.NAME,run.T0));z=math.ceil(3.25+T0['card%d'%(int(n)-1)]);c.drawPath(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(1080,896,760,136),20,20)),pt('FFFFFF'));text(c,NOTE[n],1460,952,50,NV);text(c,'TO SKIP, GO TO %d:%02d'%(z//60,z%60),1460,1012,50,'C0302B')
