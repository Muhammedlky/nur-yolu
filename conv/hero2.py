# conv/hero.py'nin tek tek karelerini birleştirir: <id>.jpg (içinde derinlik de var), cards.jpg, kapi.jpg. Tek kareleri siler.
import os,glob,io,struct;from PIL import Image,ImageOps
def paket(R,D):
    # sıra: 1. kare renk (jpg, içinde boylar), 1. derinlik, 2. renk, ... : ilk kare dosyanın başı inince görünür (cine.js cift)
    P=[]
    for k in range(3):
        for im,wh,j in ((R[k],(1600,900),k==0),(D[k],(800,450),False)):
            o=io.BytesIO(); im=im.convert('RGB'); im=im if im.size==wh else im.resize(wh,Image.LANCZOS)
            im.save(o,'JPEG',quality=78,progressive=True,optimize=True) if j else im.save(o,'WEBP',quality=80 if wh[0]>800 else 72,method=6); P.append(o.getvalue())
    P[0]=P[0][:2]+b'\xff\xfe'+struct.pack('>H',30)+b'NUR1'+struct.pack('>6I',len(P[0])+32,*map(len,P[1:]))+P[0][2:]; return b''.join(P)
def ac(f):
    b=open(f,'rb').read(); L=struct.unpack('>6I',b[10:34]); o=0; r=[]
    for n in L: r.append(Image.open(io.BytesIO(b[o:o+n])).convert('RGB')); o+=n
    return r[0::2],r[1::2]
G='game/hero/'; IDS=[f'p{i}' for i in range(1,26)]+[f's{i}' for i in range(1,18)]+[f't{i}' for i in range(1,15)]
for i in IDS:
    if not all(os.path.exists(f'{G}{i}_{k}{d}.jpg') for k in range(3) for d in ('','d')): print('eksik',i); continue
    b=paket(*[[Image.open(f'{G}{i}_{k}{d}.jpg') for k in range(3)] for d in ('','d')]); open(f'{G}{i}.jpg','wb').write(b)
C=Image.new('RGB',(720,135*len(IDS)))
for r,i in enumerate(IDS): [C.paste(c.resize((240,135),Image.LANCZOS),(k*240,r*135)) for k,c in enumerate(ac(f'{G}{i}.jpg')[0])]
C.save(G+'cards.jpg',quality=78,optimize=True)
# kapılar: (hikâye, kare, yatay odak)
K=[('p3',0,.62),('s6',0,.5),('t9',0,.5),('t6',0,.5),('s13',0,.4)]
if os.path.exists('conv/kapi.json'): import json; K=json.load(open('conv/kapi.json'))
S=Image.new('RGB',(5*440,720)); [S.paste(ImageOps.fit(ac(f'{G}{n}.jpg')[0][k],(440,720),Image.LANCZOS,centering=(x,.5)),(j*440,0)) for j,(n,k,x) in enumerate(K)]; S.save(G+'kapi.jpg',quality=82,optimize=True)
for f in glob.glob(G+'*_[0-2]*.jpg'): os.remove(f)
