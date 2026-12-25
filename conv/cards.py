import cv2,numpy as np,sys
A="adem idris nuh hud salih ibrahim lut ismail ishak yakub yusuf suayb sea harun mount jerus spring zulkifl night ilyas elyesa zekeriyya yahya isa medina egypt market kabe kusay caravan kuyu ebabil mecca camp hakem hira habes mirac sevr kardes hendek fetihm arafat mushaf talas karahan nizamiye malazgirt konya steppe bursa fetih yavuz istanbul rasat saat canakkale kagni".split()
def crop(im,k,x,y):
    h,w=im.shape[:2]; cw=int(w*k); ch=int(cw*10/16); ch=min(ch,int(h*k)); cw=int(ch*1.6); a=int(x*w); b=int(y*h); a=min(a,w-cw); b=min(b,h-ch); return cv2.resize(im[b:b+ch,a:a+cw],(320,200),interpolation=cv2.INTER_AREA)
R=[]
for i in A:
    f=[]
    for n in (0,28,55):
        q=cv2.imread(f'film/{i}/{n:03d}.jpg'); f.append(q if q is not None else cv2.imread(f'film/{i}/000.jpg'))
    R.append(np.hstack([crop(f[0],.96,.02,.02),crop(f[1],.62,.08,.22),crop(f[2],.62,.32,.2)]))
cv2.imwrite('game/img/cards.jpg',np.vstack(R),[1,68]); print(len(R))