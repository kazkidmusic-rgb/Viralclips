import bpy,numpy as np,sys,math,time,os
from mathutils.kdtree import KDTree
ST=sys.argv[1];FR=sys.argv[2];HERE='/tmp/claude-0/s/629162358882/scratchpad/s10/';S=dict(np.load(HERE+'sim.npz'));RES=float(sys.argv[3]) if len(sys.argv)>3 else 1
nz=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9);rng=np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;R=sc.render;R.engine='CYCLES';R.resolution_x=int(1280*RES);R.resolution_y=int(720*RES);sc.cycles.device='CPU';R.film_transparent=False;sc.view_settings.view_transform='Standard'
FLAT=ST in('flat','paper');TOON=ST in('flat','comic');LOW=ST=='low';STEP=2 if ST in('clay','paper','blocks') else 1
sc.cycles.samples=dict(film=8,doc=8,clay=8,low=8,paper=8,flat=8,comic=8,felt=10,blocks=8,glow=8)[ST];sc.cycles.use_denoising=not TOON;sc.cycles.max_bounces=2;sc.cycles.use_light_tree=False;sc.cycles.transparent_max_bounces=6;R.use_persistent_data=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.06
P=dict(   # palette per look
 film=dict(octo='F2603A',spot='FF9A5C',under='FFD0B0',suit='2B6FD6',trim='FFC93C',tank='FFC22E',hair='5A2E1A',skin='F2B48C',sand='E9CF9A',rock='7C6F86',c1='FF5C8A',c2='FF9F45',c3='A06CF0',weed='3FB56B',fish='FFD23F',fog='1D8FBF',top='8DE3EE'),
 doc=dict(octo='8A3B28',spot='C98A62',under='D9B79C',suit='15181C',trim='2C3138',tank='B9A23A',hair='1B1410',skin='B98A6C',sand='8E8468',rock='4B4A44',c1='7B3E44',c2='8A6A3A',c3='54506A',weed='3E5230',fish='9AA6A8',fog='14606F',top='62BFC2'),
 clay=dict(octo='E8553F',spot='F58B5E',under='F9C9A6',suit='3C78C8',trim='F6C445',tank='F2B233',hair='4A2C20',skin='F0B690',sand='E6C88E',rock='8A8FA0',c1='F0678F',c2='F29B45',c3='9A74D6',weed='5BB56A',fish='FFD25A',fog='4FA8C8',top='9AD8E2'),
 low=dict(octo='FF6B4A',spot='FF8F66',under='FFC7A3',suit='3563C9',trim='FFD04D',tank='FFC62E',hair='5C3326',skin='F2B896',sand='F0D8A4',rock='7F88A6',c1='FF6F9C',c2='FFA552',c3='A57BF2',weed='45C08A',fish='FFE066',fog='2BA3C4',top='A6ECEC'),
 paper=dict(octo='E8553A',spot='F27B52',under='FBCFAE',suit='2F5FA8',trim='F4B73B',tank='F4B73B',hair='4B2B22',skin='F0B48E',sand='EBCB8B',rock='5F6C8C',c1='E8648C',c2='F0944A',c3='8D6BC4',weed='3E9B72',fish='F8D35E',fog='2A7FA3',top='9AD4DC'),
 flat=dict(octo='FF5B4D',spot='FF8A6B',under='FFC2A1',suit='FFC93B',trim='23336B',tank='F2F5FA',hair='5B2A86',skin='FFBE98',sand='F7B267',rock='1F5F8B',c1='FF7BA5',c2='FFA94D',c3='8C6BF2',weed='18B08C',fish='FFE16B',fog='1484B8',top='38C6D9'),
 comic=dict(octo='F4442E',spot='FF9A2E',under='FFD9A8',suit='2541B2',trim='FFD400',tank='FFD400',hair='2B1140',skin='F7B58B',sand='F5C76B',rock='5B4B8A',c1='FF3D81',c2='FF8A00',c3='7A3FF2',weed='00A878',fish='FFE600',fog='0E86D4',top='4FE0E6'),
 felt=dict(octo='E4573D',spot='F08A5C',under='F7CDAE',suit='3D6DB5',trim='F2BE4A',tank='EFB53A',hair='5A3324',skin='EFB792',sand='E8CF9C',rock='8D8AA3',c1='E8708F',c2='EE9C52',c3='9B7FCB',weed='5FA873',fish='F6D463',fog='5AAFC6',top='A9DBE0'),
 blocks=dict(octo='F0563A',spot='FF8552',under='FFC79C',suit='2E62C4',trim='FFC833',tank='FFC833',hair='5B3323',skin='EFB28A',sand='EBD08F',rock='7C8296',c1='FF6A98',c2='FF9C43',c3='9B6DEB',weed='3FAE66',fish='FFDC4A',fog='2C96C2',top='9CE4EC'),
 glow=dict(octo='0A2C6E',spot='36F1FF',under='B14CFF',suit='08112A',trim='FF4FA0',tank='1B2A55',hair='35105A',skin='3A4B86',sand='0A1838',rock='0B1230',c1='FF3FA4',c2='39FFC2',c3='7C5CFF',weed='14D3A0',fish='7DF9FF',fog='020817',top='0B2A5A'))[ST]
def C(h,k=1):
    v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)*k) for x in v)+(1,)
