import cv2,numpy as np,sys
from multiprocessing import Pool
S=55
def sheet(p):
    L=[79+S*(p*48+i) for i in range(48)];M=np.zeros((8*225,6*400,3),np.uint8)
    for i,n in enumerate(L):
        f=cv2.imread(f'all/{n:05d}.jpg')
        if f is None:continue
        f=cv2.resize(f,(400,225),interpolation=3);s=n/24;cv2.putText(f,f'{int(s//60)}:{s%60:04.1f}',(4,220),0,.5,(0,0,255),1);M[i//6*225:i//6*225+225,i%6*400:i%6*400+400]=f
    cv2.imwrite(f'cs{p}.jpg',M,[1,88])
if __name__=='__main__':
    with Pool(4) as p:p.map(sheet,range(7))
