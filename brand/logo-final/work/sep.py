import cv2,numpy as np
im=cv2.imread('source.jpg')[...,::-1].astype(np.float32)
im=cv2.bilateralFilter(im,5,20,3)
bg=np.array([252,244,231.]);ink=np.array([24,25,27.]);gold=np.array([192,150,92.])
M=np.stack([ink-bg,gold-bg],1)  # 3x2
P=np.linalg.pinv(M)
X=(im.reshape(-1,3)-bg)@P.T
X=np.clip(X,0,1).reshape(im.shape[0],im.shape[1],2)
ai,ag=X[...,0],X[...,1]
s=ai+ag; f=np.where(s>1,1/s,1); ai*=f; ag*=f
for n,a in (('ink',ai),('gold',ag)):
    cv2.imwrite(f'work/alpha_{n}.png',(a*255).astype(np.uint8))
ys,xs=np.where((ai>.5)|(ag>.5));print(xs.min(),xs.max(),ys.min(),ys.max())
