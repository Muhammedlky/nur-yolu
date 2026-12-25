# Fotoğraf dokuları (Poly Haven, CC0) -> game/tex. Kullanım: python3 conv/doku.py <indirilenler klasörü>
# Renk ortalaması eski dokuya göre ayarlanır; böylece sahnelerin ışık dengesi bozulmaz.
# <ad>_n.jpg: normal; <ad>_h.jpg: kırmızı+yeşil normal, mavi yükseklik (arazi için).
import sys,numpy as np;from PIL import Image
S,G=sys.argv[1],'game/tex/'
# ad: kaynak, hedef ortalama renk (doğrusal), renk eşleme oranı, boy, normal türü
L={'lawn':('leafy_grass',(.058,.066,.022),.9,1536,'h'),'ground':('dry_ground_rocks',(.150,.112,.050),.85,1536,'h'),'sand':('gravelly_sand',(.084,.065,.040),.9,1536,'h'),
 'cliff':('rock_face_03',(.245,.165,.105),.8,2048,'h'),'wall':('clay_plaster',(.56,.395,.225),.85,1536,'n'),'sandst':('rock_boulder_cracked',(.42,.325,.24),.8,1536,'n'),
 'planks':('brown_planks_09',(.32,.24,.155),.8,1536,'n'),'thatch':('reed_roof_04',(.095,.080,.060),.7,1024,'n')}
for k,(n,m,e,s,t) in L.items():
    f=lambda x:Image.open(f'{S}/{n}_{x}_2k.jpg').convert('RGB').resize((s,s),Image.LANCZOS)
    a=(np.asarray(f('diff'))/255.)**2.2; ao=np.asarray(f('arm'))[...,:1]/255.; a=a*(.35+.65*ao)
    g=np.array(m)/a.mean((0,1)); g=g**e*(np.mean(m)/a.mean())**(1-e)
    a=a*g; a=a/(1+np.maximum(a-.75,0)); Image.fromarray((np.clip(a,0,1)**(1/2.2)*255+.5).astype('uint8')).save(G+k+'.jpg',quality=80,optimize=True)
    q=np.asarray(f('nor_gl')).copy(); 
    if t=='h': h=np.asarray(f('disp')).astype(float)[...,0]; lo,hi=np.percentile(h,(1,99)); q[...,2]=np.clip((h-lo)/(hi-lo)*255,0,255)
    r=1024; Image.fromarray(q).resize((r,r),Image.LANCZOS).save(G+k+'_'+t+'.jpg',quality=80,optimize=True,subsampling=0)
    if k=='cliff': Image.fromarray(np.asarray(f('nor_gl'))).resize((1024,1024),Image.LANCZOS).save(G+'cliff_n.jpg',quality=80,optimize=True)
    print(k,g.round(2))
