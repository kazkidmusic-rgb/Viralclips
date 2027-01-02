"""puts end screen v2 (S-608) in an approved video. every picture before the ending, the voice, the music and the length stay the same data.
usage: python3 newend.py <key> <old video> <new video>     needs ending.py (S-608 source) and land.py + kit (conspiracy video source) on PYTHONPATH"""
import sys,subprocess,hashlib,struct,skia,av
import ending
K,OLD,NEW=sys.argv[1:4]
# first new frame (a keyframe in the old file), total frames, frame of the ending at that point, moment the logo moves up (s), colour matrix
C=dict(alien=(15898,16158,0,2.25,'bt601','bt470bg'),animal=(15899,16193,3,81/24,'bt601','bt470bg'),places=(15544,15822,0,81/24,'bt601','bt470bg'),mind=(17113,17393,0,81/24,'bt709','bt709'))[K]
cut,N,off,ending.JOIN,mat,vui=C;n=N-cut;B=NEW+'.part.mp4'
x=f'stitchable=1:open-gop=0:colormatrix={vui}'+(':colorprim=bt709:transfer=bt709' if K=='mind' else ':sps-id=1')+':range=tv'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r','24','-i','-','-vf',f'scale=out_color_matrix={mat}:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,setsar=1','-c:v','libx264','-preset','slow','-tune','animation','-crf','17','-maxrate','6M','-bufsize','12M','-g','240','-x264-params',x,'-video_track_timescale','12288',B],stdin=subprocess.PIPE)
FADE=.8
def soft(c,t):
    """S-608 end screen v2, same places; the big logo fades into the finished layout instead of moving there (fewer flashes)"""
    J=ending.JOIN;u=t-J;ending.JOIN=1e6;ending.draw(c,t)
    if u>0:
        ending.JOIN=t-10;c.saveLayerAlpha(None,int(round(255*ending.sm(u/FADE))));ending.draw(c,t);c.restore()
    ending.JOIN=J
sf=skia.Surface(1920,1080)
for i in range(n):
    c=sf.getCanvas();c.clear(0xFF000000);c.save();soft(c,(i+off)/24);c.restore();p.stdin.write(sf.makeImageSnapshot().convert(colorType=skia.kRGBA_8888_ColorType).tobytes())
p.stdin.close();assert p.wait()==0
def sets(e):  # headers in an avcC box
    r=[[],[]];i=5
    for k in(0,1):
        m=e[i]&(31 if k==0 else 255);i+=1
        for _ in range(m):l=struct.unpack('>H',e[i:i+2])[0];r[k].append(e[i+2:i+2+l]);i+=2+l
    return r,e[i:]
a=av.open(OLD);b=av.open(B);va,vb=a.streams.video[0],b.streams.video[0];ea,eb=bytes(va.codec_context.extradata),bytes(vb.codec_context.extradata)
(sa,pa),tail=sets(ea);(sb,pb),_=sets(eb);S_=sa+[q for q in sb if q not in sa];P_=pa+[q for q in pb if q not in pa]
ex=ea[:5]+bytes([0xE0|len(S_)])+b''.join(struct.pack('>H',len(q))+q for q in S_)+bytes([len(P_)])+b''.join(struct.pack('>H',len(q))+q for q in P_)+tail
o=av.open(NEW,'w',options={'movflags':'+faststart'});ov=o.add_stream_from_template(va);ov.codec_context.extradata=ex;ov.time_base=va.time_base;oa=o.add_stream_from_template(a.streams.audio[0])
old=[q for q in a.demux(va) if q.size];new=[q for q in b.demux(vb) if q.size];tb=va.time_base;f=int(1/(24*tb));assert len(old)==N and len(new)==n and old[cut].is_keyframe and old[cut].pts==cut*f,(len(old),len(new),old[cut].pts)
fb=int(1/(24*vb.time_base));V=old[:cut]
for q in new:q.pts,q.dts=q.pts//fb*f+cut*f,q.dts//fb*f+cut*f;q.time_base=tb;q.duration=f;V.append(q)
assert all(s.dts<t.dts for s,t in zip(V,V[1:])) and sorted(q.pts for q in V)==[i*f for i in range(N)]
a2=av.open(OLD);au=[q for q in a2.demux(a2.streams.audio[0]) if q.size]
for q in V:q.stream=ov
for q in au:q.stream=oa
for q in sorted(V+au,key=lambda q:float(q.dts*q.time_base)):o.mux(q)
o.close();print(K,'headers',len(S_),len(P_),'| all three places complete from',round(cut/24-off/24+ending.JOIN+FADE,2),'to',round(N/24,2),'| sha',hashlib.sha256(open(NEW,'rb').read()).hexdigest())
