import torch,cv2,numpy as np
import torch.jit._serialization as ser;m=ser.load('../dl/lama.pt',map_location='cpu').eval()
for i in range(4):
    im=cv2.imread(f'p{i}.png');h=cv2.imread(f'h{i}.png',0);H,W=im.shape[:2];w,hh=1000,560
    a=cv2.resize(im,(w,hh),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255;k=(cv2.resize(h,(w,hh))>0).astype(np.float32)
    with torch.no_grad():o=m(torch.from_numpy(a.copy()).permute(2,0,1)[None],torch.from_numpy(k)[None,None])[0].permute(1,2,0).numpy()
    o=cv2.resize((o.clip(0,1)*255)[:,:,::-1],(W,H),interpolation=cv2.INTER_CUBIC);al=cv2.GaussianBlur((h>0).astype(np.float32),(0,0),4)[:,:,None]
    b=(im*(1-al)+o*al).clip(0,255).astype(np.uint8);cv2.imwrite(f'b{i}.png',b);cv2.imwrite(f'v{i}.jpg',cv2.resize(b,(1000,560)))