# ---------------------------------------------------------------- materials
frame_nodes=[]
def mat(key,col,rough=.45,sss=0,bump=0,bscale=12,sheen=0,metal=0,emit=0,spots=None,under=None,caust=0,fogk=1,coat=0,ramp3=None,coords='Object'):
    m=bpy.data.materials.new(key);
    try:m.use_nodes=True
    except Exception:pass
    N=m.node_tree.nodes;L=m.node_tree.links;N.clear();out=N.new('ShaderNodeOutputMaterial');new=lambda t,**k:[(n:=N.new('ShaderNode'+t)),[setattr(n,a,b) for a,b in k.items()]][0]
    def mix(f,a,b):
        n=new('MixRGB');[L.new(v,n.inputs[i]) if hasattr(v,'links') or hasattr(v,'node') else setattr(n.inputs[i],'default_value',v) for i,v in enumerate((f,a,b))];return n.outputs[0]
    def attr(a):n=new('Attribute');n.attribute_name=a;return n
    def noise(sc_,det=3,vec=None,w=None):
        n=new('TexNoise');n.inputs['Scale'].default_value=sc_;n.inputs['Detail'].default_value=det
        if vec is not None:L.new(vec,n.inputs['Vector'])
        if w:n.noise_dimensions='4D';frame_nodes.append(n)
        return n
    def ramp(inp,a,b,const=False):
        r=new('ValToRGB');e=r.color_ramp.elements;e[0].position,e[1].position=a,b;e[0].color=(0,0,0,1);e[1].color=(1,1,1,1);r.color_ramp.interpolation='CONSTANT' if const else 'LINEAR';L.new(inp,r.inputs[0]);return r.outputs[0]
    tc=new('TexCoord');vec=attr('rest').outputs['Vector'] if coords=='rest' else tc.outputs['Object'];c=C(col)
    if spots:
        s1=C(spots);n=noise(3.2 if ST!='doc' else 5,2 if ST!='doc' else 8,vec);sharp=(.56,.60) if ST!='doc' else (.42,.72);f=ramp(n.outputs[0],*sharp,const=TOON);c=mix(f,c,s1)
        if ST=='doc':n2=noise(26,4,vec);c=mix(ramp(n2.outputs[0],.5,.7),c,C('4A1A14'))
    if under:c=mix(ramp(attr('under').outputs['Fac'],.55,.72 if not TOON else .56,const=TOON),c,C(under))
    if ST=='felt' and key!='bg':c=mix(ramp(noise(60,2,vec).outputs[0],.3,.7),c,C(col,1.35)) if not hasattr(c,'node') else c
    if TOON:
        g=new('NewGeometry');d=new('VectorMath',operation='DOT_PRODUCT');L.new(g.outputs['Normal'],d.inputs[0]);l=nz(np.array([.45,-.55,.8]));d.inputs[1].default_value=tuple(l);h=lambda k:(mix(1.0,c,(k,k,k,1)))
        def mul(k):
            n=new('MixRGB');n.blend_type='MULTIPLY';n.inputs[0].default_value=1
            if hasattr(c,'node'):L.new(c,n.inputs[1])
            else:n.inputs[1].default_value=c
            n.inputs[2].default_value=k;return n.outputs[0]
        sh=(.42,.36,.62,1) if ST=='comic' else (.60,.55,.78,1);lit=mix(ramp(d.outputs['Value'],-.02 if 0 else .02,.04,True),mul(sh),mul((1,1,1,1)))
        if emit:lit=mul((1,1,1,1))
        if ST=='comic' and not emit:lit=mix(ramp(d.outputs['Value'],.80,.82,True),lit,mix(.45,mul((1,1,1,1)),(1,1,1,1)))
        sfc=new('Emission');L.new(lit,sfc.inputs[0]);sfc=sfc.outputs[0]
    else:
        b=new('BsdfPrincipled');I=b.inputs
        L.new(c,I['Base Color']) if hasattr(c,'node') else setattr(I['Base Color'],'default_value',c)
        I['Roughness'].default_value=rough;I['Metallic'].default_value=metal
        if sss and ST in('film',) and key in('octo','skin'):I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.5,.2,.12);I['Subsurface Scale'].default_value=.12
        if sheen:I['Sheen Weight'].default_value=sheen;I['Sheen Roughness'].default_value=.4
        if coat:I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.12
        if bump:
            bp=new('Bump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.05;n=noise(bscale,6 if ST=='doc' else 3,vec,w=ST=='clay');L.new(n.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],I['Normal'])
            if ST=='clay':          # finger marks
                w=new('TexWave');w.inputs['Scale'].default_value=9;w.inputs['Distortion'].default_value=9;L.new(vec,w.inputs['Vector']);b2=new('Bump');b2.inputs['Strength'].default_value=.10;b2.inputs['Distance'].default_value=.02;L.new(w.outputs[0],b2.inputs['Height']);L.new(bp.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],I['Normal'])
        if emit:I['Emission Strength'].default_value=emit;(L.new(c,I['Emission Color']) if hasattr(c,'node') else setattr(I['Emission Color'],'default_value',c))
        if ST=='glow' and not emit:                         # see-through animal with a glowing edge and glowing dots
            lw=new('LayerWeight');lw.inputs[0].default_value=.35;e=mix(ramp(lw.outputs['Facing'],.35,.95),(0,0,0,1),C(P['spot'] if key in('octo','sucker') else P['trim'] if key!='rock' else '122A66'));
            if key=='octo':v=new('TexVoronoi');v.inputs['Scale'].default_value=9;L.new(vec,v.inputs['Vector']);inv=new('Math',operation='LESS_THAN');inv.inputs[1].default_value=.16;L.new(v.outputs['Distance'],inv.inputs[0]);e=mix(inv.outputs[0],e,C('8CFFF4',2.5))
            L.new(e,I['Emission Color']);I['Emission Strength'].default_value=1.5 if key in('octo','sucker') else 1.3 if key not in('rock','sand') else .25
        sfc=b.outputs[0]
        if caust:
            t=noise(1.6,2,tc.outputs['Object'],w=True) if ST!='clay' else noise(1.6,2,tc.outputs['Object']);vv=new('TexVoronoi',feature='SMOOTH_F1');vv.inputs['Scale'].default_value=1.7;va=new('VectorMath',operation='MULTIPLY_ADD');L.new(t.outputs['Color'],va.inputs[0]);va.inputs[1].default_value=(1.1,1.1,1.1);L.new(tc.outputs['Object'],va.inputs[2]);L.new(va.outputs[0],vv.inputs['Vector']);pw=new('Math',operation='POWER');L.new(vv.outputs['Distance'],pw.inputs[0]);pw.inputs[1].default_value=3.4
            em=new('Emission');em.inputs[0].default_value=C(P['top']);ml=new('Math',operation='MULTIPLY');ml.inputs[1].default_value=caust;L.new(pw.outputs[0],ml.inputs[0]);L.new(ml.outputs[0],em.inputs[1]);ad=new('AddShader');L.new(sfc,ad.inputs[0]);L.new(em.outputs[0],ad.inputs[1]);sfc=ad.outputs[0]
    fd=dict(film=.028,doc=.075,clay=0,low=.030,paper=0,flat=0,comic=.0,felt=.02,blocks=.028,glow=.04)[ST]*fogk
    if fd:
        cd=new('CameraData');a=new('Math',operation='SUBTRACT');L.new(cd.outputs['View Distance'],a.inputs[0]);a.inputs[1].default_value=8.0;a2=new('Math',operation='MAXIMUM');L.new(a.outputs[0],a2.inputs[0]);a2.inputs[1].default_value=0;b_=new('Math',operation='MULTIPLY');L.new(a2.outputs[0],b_.inputs[0]);b_.inputs[1].default_value=-fd*2.1;e_=new('Math',operation='EXPONENT');L.new(b_.outputs[0],e_.inputs[0]);o=new('Math',operation='SUBTRACT');o.inputs[0].default_value=1;L.new(e_.outputs[0],o.inputs[1])
        em=new('Emission');em.inputs[0].default_value=C(P['fog']);mx=new('MixShader');L.new(o.outputs[0],mx.inputs[0]);L.new(sfc,mx.inputs[1]);L.new(em.outputs[0],mx.inputs[2]);sfc=mx.outputs[0]
    L.new(sfc,out.inputs[0]);return m
def ink():
    m=bpy.data.materials.new('ink')
    try:m.use_nodes=True
    except Exception:pass
    N=m.node_tree.nodes;L=m.node_tree.links;N.clear();o=N.new('ShaderNodeOutputMaterial');g=N.new('ShaderNodeNewGeometry');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=C('140A26');t=N.new('ShaderNodeBsdfTransparent');x=N.new('ShaderNodeMixShader');L.new(g.outputs['Backfacing'],x.inputs[0]);L.new(e.outputs[0],x.inputs[1]);L.new(t.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0]);return m
