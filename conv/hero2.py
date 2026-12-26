# conv/hero.py'nin tek tek karelerini birleştirir: <id>.jpg (içinde derinlik de var), cards.jpg, kapi.jpg. Tek kareleri siler.
import os,glob;from PIL import Image,ImageOps
G='game/hero/'; IDS=[f'p{i}' for i in range(1,26)]+[f's{i}' for i in range(1,18)]+[f't{i}' for i in range(1,15)]
for i in IDS:
    if not all(os.path.exists(f'{G}{i}_{k}{d}.jpg') for k in range(3) for d in ('','d')): print('eksik',i); continue
    for d,w,h,q in (('',1600,900,80),('d',800,450,80)):
        S=Image.new('RGB',(w,h*3)); [S.paste(Image.open(f'{G}{i}_{k}{d}.jpg').convert('RGB').resize((w,h),Image.LANCZOS),(0,k*h)) for k in range(3)]; S.save(f'{G}{i}{d}.jpg',quality=q,optimize=True,progressive=True)
    A,B=(open(f'{G}{i}{d}.jpg','rb').read() for d in ('','d')); open(f'{G}{i}.jpg','wb').write(A+B+len(B).to_bytes(4,'big')); os.remove(f'{G}{i}d.jpg')   # tek dosya: renk + derinlik + boy (cine.js cift())
C=Image.new('RGB',(720,135*len(IDS)))
for r,i in enumerate(IDS): C.paste(Image.open(f'{G}{i}.jpg').resize((240,405),Image.LANCZOS) .crop((0,0,240,135)),(0,r*135)); s=Image.open(f'{G}{i}.jpg').resize((240,405),Image.LANCZOS); [C.paste(s.crop((0,k*135,240,k*135+135)),(k*240,r*135)) for k in range(3)]
C.save(G+'cards.jpg',quality=78,optimize=True)
# kapılar: (hikâye, kare, yatay odak)
K=[('p3',0,.62),('s6',0,.5),('t9',0,.5),('t6',0,.5),('s13',0,.4)]
if os.path.exists('conv/kapi.json'): import json; K=json.load(open('conv/kapi.json'))
S=Image.new('RGB',(5*560,720)); [S.paste(ImageOps.fit(Image.open(f'{G}{n}.jpg').crop((0,k*900,1600,k*900+900)),(560,720),Image.LANCZOS,centering=(x,.5)),(j*560,0)) for j,(n,k,x) in enumerate(K)]; S.save(G+'kapi.jpg',quality=82,optimize=True)
for f in glob.glob(G+'*_[0-2]*.jpg'): os.remove(f)
