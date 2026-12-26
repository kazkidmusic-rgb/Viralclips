import zipfile,pickle,numpy as np,sys,io,onnx
from onnx import helper as h,numpy_helper as nh,TensorProto as TP
z=zipfile.ZipFile('dl/RealESRGAN_x4plus_anime_6B.pth');root=z.namelist()[0].split('/')[0]
class St:pass
def rb(st,off,size,stride,*a):
    d=np.frombuffer(z.read(f'{root}/data/{st}'),np.float32);return d[off:off+int(np.prod(size))].reshape(size).copy()
class U(pickle.Unpickler):
    def find_class(s,m,n):
        if (m,n)==('collections','OrderedDict'):
            from collections import OrderedDict;return OrderedDict
        if (m,n)==('torch._utils','_rebuild_tensor_v2'):return rb
        if m=='torch' and n=='FloatStorage':return St
        raise Exception((m,n))
    def persistent_load(s,p):return p[2]
sd=U(io.BytesIO(z.read(root+'/data.pkl'))).load();sd=sd.get('params_ema',sd.get('params',sd))
N=[];I=[nh.from_array(np.float32(.2),'k')];I.append(nh.from_array(np.array([1,1,2,2],np.float32),'sc'));c=[0]
def nw():c[0]+=1;return f't{c[0]}'
def op(t,i,**k):o=nw();N.append(h.make_node(t,i,[o],**k));return o
def cv(x,n):
    I.extend([nh.from_array(sd[n+'.weight'],n+'w'),nh.from_array(sd[n+'.bias'],n+'b')]);return op('Conv',[x,n+'w',n+'b'],pads=[1]*4,kernel_shape=[3,3])
lr=lambda x:op('LeakyRelu',[x],alpha=.2);sc=lambda x,y:op('Add',[op('Mul',[x,'k']),y])
f=cv('x','conv_first');x=f
for b in range(6):
    r=x
    for d in(1,2,3):
        L=[x]
        for i in range(1,6):
            y=cv(op('Concat',L,axis=1) if len(L)>1 else L[0],f'body.{b}.rdb{d}.conv{i}');L.append(lr(y) if i<5 else y)
        x=sc(L[-1],x)
    x=sc(x,r)
x=op('Add',[cv(x,'conv_body'),f]);up=lambda x:op('Resize',[x,'','sc'],mode='nearest',nearest_mode='floor',coordinate_transformation_mode='asymmetric')
x=lr(cv(up(x),'conv_up1'));x=lr(cv(up(x),'conv_up2'));x=cv(lr(cv(x,'conv_hr')),'conv_last')
g=h.make_graph(N,'g',[h.make_tensor_value_info('x',TP.FLOAT,[1,3,None,None])],[h.make_tensor_value_info(x,TP.FLOAT,[1,3,None,None])],I)
m=h.make_model(g,opset_imports=[h.make_opsetid('',13)]);m.ir_version=8;onnx.save(m,'dl/up.onnx')
import onnxruntime as ort,cv2,time
s=ort.InferenceSession('dl/up.onnx');im=cv2.imread(sys.argv[1]);H,W=im.shape[:2]
def run(a):
    P=12;T=160;h_,w_=a.shape[:2];o=np.zeros((h_*4,w_*4,3),np.float32);p=cv2.copyMakeBorder(a,P,P,P,P,cv2.BORDER_REFLECT_101)
    for y in range(0,h_,T):
        for x in range(0,w_,T):
            q=p[y:y+min(T,h_-y)+2*P,x:x+min(T,w_-x)+2*P,::-1].astype(np.float32)/255;r=s.run(None,{'x':q.transpose(2,0,1)[None]})[0][0].transpose(1,2,0)[P*4:-P*4,P*4:-P*4,::-1];o[y*4:y*4+r.shape[0],x*4:x*4+r.shape[1]]=r
    return (o.clip(0,1)*255).round().astype(np.uint8)
for i,(y,x) in enumerate([(0,0),(0,1),(1,0),(1,1)]):
    a=im[(1 if y else 0)*471+0:(y+1)*470+(1 if y else -1), x*837:(x+1)*836-(0 if x else 1)];t=time.time();o=run(a);cv2.imwrite(f'yt/p{i}.png',cv2.resize(o,(2000,int(2000*o.shape[0]/o.shape[1])),interpolation=cv2.INTER_AREA));print(i,a.shape,o.shape,time.time()-t,flush=True)
