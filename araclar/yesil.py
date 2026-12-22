# yesil zeminli tek pozu kes: python3 yesil.py girdi cikti-adi
import cv2,numpy as np,sys
T=np.array([220,233,243]);im=cv2.imread(sys.argv[1]).astype(np.float32);print(im.shape)
b,g,r=cv2.split(im); ex=g-np.maximum(b,r)
bg=np.median(ex[:15]); a=1-np.clip((ex-12)/(bg*0.8-12),0,1)
fg=(a>.5).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(fg)
k=1+np.argmax(s[1:,4]); keep=cv2.dilate((l==k).astype(np.uint8),np.ones((5,5))); a*=keep
B=np.median(im[:15].reshape(-1,3),0); A=np.maximum(a,.05)[...,None]
c=np.clip((im-B*(1-A))/A,0,255); c[...,1]=np.minimum(c[...,1],np.maximum(c[...,0],c[...,2]))
x,y,w,h=s[k][:4]; x0,y0=max(x-3,0),max(y-3,0); c=c[y0:y+h+3,x0:x+w+3]; a=a[y0:y+h+3,x0:x+w+3]
f=min(1572/a.shape[0],1000/a.shape[1]); print('olcek',f)
P=np.dstack([c*a[...,None],a]).astype(np.float32); P=cv2.resize(P,None,fx=f,fy=f,interpolation=cv2.INTER_LANCZOS4)
al=np.clip(P[...,3],0,1); H,W=al.shape
C=np.zeros((1920,1080,3),np.float32);C[:]=T; M=np.zeros((1920,1080),np.float32)
Y=1747-H;X=(1080-W)//2; M[Y:Y+H,X:X+W]=al
C[Y:Y+H,X:X+W]=np.where(al[...,None]>.02,P[...,:3]/np.maximum(al,.02)[...,None],T)
cv2.imwrite(f'/home/claude/instagram-yayin/karakterler/{sys.argv[2]}.png',np.dstack([np.clip(C,0,255),M*255]).astype(np.uint8))