B=dict(film=dict(rough=.32,sss=.25,coat=.35,bump=.10,bscale=14),doc=dict(rough=.42,sss=.12,coat=.25,bump=.55,bscale=16),clay=dict(rough=.62,bump=.28,bscale=5,sss=.08),low=dict(rough=.7),paper=dict(rough=.95,bump=.25,bscale=40),flat={},comic={},felt=dict(rough=1,sheen=.6,bump=.5,bscale=70),blocks=dict(rough=.4,coat=.2),glow=dict(rough=.25))[ST]
MB=dict(B);MB.pop('sss',0);MB.pop('coat',0)
M=dict(octo=mat('octo',P['octo'],spots=P['spot'],under=P['under'],coords='rest',**B),sucker=mat('sucker',P['under'],**B),lid=mat('lid',{'glow':'123C8A','doc':'74452F'}.get(ST,P['octo']),**{**MB,'bump':0}),suit=mat('suit',P['suit'],**{**MB,'rough':.6 if ST!='felt' else 1}),trim=mat('trim',P['trim'],**{**MB,'rough':.5}),tank=mat('tank',P['tank'],**({**MB,'rough':.3,'metal':.0 if ST not in('doc',) else .4,'coat':.4} if ST in('film','doc','blocks') else MB)),hair=mat('hair',P['hair'],**{**MB,'rough':.5 if ST in('film','doc') else MB.get('rough',.6)}),skin=mat('skin',P['skin'],**{**B,'bump':0 if ST!='clay' else .2}),
 dark=mat('dark','12141C',rough=.25),white=mat('white','F6F3EC' if ST!='doc' else 'B59A5C',rough=.2,coat=.5 if not TOON else 0),iris=mat('iris',{'doc':'C79A3C','glow':'7DF9FF'}.get(ST,'F2B62C'),rough=.2,emit=2 if ST=='glow' else 0),glass=mat('glass','7FD8F2',rough=.08,coat=.6,emit=.15 if ST!='glow' else .8),shine=mat('shine','FFFFFF',emit=1.6),
 sand=mat('sand',P['sand'],rough=.9,bump=.5 if ST not in('low','blocks') else 0,bscale=9,caust={'film':1.5,'doc':1.1,'low':.5,'felt':0,'clay':0,'blocks':0}.get(ST,0)),rock=mat('rock',P['rock'],rough=.85,bump=.8 if ST in('film','doc') else .3 if ST in('clay','felt') else 0,bscale=5,caust={'film':.7,'doc':.3}.get(ST,0)),c1=mat('c1',P['c1'],**{**MB,'emit':.9 if ST=='glow' else 0}),c2=mat('c2',P['c2'],**{**MB,'emit':.9 if ST=='glow' else 0}),c3=mat('c3',P['c3'],**{**MB,'emit':.7 if ST=='glow' else 0}),weed=mat('weed',P['weed'],**{**MB,'emit':.35 if ST=='glow' else 0}),fish=mat('fish',P['fish'],**{**MB,'emit':1.2 if ST=='glow' else 0}),bub=mat('bub','CFF6FF',rough=.05,emit=.35,coat=.5))
INK=ink() if ST=='comic' else None
# ---------------------------------------------------------------- meshes
class Obj:
    def __init__(s,name,m,smooth=True,line=.018):s.me=bpy.data.meshes.new(name);s.o=bpy.data.objects.new(name,s.me);sc.collection.objects.link(s.o);s.m=M[m];s.k=m;s.n=-1;s.smooth=smooth and ST not in('low',);s.line=line;s.src=None
    def set(s,v,f,att=None):
        """v (n,3), f (k,4) or (k,3)"""
        v=np.asarray(v,np.float32)
        if (len(v),len(f))!=s.n:
            s.me.clear_geometry();s.me.from_pydata(v.tolist(),[],[tuple(q) for q in np.asarray(f).tolist()]);s.me.materials.clear();s.me.materials.append(s.m)
            if s.smooth:s.me.shade_smooth()
            s.n=(len(v),len(f))
            if INK and s.line and not s.o.modifiers:s.me.materials.append(INK);q=s.o.modifiers.new('ink','SOLIDIFY');q.thickness=s.line;q.offset=1;q.use_flip_normals=True;q.material_offset=1;q.use_rim=False
            elif INK and s.line:s.me.materials.append(INK)
        else:s.me.vertices.foreach_set('co',v.ravel())
        if att:
            for a,x in att.items():
                x=np.asarray(x,np.float32);A=s.me.attributes.get(a) or s.me.attributes.new(a,'FLOAT_VECTOR' if x.ndim==2 else 'FLOAT','POINT');A.data.foreach_set('vector' if x.ndim==2 else 'value',x.ravel())
        s.me.update()
def join(parts):
    V=[];F=[];n=0
    for v,f in parts:V.append(v);F.append(np.asarray(f)+n);n+=len(v)
    return np.concatenate(V),np.concatenate(F)
def tube(p,r,k=14,n0=None,cap=True):
    """round tube along points p with radii r; returns verts, quads, ring direction"""
    if LOW:k=5
    T=nz(np.gradient(p,axis=0));n=nz(np.cross(T[0],[.3,.9,.2])) if n0 is None else nz(n0-T[0]*(n0@T[0]));Ns=[]
    for t in T:n=nz(n-t*(n@t));Ns.append(n)
    Ns=np.array(Ns);Bs=np.cross(T,Ns);a=np.arange(k)*2*np.pi/k;d=np.cos(a)[None,:,None]*Ns[:,None]+np.sin(a)[None,:,None]*Bs[:,None];r=np.broadcast_to(r,(len(p),))
    q=p[:,None]+d*r[:,None,None]
    if cap:
        def cp(i,s_):c=p[i]+T[i]*s_*r[i]*.7;return (q[i]-p[i])*.68+p[i]+T[i]*s_*r[i]*.55,np.repeat(c[None],k,0)
        a1,a0=cp(0,-1);b1,b0=cp(-1,1);q=np.concatenate([a0[None],a1[None],q,b1[None],b0[None]]);d=np.concatenate([d[:1],d[:1],d,d[-1:],d[-1:]])
    m=len(q);i=np.arange(m-1)[:,None]*k;j=np.arange(k)[None];jn=(j+1)%k;f=np.stack([i+j,i+jn,i+k+jn,i+k+j],-1).reshape(-1,4);return q.reshape(-1,3),f,d.reshape(-1,3),Ns
_sp={}
def sphere(c,ax3,rad,n=(24,14)):
    """ellipsoid: axes rows ax3 (3,3), radii rad"""
    if LOW:n=(8,5)
    if n not in _sp:
        th=np.linspace(0,np.pi,n[1]+1);ph=np.arange(n[0])*2*np.pi/n[0];v=np.stack([np.sin(th)[:,None]*np.cos(ph),np.sin(th)[:,None]*np.sin(ph),np.repeat(np.cos(th)[:,None],n[0],1)],-1).reshape(-1,3);k=n[0];i=np.arange(n[1])[:,None]*k;j=np.arange(k)[None];jn=(j+1)%k;_sp[n]=(v,np.stack([i+j,i+k+j,i+k+jn,i+jn],-1).reshape(-1,4))
    v,f=_sp[n];return c+(v*np.asarray(rad))@np.asarray(ax3),f
OB={}
def put(name,m,v,f,att=None,**k):
    if name not in OB:OB[name]=Obj(name,m,**k)
    if FLAT and name not in STATIC:v=card(name,v)
    OB[name].set(v,f,att)
