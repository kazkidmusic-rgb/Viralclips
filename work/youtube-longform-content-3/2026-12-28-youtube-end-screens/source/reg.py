import cv2,numpy as np
a=cv2.imread('end.png');b=cv2.imread('crop.png');s=cv2.SIFT_create(6000)
A=cv2.cvtColor(a,6);B=cv2.cvtColor(b,6);cl=cv2.createCLAHE(3,(8,8));B=cl.apply(B)
P=np.float32([[446,802],[536,850],[446,898],[1406,802],[1496,850],[1406,898],[480,681],[1440,681],[710,591],[1210,591]])
Q=np.float32([[482,846],[550,860],[500,905],[1104,652],[1167,667],[1123,712],[485,757],[1108,565],[614,641],[944,553]])
H0,_=cv2.findHomography(P,Q,0)
a2=cv2.warpPerspective(A,H0,(b.shape[1],b.shape[0]))
ka,da=s.detectAndCompute(a2,None);kb,db=s.detectAndCompute(B,None)
m=[x for x in cv2.BFMatcher().match(da,db) if np.hypot(*(np.array(ka[x.queryIdx].pt)-kb[x.trainIdx].pt))<25]
p=np.float32([ka[x.queryIdx].pt for x in m]);q=np.float32([kb[x.trainIdx].pt for x in m]);D,I=cv2.findHomography(p,q,cv2.RANSAC,3);H=D@H0;print(len(m),int(I.sum()))
e=np.hypot(*(cv2.perspectiveTransform(P[None],H)[0]-Q).T);print('handpoints err',e.round(1))
np.save('H.npy',H);r=cv2.warpPerspective(b,np.linalg.inv(H),(1920,1080));cv2.imwrite('rect.jpg',r)
f=lambda L:cv2.perspectiveTransform(np.float32([L]),np.linalg.inv(H))[0].round(0).tolist()
print('area',f([[76,480],[1296,125],[1416,637],[236,1005]]));print('sub',f([[1026,314],[1218,257],[1266,462],[1080,515]]))
