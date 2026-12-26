import cv2,numpy as np
from rig import *
def dist(Ps,sh,w):
    m=np.zeros(sh,np.uint8)
    for P in Ps:cv2.polylines(m,[res(P).astype(np.int32)],False,255,w)
    return m
def gc(im,init,it=4):
    s=.5;a=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);b=cv2.resize(init,a.shape[1::-1],interpolation=cv2.INTER_NEAREST);cv2.grabCut(a,b,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK)
    m=((b==1)|(b==3)).astype(np.float32);return cv2.resize(m,im.shape[1::-1],interpolation=cv2.INTER_CUBIC)
def clean(m,r=2):m=cv2.GaussianBlur(m,(0,0),2.2);return np.clip((m-.5)*2.2+.42,0,1)
# octopus
im=cv2.imread('p1.png');sh=im.shape[:2];m=cv2.imread('m1.png',0)/255.;b,g,r=[im[:,:,i].astype(int) for i in range(3)]
near=dist(OCT,sh,120);body=np.zeros(sh,np.uint8);cv2.ellipse(body,(1010,460),(260,230),0,0,360,255,-1);cv2.ellipse(body,(1090,650),(230,140),0,0,360,255,-1);near|=body
core=dist(OCT[:7],sh,26);init=np.where(near>0,2,0).astype(np.uint8);init[(near>0)&(r>b+35)]=3;init[(near>0)&(b>r+25)&(m<.8)]=0;init[(m>.92)&(near>0)]=1;init[(core>0)&(r>b+20)]=1;c8=dist(OCT[7:],sh,20);init[(c8>0)]=1
coral=np.array([[0,560],[180,560],[262,700],[330,745],[400,850],[430,900],[520,925],[560,950],[640,1000],[640,1123],[0,1123]]);cz=np.zeros(sh,np.uint8);cv2.fillPoly(cz,[coral],255)
M=gc(im,init);cc=np.zeros(sh,np.uint8);cv2.fillPoly(cc,[np.array([[0,560],[200,600],[262,680],[330,715],[420,850],[430,885],[520,900],[560,960],[640,1000],[640,1123],[0,1123]])],255);pk=(b>125)&(r>b+15)&(cc>0);pk=cv2.morphologyEx(pk.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5)));M[cv2.dilate(pk,np.ones((5,5)))>0]=0;M=clean(M);cv2.imwrite('a1.png',(M*255).astype(np.uint8))
# axolotl
im=cv2.imread('p2.png');sh=im.shape[:2];m=cv2.imread('m2.png',0)/255.;b,g,r=[im[:,:,i].astype(int) for i in range(3)]
near=dist(AXO['g'],sh,150)|dist(AXO['l'],sh,130)|dist([AXO['tail']],sh,60);t=np.zeros(sh,np.uint8);cv2.fillPoly(t,[np.array([[110,375],[250,290],[420,235],[560,240],[700,310],[820,420],[1000,400],[1250,390],[1400,480],[1420,640],[1330,720],[1150,780],[950,800],[830,740],[680,690],[560,590],[500,530],[380,505],[270,430]])],255);near|=t
init=np.where(near>0,2,0).astype(np.uint8);init[(near>0)&(r>g+22)]=3;init[(near>0)&(g>r+45)&(m<.6)]=0;init[(near>0)&(m>.9)]=1;init[(near>0)&(r>g+45)&(r>150)]=1
M=clean(gc(im,init));cv2.imwrite('a2.png',(M*255).astype(np.uint8))
for i in(0,3):
    m=cv2.imread(f'm{i}.png',0)/255.;cv2.imwrite(f'a{i}.png',(np.clip((m-.45)*3,0,1)*255).astype(np.uint8))
for i in range(4):
    im=cv2.imread(f'p{i}.png');a=cv2.imread(f'a{i}.png',0)
    n,l,s,_=cv2.connectedComponentsWithStats((a>90).astype(np.uint8));keep=np.isin(l,[k for k in range(1,n) if s[k,4]>4000]);a=np.where(cv2.dilate(keep.astype(np.uint8),np.ones((7,7)))>0,a,0).astype(np.uint8);cv2.imwrite(f'a{i}.png',a)
    d={0:31,1:45,2:31,3:41}[i];h=cv2.dilate((a>8).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(d,d)))
    if i==1:h|=(dist(OCT,im.shape[:2],110)>0).astype(np.uint8);cv2.rectangle(h,(480,600),(1560,850),1,-1)
    if i==3:cv2.fillPoly(h,[np.array([[860,0],[1120,0],[1330,240],[1330,480],[1260,560],[1420,700],[1540,790],[1420,1123],[260,1123],[240,800],[230,640],[290,420],[470,420],[470,240],[600,100]])],1);cv2.fillPoly(h,[np.array([[0,200],[210,200],[210,400],[0,400]])],1)
    if i==0:cv2.fillPoly(h,[np.array([[490,60],[620,30],[960,20],[1010,100],[1010,350],[500,350]])],1)
    cv2.imwrite(f'h{i}.png',h*255)