STATIC=set();LAY=dict(octo=.9,sucker=.9,eyew=.79,iris=.76,pupil=.73,shine=.70,lid=.685,suit=2.0,trim=1.93,tank=2.1,hair=1.78,head=1.84,glass=1.72,maskr=1.76,fins=2.05,hand=1.9,fish=2.3,fish2=2.33,bub=.6)
OY=[0]
def card(name,v):
    k=name.split('_')[0];b=LAY.get(k,0);v=np.array(v);v[:,1]=b+(v[:,1]-(OY[0] if k in('octo','sucker') else v[:,1].mean()))*(.035 if ST=='paper' else .02);return v
# octopus body in its own coordinates, then placed
def octo(i):
    a,e1,e2=S['ax'][i],S['e1'][i],S['e2'][i];pos=S['pos'][i];c=S['c'][i];up=a;F=nz(np.array([.28,-1,-.12])-a*(np.array([.28,-1,-.12])@a));side=np.cross(F,a);parts=[];rest=[];und=[]
    doc=ST=='doc';mr=.50*(1-.17*c);ml=.62*(1+.07*c)
    v,f=sphere(np.zeros(3),np.eye(3),(1,1,1),(40,26));t=(v[:,2]+1)/2;pr=(.74+.40*np.sin(np.clip(t,0,1)*np.pi*.9+.15));lean=.10*np.sin(S['t'][i]*3.7-1)*(t**2)
    w=pos+a*.56+(v[:,:1]*mr*pr[:,None])*side+(v[:,1:2]*mr*pr[:,None]*.92)*F+(v[:,2:]*ml)*a-F*(t**2*(.16+lean))[:,None];parts.append((w,f));rest.append(v*1.1);und.append(np.zeros(len(v)))
    v,f=sphere(pos-a*.02,np.array([side,F,a]),(.36,.33,.34),(28,18));parts.append((v,f));rest.append(_sp[(8,5) if LOW else (28,18)][0]*.8+3);und.append(np.zeros(len(v)))
    suck=[]
    for j in range(8):
        p=S['arms'][i,j];u=np.linspace(0,1,26);r=(.112*(1-u)**.8+.012 if ST in('flat','paper','blocks') else .100*(1-u)**.8+.027)+.06*np.exp(-u*11);rd=-S['rad'][i,j];v,f,d,Ns=tube(p,r,14,rd);kk=len(v)//30 if not LOW else 5;T=nz(np.gradient(p,axis=0));uu=np.repeat(np.concatenate([[0,0],u,[1,1]]),len(v)//30);Nr=np.repeat(np.concatenate([Ns[:1],Ns[:1],Ns,Ns[-1:],Ns[-1:]]),len(v)//30,0);un=(d*Nr).sum(1);ang=np.arctan2((d*np.cross(np.repeat(np.concatenate([T[:1],T[:1],T,T[-1:],T[-1:]]),len(v)//30,0),Nr)).sum(1),un);parts.append((v,f));rest.append(np.stack([uu*2.2+j*4,np.cos(ang)*.3,np.sin(ang)*.3],1));und.append((un+1)/2)
        for s in np.linspace(.07,.93,15 if not LOW else 7):
            x=s*25;q=int(x);g=x-q;P0=p[q]*(1-g)+p[min(q+1,25)]*g;nn=nz(Ns[q]*(1-g)+Ns[min(q+1,25)]*g);tt=T[q];bb=np.cross(tt,nn);rr=np.interp(s,u,r)
            for sg in(-1,1):n2=nz(nn+bb*sg*.52);suck.append(sphere(P0+n2*rr*.93,np.array([np.cross(n2,tt),tt,n2]),(rr*.36,rr*.36,rr*.20),(10,6)))
    v,f=join(parts);rest=np.concatenate(rest);und=np.concatenate(und);return v,f,rest,und,join(suck),(pos,a,F,side)
def eyes(i,fr):
    pos,a,F,side=fr;OY[0]=pos[1];t=S['t'][i];k={'doc':.62,'film':1.12,'clay':1.05,'felt':1.05}.get(ST,1.);cl=max([0]+[1-abs(t-b)/.13 for b in(.9,3.1) if abs(t-b)<.13]);W=[];I=[];Pp=[];Sh=[];Ld=[]
    for sg in(-1,1):
        n=nz(F*.86+side*sg*.52+a*.12);c=pos+a*.10+n*(.31 if ST!='doc' else .33);u=nz(a-n*(a@n));s_=np.cross(u,n);ax3=np.array([s_,u,n]);r=.145*k;W.append(sphere(c,ax3,(r,r*1.08,r*.72),(22,14)));look=nz(n+side*.18+a*.05)
        al=np.linspace(0,np.pi,17);fi=np.linspace(-.9,.42+(0 if ST!='doc' else .25)+1.95*cl,9);Rr=r*1.13;q=np.stack([c+Rr*(math.cos(x)*s_+math.sin(x)*(math.cos(y)*u*1.04+math.sin(y)*n*.94)) for y in fi for x in al]);ii=np.arange(8)[:,None]*17;jj=np.arange(16)[None];Ld.append((q,np.stack([ii+jj,ii+jj+1,ii+18+jj,ii+17+jj],-1).reshape(-1,4)))
        if 1:
            e=c+n*r*.50;I.append(sphere(e,ax3,(r*.66,r*.70,r*.30),(20,12)));Pp.append(sphere(e+n*r*.17,ax3,((r*.42,r*.15,r*.18) if ST in('doc',) else (r*.38,r*.44,r*.18)),(18,10)));Sh.append(sphere(e+n*r*.32+u*r*.24+s_*r*.2,ax3,(r*.13,)*3,(10,6)))
    return W,I,Pp,Sh,Ld
def remesh(v,f,rest,und,vox,sm_it=5):
    if 'src' not in OB:
        me=bpy.data.meshes.new('src');o=bpy.data.objects.new('src',me);sc.collection.objects.link(o);o.hide_render=True;q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=vox;q.use_smooth_shade=True;w=o.modifiers.new('s','SMOOTH');w.factor=.5;w.iterations=sm_it;OB['src']=o;o['n']=0
    o=OB['src'];me=o.data
    if len(me.vertices)!=len(v):me.clear_geometry();me.from_pydata(v.tolist(),[],f.tolist())
    else:me.vertices.foreach_set('co',v.astype(np.float32).ravel())
    me.update();ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m2=bpy.data.meshes.new_from_object(ev,preserve_all_data_layers=False);n=len(m2.vertices);V=np.empty(n*3,np.float32);m2.vertices.foreach_get('co',V);V=V.reshape(-1,3);fl=np.empty(len(m2.loops),np.int32);m2.loops.foreach_get('vertex_index',fl);Fq=fl.reshape(-1,4);bpy.data.meshes.remove(m2)
    from scipy.spatial import cKDTree
    d,ix=cKDTree(v).query(V,k=4,workers=2);w=1/(d+1e-4)**2;w/=w.sum(1,keepdims=True);near=ix[:,0];ok=(np.linalg.norm(rest[ix]-rest[near][:,None],axis=-1)<.6);w=w*ok;w/=w.sum(1,keepdims=True);return V,Fq,(rest[ix]*w[...,None]).sum(1),(und[ix]*w).sum(1)
