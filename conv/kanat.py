# ana sayfa kapılarının oymalı kanadı: sekiz köşeli yıldız ve haç örgüsü (Selçuklu), ceviz ve kakma. Gri kabartma; rengini index.html verir
import numpy as np;from PIL import Image,ImageFilter
W,H=220,672; SS=2; w,h=W*SS,H*SS; Y,X=np.mgrid[0:h,0:w].astype(np.float32); X=X/SS; Y=Y/SS
rng=np.random.default_rng(4); sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def yildiz(cx,cy,R,x=None,y=None):
    x=X-cx if x is None else x; y=Y-cy if y is None else y; a=R/np.sqrt(2); ax,ay=abs(x),abs(y); return np.minimum(np.maximum(ax,ay)-a,(ax+ay)/np.sqrt(2)-a)
hh=np.zeros((h,w),np.float32); ink=np.zeros_like(hh)
def cikinti(d,g,y): # düz tepeli, kenarı yuvarlak şerit
    return y*sm(g,g-3.2,abs(d))
# orta pano: yıldız-haç örgüsü
P=(26,0,W-26,H); ic=np.minimum(X-P[0],P[2]-X); C=float(P[2]-P[0]) # boyuna eksiz tekrar eder
u=(X-P[0])%C-C/2; v=(Y-P[1])%C-C/2; d=yildiz(0,0,C/2,u,v); m=ic>0
pan=np.maximum(cikinti(d,6.5,7),cikinti(yildiz(0,0,C/2*.56,u,v),3.4,4.6)); r=np.hypot(u,v); pan=np.maximum(pan,3.6*sm(C*.115,C*.06,r)); pan+=1.6*sm(-4,-7,d)*(yildiz(0,0,C/2*.56,u,v)>2.4)
hh+=np.where(m,pan-3.2,0); ink=np.where(m&(d<-6.5)&(yildiz(0,0,C/2*.56,u,v)<-4.5)&(r>C*.12),1,ink)
# çerçeve pervazı ve çiviler
hh+=2.2*sm(0,5,-ic)*(ic<0)+cikinti(ic+3,2.6,3)
e=np.minimum(X,W-X); hh+=-3*sm(5,0,e)
for cy in np.arange(H/16,H,H/8):
    for cx in (13,W-13): q=np.hypot(X-cx,Y-cy); hh=np.maximum(hh,np.where(q<5.4,2.2+np.sqrt(np.maximum(0,29-q*q)),-9))
# ahşap damarı
g=rng.standard_normal((h//40+4,w//2+4)); G=np.asarray(Image.fromarray(g.astype(np.float32)).resize((w,h),Image.BICUBIC)); g2=np.asarray(Image.fromarray(rng.standard_normal((h//160+3,w//14+3)).astype(np.float32)).resize((w,h),Image.BICUBIC)); t=np.clip((Y-H*.8)/(H*.2),0,1); G=G*(1-t)+np.roll(G,-int(0),0)[::-1]*t; G[-1]=G[0]; hh+=G*.09
gy,gx=np.gradient(hh*SS/SS); n=np.dstack([-gx*SS*.55,-gy*SS*.55,np.ones_like(gx)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
L=np.array([-.45,-.62,.64]); L/=np.linalg.norm(L); dif=np.clip(n@L,0,1); hv=L+np.array([0,0,1]); hv/=np.linalg.norm(hv); sp=np.clip(n@hv,0,1)**34
bl=np.asarray(Image.fromarray(hh).filter(ImageFilter.GaussianBlur(9)) if 0 else Image.fromarray(np.uint8(np.clip(hh*14+90,0,255))).filter(ImageFilter.GaussianBlur(10)),np.float32); ao=np.clip(1+(hh*14+90-bl)/150,.45,1.12)
k=(.30+.92*dif)*ao*(1+G*.05+g2*.07)+sp*.28
rgb=np.dstack([k*.80,k*.80,k*.80]); alt=np.array([1.18,1.0,.62]); rgb=np.where(ink[...,None]>0,rgb*.55+1.0*alt*np.array([.55,.5,.42])*k[...,None],rgb)
Image.fromarray(np.uint8(np.clip(rgb*255,0,255))).resize((W,H),Image.LANCZOS).save('game/hero/kanat.jpg',quality=76,optimize=True,progressive=True)
import os;print(os.path.getsize('game/hero/kanat.jpg')>>10,'KB')
