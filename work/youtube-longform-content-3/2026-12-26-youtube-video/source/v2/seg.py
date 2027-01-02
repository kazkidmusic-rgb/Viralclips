import cv2,numpy as np,onnxruntime as ort
s=ort.InferenceSession('../dl/isnet-anime.onnx');n=s.get_inputs()[0]
for i in range(4):
    im=cv2.imread(f'p{i}.png');H,W=im.shape[:2];x=cv2.resize(im[:,:,::-1],(1024,1024)).astype(np.float32)/255
    x=(x-np.array([.485,.456,.406],np.float32));m=s.run(None,{n.name:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min());m=cv2.resize(m,(W,H));cv2.imwrite(f'm{i}.png',(m*255).astype(np.uint8))
    o=(im*m[:,:,None]+np.array([0,255,0])*(1-m[:,:,None])).astype(np.uint8)
    g=im.copy()
    for a in range(0,W,100):cv2.line(g,(a,0),(a,H),(255,255,255),2 if a%500 else 5);cv2.putText(g,str(a),(a+3,22),0,.7,(0,0,255),2)
    for b in range(0,H,100):cv2.line(g,(0,b),(W,b),(255,255,255),2 if b%500 else 5);cv2.putText(g,str(b),(3,b+22),0,.7,(0,0,255),2)
    cv2.imwrite(f'g{i}.jpg',g);cv2.imwrite(f'o{i}.jpg',cv2.resize(o,(1000,H//2)))