def diver(i):
    p,d,r,u=S['dp'][i],S['dd'][i],S['dr'][i],S['du'][i];t=S['t'][i];c,crown,face,sd=S['hd'][i];pt=lambda x,y,z:p+d*x+r*y+u*z;W=[]
    tb=lambda P_,R_,k=14:tube(np.array(P_),np.array(R_),k)[:2]
    def bz(a,b,c_,n=9):s=np.linspace(0,1,n)[:,None];return (1-s)**2*a+2*s*(1-s)*b+s*s*c_
    W.append(tb([pt(-.36,0,-.01),pt(-.25,0,0),pt(-.05,0,.005),pt(.15,0,.01),pt(.30,0,.02),pt(.38,0,.03)],[.12,.150,.150,.175,.165,.095]))
    fins=[];trim=[]
    for s,(hip,knee,ank) in zip((-1,1),S['legs'][i]):
        def dirn(a):return -d*math.cos(a)-u*math.sin(a)
        h=pt(-.33,s*.085,0);k=h+dirn(hip*.8)*.36;an=k+dirn(hip*.8-knee*.55)*.34;W.append(tb(np.concatenate([bz(h,(h+k)/2,k,5),bz(k,(k+an)/2,an,5)[1:]]),np.linspace(.098,.055,9)));fd=dirn(hip*.8-knee*.55-ank*.6+.1);f0=an+fd*.02;fe=an+fd*.46-u*0
        # fin blade bends against the water
        g=np.linspace(0,1,8);bend=-np.cos(2*np.pi*1.15*t+(0 if s<0 else np.pi)-1.9)*.16;pts=f0+fd*(g*.46)[:,None]+np.cross(r,fd)*(bend*g**2)[:,None];wd=.05+.085*np.sin(np.clip(g*1.15,0,1)*np.pi*.62);th=.020*(1-.6*g);k_=10;an_=np.arange(k_)*2*np.pi/k_;n_=nz(np.cross(r,np.gradient(pts,axis=0)));v=(pts[:,None]+np.cos(an_)[None,:,None]*wd[:,None,None]*r+np.sin(an_)[None,:,None]*th[:,None,None]*n_[:,None]).reshape(-1,3);ii=np.arange(7)[:,None]*k_;jj=np.arange(k_)[None];jn=(jj+1)%k_;f=np.stack([ii+jj,ii+jn,ii+k_+jn,ii+k_+jj],-1).reshape(-1,4);v=np.concatenate([v,np.repeat(pts[-1:],k_,0),np.repeat(pts[:1],k_,0)]);f=np.concatenate([f,np.stack([7*k_+jj[0],7*k_+jn[0],8*k_+jn[0],8*k_+jj[0]],-1),np.stack([jn[0],jj[0],9*k_+jj[0],9*k_+jn[0]],-1)]);fins.append((v,f))
    # one arm points ahead at the octopus, the other trails along the body
    sw=.05*math.sin(t*2.1);sh=pt(.24,-.165,.0);el=pt(.42,-.28,-.12+sw*.5);ha=pt(.70,-.24,-.13+sw);W.append(tb(bz(sh,el,ha),np.linspace(.070,.045,9)));sh=pt(.24,.165,0);el=pt(.05,.34,-.08);ha2=pt(-.12,.25,-.16+sw);W.append(tb(bz(sh,el,ha2),np.linspace(.070,.045,9)))
    hand=[sphere(ha+d*.04,np.array([d,r,u]),(.062,.042,.045),(14,9)),sphere(ha2-d*.03,np.array([d,r,u]),(.055,.042,.045),(14,9))]
    # tank, valve and straps: one stiff piece, fixed to the back
    tk=[tb([pt(-.30,0,.235),pt(-.27,0,.235),pt(.18,0,.235),pt(.23,0,.235)],[.075,.105,.105,.07],20),tb([pt(.22,0,.235),pt(.30,0,.235)],[.032,.032],10)];st=[]
    for x in(-.14,.12):
        a=np.linspace(0,2*np.pi,25);st.append(tb([pt(x,.178*math.sin(q),.085+.265*math.cos(q)) for q in a],[.019]*25,8))
    st.append(tb([pt(.31,.0,.24),pt(.40,-.10,.22),pt(.52,-.20,.10),c+face*.215-crown*.095],[.016]*4,8));st.append(sphere(c+face*.215-crown*.10,np.array([sd,crown,face]),(.055,.04,.045),(14,9)))
    hd=[sphere(c,np.array([sd,crown,face]),(.19,.21,.20),(28,18))];ms=c+face*.155+crown*.022
    a=np.linspace(0,2*np.pi,33);mr=[tb([ms+sd*.135*math.cos(q)*(abs(math.cos(q))**-.25 if abs(math.cos(q))>.1 else 1)*.93+crown*.082*math.sin(q)+face*(.035-.045*math.cos(q)**2) for q in a],[.021]*33,8),tb([c+(sd*math.cos(q)*.197+(face*math.sin(q)*.205))+crown*.03 for q in np.linspace(np.pi,2*np.pi,15)],[.015]*15,6)]
    gl=[sphere(ms-face*.02,np.array([sd,crown,face]),(.125,.075,.045),(22,12))];ey=[];
    for s in(-1,1):ey.append(sphere(ms+sd*s*.05+face*.022,np.array([sd,crown,face]),(.019,.026,.012),(12,8)))
    hr=[tube(h,np.linspace(.040,.007,9)*(1 if ST!='doc' else .75),7 if not LOW else 4)[:2] for h in S['hair'][i]];return dict(suit=W,fins=fins,hand=hand,tank=tk,trim=st,head=hd,maskr=mr,glass=gl,hair=hr,meye=ey)
# ---------------------------------------------------------------- surroundings
def disp(v,a,f,s=0):
    x=v*f+s;return (np.sin(x[...,0]*1.3+np.sin(x[...,1]*1.7))+np.sin(x[...,1]*2.1+np.sin(x[...,2]*1.9+1))+np.sin(x[...,2]*1.7+np.sin(x[...,0]*2.3+2)))*a/3
