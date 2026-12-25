from PIL import Image; import json,struct,io,glob
P='src/polyhaven-textures-'; out='game/tex/'
def jp(src,name,s=1024,q=82): Image.open(src).convert('RGB').resize((s,s),Image.LANCZOS).save(out+name+'.jpg',quality=q); 
for k,n,nm in [('stone','aerial_grass_rock','ground'),('stone','cliff_side','cliff'),('stone','coast_sand_rocks_02','sand'),('stone','coral_stone_wall','wall'),('wood','brown_planks_09','planks'),('wood','bark_brown_02','bark'),('organic','thatch_roof_angled','thatch'),('stone','broken_wall','brick')]:
    jp(f'{P}{k}/{n}/1k/{n}_diff_1k.jpg',nm); jp(f'{P}{k}/{n}/1k/{n}_nor_gl_1k.jpg',nm+'_n',1024 if nm in('ground','cliff') else 512,85)
jp('src/three.js/examples/textures/waternormals.jpg','water_n',512,88)
T='src/tilakverse-assets/quaternius/stylized-nature-megakit/Blends/textures/'
for n in ['Leaves_NormalTree_C','Leaves_TwistedTree_C','Grass','Flowers','Leaves']:
    im=Image.open(T+n+'.png'); print(n,im.size,im.mode); im.convert('RGBA').resize((512,512),Image.LANCZOS).save(out+n+'.png')
jp(T+'Rocks_Desert_Diffuse.png','rocks',512); jp(T+'Rocks_Diffuse.png','rocks2',512)
# karakter dokularını küçült
for f in ['Male','Female']:
    p=f'game/models/{f}.glb'; b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); bn=b[28+n:]
    vs=[bn[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']] for v in j['bufferViews']]
    for im in j.get('images',[]):
        i=Image.open(io.BytesIO(vs[im['bufferView']])); a=i.mode=='RGBA' and i.getextrema()[3][0]<250; s=min(i.size[0],1024 if i.size[0]>=1024 else 512); i=i.resize((s,s),Image.LANCZOS); o=io.BytesIO()
        if a: i.save(o,'PNG'); im['mimeType']='image/png'
        else: i.convert('RGB').save(o,'JPEG',quality=85); im['mimeType']='image/jpeg'
        print(f,im.get('name'),i.size,a); vs[im['bufferView']]=o.getvalue()
    nb=b''
    for v,d in zip(j['bufferViews'],vs): v['byteOffset']=len(nb); v['byteLength']=len(d); nb+=d+b'\0'*(-len(d)%4)
    j['buffers'][0]['byteLength']=len(nb); js=json.dumps(j).encode(); js+=b' '*(-len(js)%4)
    open(p,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(nb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(nb),0x4E4942)+nb)