ZF=-2.55;CX=lambda i:S['pos'][i,0]*.62+.05;CZ=lambda i:S['pos'][i,2]*.62-.02
def world():
    w=bpy.data.worlds.new('w');sc.world=w
    try:w.use_nodes=True
    except Exception:pass
    N=w.node_tree.nodes;L=w.node_tree.links;N.clear();o=N.new('ShaderNodeOutputWorld');bg=N.new('ShaderNodeBackground');tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');r=N.new('ShaderNodeValToRGB');L.new(tc.outputs['Generated'],sp.inputs[0]);mr=N.new('ShaderNodeMapRange');L.new(sp.outputs[2],mr.inputs[0]);mr.inputs[1].default_value=-.28;mr.inputs[2].default_value=.42;L.new(mr.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e[0].color=C(P['fog'],.75);e[0].position=0;e[1].color=C(P['top']);e[1].position=1;q=e.new(.42);q.color=C(P['fog'],1.0);L.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1;L.new(bg.outputs[0],o.inputs[0])
    # what lights the scene is separate from what the camera sees
    b2=N.new('ShaderNodeBackground');k=dict(film=(.55,.80,.95,1,1.0),doc=(.24,.55,.62,1,1.25),clay=(.9,.92,1,1,.55),low=(.6,.85,1,1,.95),paper=(1,1,1,1,.55),felt=(.95,.95,1,1,.65),blocks=(.65,.86,1,1,.9),glow=(.05,.12,.4,1,.35)).get(ST,(1,1,1,1,1));b2.inputs[0].default_value=k[:4];b2.inputs[1].default_value=k[4];lp=N.new('ShaderNodeLightPath');x=N.new('ShaderNodeMixShader');L.new(lp.outputs['Is Camera Ray'],x.inputs[0]);L.new(b2.outputs[0],x.inputs[1]);L.new(bg.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0])
    def sun(rot,e,c,ang=.05):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=c;l.angle=ang;ob=bpy.data.objects.new('s',l);ob.rotation_euler=rot;sc.collection.objects.link(ob)
    E_=dict(film=(4.2,(1,.96,.86),.08),doc=(5.2,(.62,.95,.98),.25),clay=(3.4,(1,.93,.82),.12),low=(3.8,(1,.95,.85),.03),paper=(3.0,(1,.95,.86),.07),felt=(3.2,(1,.95,.86),.2),blocks=(3.8,(1,.96,.88),.04),glow=(.25,(.3,.5,1),.3)).get(ST)
    if E_:sun((math.radians(38),math.radians(24),0),*E_)
    if ST in('film','doc','felt','clay','low'):sun((math.radians(100),0,math.radians(-50)),{'film':1.1,'doc':.35}.get(ST,.8),(1,.75,.55) if ST!='doc' else (.7,.9,1),.6)
    cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);sc.collection.objects.link(cam);sc.camera=cam;cd.sensor_width=36;cd.lens=47
    if FLAT:cd.type='ORTHO';cd.ortho_scale=7.3
    if ST in('film','clay','felt','blocks'):cd.dof.use_dof=True;cd.dof.aperture_fstop=.9 if ST!='film' else 1.1;cd.dof.focus_distance=8.6
    return cam
def grid(x0,x1,y0,y1,nx,ny,h):
    X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny));V=np.stack([X,Y,h(X,Y)],-1).reshape(-1,3);i=np.arange(ny-1)[:,None]*nx;j=np.arange(nx-1)[None];return V,np.stack([i+j,i+j+1,i+nx+j+1,i+nx+j],-1).reshape(-1,4)
def ground(X,Y):return ZF+.16*np.sin(X*.7+Y*.5)+.10*np.sin(Y*1.1-X*.3+1)+.035*np.sin(X*5+np.sin(Y*2)*1.2+Y*1.3)*(ST not in('low','blocks'))+np.clip(Y-3,0,9)**1.2*.03
WEED=[];FISH=[]
def coral(x,y,z,h,key,seed):
    g=np.random.default_rng(seed);out=[]
    def br(p,d,L,r,n):
        q=p+d*L;m=(p+q)/2+g.normal(0,.05,3)*L;s=np.linspace(0,1,6)[:,None];out.append(tube((1-s)**2*p+2*s*(1-s)*m+s*s*q,np.linspace(r,r*.72,6),9)[:2])
        if n:
            for _ in range(g.integers(2,4)):br(q,nz(d+g.normal(0,.55,3)+[0,0,.25]),L*g.uniform(.6,.85),r*.72,n-1)
    for _ in range(2):br(np.array([x,y,z]),nz(np.array([g.normal(0,.3),g.normal(0,.3),1.])),h*.34,h*.075,2)
    return join(out)
def scenery():
    put('sand','sand',*grid(-9,9,-4,16,(40 if LOW else 200),(36 if LOW else 170),ground))
    g=np.random.default_rng(11);rk=[]
    for x,y,s in[(-3.9,1.2,.75),(-2.9,2.4,.5),(3.7,1.6,.95),(3.0,.5,.4),(1.0,4.2,.7),(-1.3,5.2,.9),(5.2,4,1.5),(-5.6,4.4,1.7),(2.6,6.5,1.4),(-3.6,7.5,2.0),(-6.5,8,3.2),(6.8,8.5,3.4)]:
        v,f=sphere(np.zeros(3),np.eye(3),(1,1,1),(40,26));v=v*(1+disp(v,.28,1.7,g.uniform(0,9))[:,None]+disp(v,.10,4.7,3)[:,None]*(not LOW))*np.array([1.15,1,.8 if s<2 else 1.35])*s;v=v@np.array([[math.cos(s*7),math.sin(s*7),0],[-math.sin(s*7),math.cos(s*7),0],[0,0,1]]);rk.append((v+[x,y,float(ground(x,y))+s*.2],f))
    put('rock','rock',*join(rk))
    for n,(x,y,h,k) in enumerate([(-3.25,.6,1.0,'c1'),(-2.35,1.4,.7,'c2'),(2.75,1.2,1.1,'c1'),(3.4,.2,.8,'c3'),(2.0,2.6,.8,'c2'),(-4.4,2.6,1.3,'c3'),(.2,3.4,.7,'c1'),(4.6,2.6,1.5,'c2'),(-1.6,3.6,.8,'c3')]):put(f'coral{n}',k,*coral(x,y,float(ground(x,y))-.05,h*1.25,k,n+3))
    for x,y,h in[(-3.7,.1,1.5),(-3.45,.3,1.9),(-3.0,-.2,1.1),(3.15,-.3,1.3),(3.55,-.1,1.9),(3.85,.4,2.3),(1.5,3.6,1.6),(1.75,3.8,2.0),(-2.2,3.5,1.7),(-2.45,3.8,2.2),(4.4,1.4,2.4),(-4.8,1.6,2.6)]:WEED.append((x,y,h,g.uniform(0,6)))
    for n in range(13):FISH.append((g.uniform(-1.2,1.2),g.uniform(3.4,5.6),g.uniform(-.55,.55),g.uniform(0,6),g.uniform(.8,1.2)))
def flatback():
    """layers of cut paper / flat shapes instead of a 3D floor"""
    def sheet(name,key,y,z0,amp,ph,col=None):
        x=np.linspace(-8,8,160);z=z0+amp*np.sin(x*.9+ph)+amp*.45*np.sin(x*2.3+ph*2);n=len(x);v=np.concatenate([np.stack([x,0*x+y,z],1),np.stack([x,0*x+y,0*x-7],1),np.stack([x,0*x+y+.05,z],1),np.stack([x,0*x+y+.05,0*x-7],1)]);i=np.arange(n-1);f=np.concatenate([np.stack([i+n,i+n+1,i+1,i],1),np.stack([i,i+1,i+1+2*n,i+2*n],1)]);put(name,key,v,f)
    k=.5
    def tone(a,b,t):A=np.array([int(a[i:i+2],16) for i in(0,2,4)]);B_=np.array([int(b[i:i+2],16) for i in(0,2,4)]);return ''.join('%02X'%int(q) for q in A*(1-t)+B_*t)
    for n in range(6):
        M[f'w{n}']=mat(f'w{n}',tone(P['top'],P['fog'],n/5*1.0),emit=1 if TOON else 0,**({k:v for k,v in B.items()}));sheet(f'w{n}',f'w{n}',3.3-n*.13,2.35-n*.72,.13,n*1.7)
    v,f=grid(-9,9,-7,7,2,2,lambda X,Y:X*0);v=np.stack([v[:,0],v[:,0]*0+3.7,v[:,1]],1);M['sky']=mat('sky',tone(P['top'],'FFFFFF',.35),emit=1 if TOON else 0,**B);put('sky','sky',v,f)
    M['h1']=mat('h1',tone(P['rock'],P['fog'],.55),emit=1 if TOON else 0,**B);M['h2']=mat('h2',P['rock'],emit=1 if TOON else 0,**B);sheet('h1','h1',2.45,-1.25,.38,.6);sheet('h2','h2',2.3,-1.85,.28,2.9);sheet('sand','sand',1.5,-2.05,.12,1.2)
    g=np.random.default_rng(3)
    for n,(x,h,k) in enumerate([(-3.0,1.2,'c1'),(-2.2,.8,'c2'),(2.6,1.3,'c1'),(3.2,.9,'c3'),(1.5,.7,'c2'),(-1.2,.6,'c3')]):
        v,f=coral(x,0,-2.35,h*1.2,k,n+3);v[:,1]=1.35-.02*n+(v[:,1])*.03;put(f'coral{n}',k,v,f)
    for x,h in[(-3.5,1.7),(-3.3,2.2),(-2.65,1.3),(3.6,2.2),(2.95,1.6),(3.4,2.6)]:WEED.append((x,1.2,h,g.uniform(0,6)))
    for n in range(11):FISH.append((g.uniform(-1.2,1.2),0,g.uniform(-.55,.55),g.uniform(0,6),g.uniform(.55,.8)))
def moving(i):
    t=S['t'][i];W=[];FF=[];F2=[]
    for x,y,h,p in WEED:
        u=np.linspace(0,1,14);z0=(float(ground(x,y)) if not FLAT else -2.4);dx=(.20*np.sin(t*1.1+p*.4+x*.4-u*2.2)+.10*np.sin(t*2.0+p-u*4))*u**1.4*h*.7;P_=np.stack([x+dx,y+dx*.3*(not FLAT),z0+u*h*(1-.03*np.abs(dx))],1);wd=.075*np.sin(np.clip(u*.93+.07,0,1)*np.pi)**.6+.006;a=np.arange(8)*2*np.pi/8;tw=u*2.2+p;ex=np.stack([np.cos(tw),np.sin(tw),0*tw],1) if not FLAT else np.tile([1.,0,0],(14,1));ey=np.stack([-np.sin(tw),np.cos(tw),0*tw],1) if not FLAT else np.tile([0.,1,0],(14,1));v=(P_[:,None]+np.cos(a)[None,:,None]*wd[:,None,None]*ex[:,None]+np.sin(a)[None,:,None]*.014*ey[:,None]).reshape(-1,3);ii=np.arange(13)[:,None]*8;jj=np.arange(8)[None];jn=(jj+1)%8;W.append((v,np.stack([ii+jj,ii+jn,ii+8+jn,ii+8+jj],-1).reshape(-1,4)))
    STATIC.add('weed');put('weed','weed',*join(W))
    for a,y,b,p,s in FISH:
        cx=2.6-.42*t+a+.15*np.sin(t*.7+p);cz=(1.05 if not FLAT else 1.0)+b+.10*np.sin(t*1.1+p)+.05*t;c=np.array([cx,y+.2*np.sin(p),cz]);d=nz(np.array([-1,.12*np.sin(t*.6+p),.12+.05*np.cos(t*1.1+p)]));r=nz(np.cross(d,[0,0,1]));u=np.cross(r,d);x=np.linspace(-1,1,13);w=.16*s*np.sin(t*13+p+(1-x)*1.6)*((1-x)/2)**1.6*.55;pr=np.clip(np.cos((x-.15)*1.38),0,1)**.8*.085+.010;q=c+d*(x*.20*s)[:,None]+r*(w*.45)[:,None];k=10;an=np.arange(k)*2*np.pi/k;v=(q[:,None]+np.cos(an)[None,:,None]*(pr*s)[:,None,None]*u*1.15+np.sin(an)[None,:,None]*(pr*s*.5)[:,None,None]*r).reshape(-1,3);ii=np.arange(12)[:,None]*k;jj=np.arange(k)[None];jn=(jj+1)%k;FF.append((v,np.stack([ii+jj,ii+jn,ii+k+jn,ii+k+jj],-1).reshape(-1,4)))
        tb=q[0];tw=r*(.10*s*np.sin(t*13+p+3.9));tl=np.array([tb+d*.02,tb-d*.13*s+u*.10*s+tw,tb-d*.08*s+tw*.6,tb-d*.13*s-u*.10*s+tw]);th=r*.006;v=np.concatenate([tl+th,tl-th]);F2.append((v,np.array([[0,1,2,2],[0,2,3,3],[4,6,5,5],[4,7,6,6]])))
    v,f=join(FF);put('fish','fish',v,f)
    v2,f2=join(F2);put('fish2','fish',v2,np.array([[a,b,c] for a,b,c,_ in f2]),line=0)
    bb=[]
    for n in range(26):                                   # breath of the diver: groups that rise, wobble and grow
        t0=-2.4+(n//5)*1.45+(n%5)*.09;age=t-t0
        if 0<age<3.6:
            q=int(np.clip(t0*24,0,119));e=S['hd'][q];st=e[0]+e[2]*.25-e[1]*.1+(S['dv0']*min(t0,0));sz=.022+.020*((n*7)%5)/4+.008*age;bb.append(sphere(st+np.array([.05*np.sin(age*5+n)+((n*13)%7-3)*.02+.12*(1-np.exp(-age*3)),((n*5)%7-3)*.02,(.95+.18*((n*3)%5)/4)*age]),np.eye(3),(sz*1.15,sz*1.15,sz*.88),(14,9)))
    if not bb:bb.append(sphere(np.array([0,0,-50.]),np.eye(3),(.01,)*3,(14,9)))
    put('bub','bub',*join(bb))
S['dv0']=(S['dp'][10]-S['dp'][0])/(10/24)
# ---------------------------------------------------------------- fuzz for felt, cubes for blocks
def fuzz(name,m,v,f,L,n,seed=1):
    F3=np.concatenate([f[:,[0,1,2]],f[:,[0,2,3]]]) if f.shape[1]==4 else f;key='fz_'+name
    if key not in OB:
        a,b,c=v[F3[:,0]],v[F3[:,1]],v[F3[:,2]];ar=np.linalg.norm(np.cross(b-a,c-a),axis=1);g=np.random.default_rng(seed);ix=g.choice(len(F3),n,p=ar/ar.sum());uv=g.random((n,2));fl=uv.sum(1)>1;uv[fl]=1-uv[fl];cu=bpy.data.hair_curves.new(key);cu.add_curves([4]*n);o=bpy.data.objects.new(key,cu);sc.collection.objects.link(o);cu.materials.append(M[m]);r=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');r.data.foreach_set('value',np.tile(np.array([.0042,.0036,.0026,.001],np.float32),n));OB[key]=(cu,ix,uv,g.normal(0,1,(n,3,3)),g.uniform(.5,1.25,n))
    cu,ix,uv,j,ln=OB[key];a,b,c=v[F3[ix,0]],v[F3[ix,1]],v[F3[ix,2]];N_=nz(np.cross(b-a,c-a));p=a+(b-a)*uv[:,:1]+(c-a)*uv[:,1:];q=[p-N_*.01]
    for k in range(3):q.append(q[-1]+(N_*.75+j[:,k]*.42)*(L*ln/3)[:,None])
    cu.points.foreach_set('position',np.stack(q,1).astype(np.float32).ravel());cu.update_tag()
CV=np.array([[x,y,z] for x in(0,1) for y in(0,1) for z in(0,1)],float)-.5;CF=np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]])
def cubes(cells,s,g=.94):
    c=np.asarray(cells,float);v=(c[:,None]+CV[None]*g)*s;f=(CF[None]+np.arange(len(c))[:,None,None]*8).reshape(-1,4);return v.reshape(-1,3),f
def vox(parts,s):
    """all grid cells whose centre lies in or on a set of closed meshes' point clouds"""
    v,f=join(parts);a,b,c,d=[v[f[:,k]] for k in range(4)];pts=[a,b,c,(a+b)/2,(b+c)/2,(a+c)/2,(a+b+c+d)/4];q=np.unique(np.round(np.concatenate(pts)/s).astype(int),axis=0);return q
def blk(name,m,parts,s=.075):
    q=vox(parts,s);v,f=cubes(q,s);put(name,m,v,f,smooth=False);return q
def frame(i):
    c=cam;c.location=(CX(i),-8.8,CZ(i)+.35);c.rotation_euler=(math.radians(88),0,0)
    if FLAT:c.location=(CX(i)*1.0,-8,CZ(i));c.rotation_euler=(math.radians(90),0,0)
    for n in frame_nodes:n.inputs['W'].default_value=(i//2)*.02 if ST=='clay' else S['t'][i]*.35
    v,f,rest,und,suck,fr=octo(i);OY[0]=fr[0][1];W,I,Pp,Sh,Ld=eyes(i,fr)
    if ST=='blocks':
        s=.075;q=vox([(v,f)],s);from scipy.spatial import cKDTree
        d,ix=cKDTree(v).query(q*s);un=und[ix]>.72;sp=(np.sin(rest[ix]*3.1).prod(1)>.12)&~un;su=lambda k:q[k];
        for nm,kk,mm in(('octoA',~un&~sp,'octo2'),('octoB',sp,'spot2'),('octoC',un,'sucker')):
            if mm not in M:M[mm]=mat(mm,P['octo'] if mm=='octo2' else P['spot'],**B)
            put(nm,mm,*cubes(q[kk] if kk.any() else np.array([[0,0,-900]]),s),smooth=False)
        for nm,mm,pp in(('eyew','white',W),('iris','dark',Pp)):
            if pp and nm=='iris':q_=np.concatenate([[np.round(a.mean(0)/s+fr[2]*.6+[0,0,h]) for h in(0,1)] for a,b in pp]);put(nm,mm,*cubes(np.unique(q_,axis=0),s*1.02),smooth=False)
            elif pp:blk(nm,mm,pp,s)
            else:put(nm,mm,*cubes(np.array([[0,0,-900]]),s),smooth=False)
        D=diver(i)
        for k,m in(('suit','suit'),('fins','trim'),('hand','trim'),('tank','tank'),('trim','dark'),('head','skin'),('maskr','trim'),('glass','glass'),('hair','hair')):blk(k,m,D[k],.055)
        moving(i);return
    if ST in('film','doc','clay','comic','glow','felt'):
        v,f,rest,und=remesh(v,f,rest,und,.030 if ST!='felt' else .036)
    if ST=='clay':
        g=np.random.default_rng(i//2);k=g.uniform(0,9,3);v=v+(disp(v,.012,5,k[0])[:,None])*nz(v-fr[0])
    put('octo','octo',v,f,dict(rest=rest,under=und),line=.024);put('sucker','sucker',*suck,line=0)
    if ST=='felt':
        src=octo(i);fuzz('octo','octo2',src[0],src[1],.030,60000)
    E0=(np.array([[0,0,-50.],[0,.01,-50],[.01,0,-50]]),np.array([[0,1,2,2]]))
    for nm,mm,pp in(('eyew','white',W),('iris','iris',I),('pupil','dark',Pp),('shine','shine',Sh),('lid','lid',Ld)):
        if not pp:pp=[sphere(np.array([0,0,-50.]),np.eye(3),(.01,)*3,(10,6))]
        put(nm,mm,*join(pp),line=.016 if nm in('eyew','lid') else 0)
    D=diver(i)
    for k,m in(('suit','suit'),('fins','trim'),('hand','trim'),('tank','tank'),('trim','dark'),('head','skin'),('maskr','trim'),('glass','glass'),('hair','hair'),('meye','dark')):
        if FLAT and k=='meye':LAY['meye']=1.69
        put(k,m,*join(D[k]),line=.014 if k not in('trim','meye','glass') else 0)
    if ST=='felt':
        for k,m,n in(('suit','suit',9000),('tank','tank',4000),('head','skin',2500)):fuzz(k,m,*join(D[k]),.022,n)
    moving(i)
if ST=='felt':M['octo2']=mat('octo2',P['octo'],rough=1,sheen=.5)
cam=world()
if FLAT:STATIC|={'sand','sky','h1','h2','weed'}|{f'w{n}' for n in range(6)}|{f'coral{n}' for n in range(9)};flatback()
elif ST=='blocks':
    s=.15;X,Y=np.meshgrid(np.arange(-46,47),np.arange(-20,90));Z=np.round(ground(X*s,Y*s)/s).astype(int);put('sand','sand',*cubes(np.stack([X,Y,Z],-1).reshape(-1,3),s,.98),smooth=False)
    _p=put
    def put(name,m,v,f,att=None,**k):
        if name.startswith('coral') or name in('rock',):v,f=cubes(vox([(v,f)],.10 if name!='rock' else .19),.10 if name!='rock' else .19);k['smooth']=False
        elif name=='sand' and 'smooth' not in k:return
        elif name=='weed':v,f=cubes(vox([(v,f)],.075),.075);k['smooth']=False
        elif name in('fish','bub'):v,f=cubes(vox([(v,f)],.05),.05);k['smooth']=False
        elif name=='fish2':return
        _p(name,m,v,f,att,**k)
    scenery()
else:scenery()
os.makedirs(HERE+'fr_'+ST,exist_ok=True);R.image_settings.file_format='PNG'
fl=[int(x) for x in FR.split(',')] if ',' in FR or FR.isdigit() else list(range(*[int(x) for x in FR.split(':')]))
for i in fl:
    if i%STEP:continue
    out=f'{HERE}fr_{ST}/{i:03d}.png'
    if os.path.exists(out) and ':' in FR:continue
    t=time.time();frame(i);a=time.time();R.filepath=out;bpy.ops.render.render(write_still=True);print('F',ST,i,round(a-t,1),round(time.time()-a,1),flush=True)
