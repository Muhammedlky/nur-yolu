# ana sayfa kareleri: her hikâyeden 3 canlandırma karesi + derinlik haritası
import sys,base64,os,re; sys.path.insert(0,'conv'); from h import *
src=open('conv/beat.py').read(); JS=src[src.find('g.evaluate("""')+14:src.find('""")\nrows')]
JS=JS.replace("for(let s=0;s<Math.min(n,L.length);s++){const T1=D*(s+.6)/L.length;","for(const s of [Math.min(n,L.length-1)]){const T1=D*.62;").replace("o.push(g.cv.toDataURL('image/jpeg',.9).slice(23))","""g.frame(.001);o.push(g.cv.toDataURL('image/jpeg',.86).slice(23));{const T=(await import('/game/js/world.js')).T,{FullScreenQuad}=await import('/game/lib/postprocessing/Pass.js');const rt=window.DRT??=new T.WebGLRenderTarget(400,225),q=window.DQ??=new FullScreenQuad(new T.ShaderMaterial({uniforms:{d:{value:null},n:{value:.1},f:{value:1200}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 u;uniform sampler2D d;uniform float n,f;void main(){float z=0.;z=texture2D(d,u).x;float l=n*f/(f-z*(f-n));gl_FragColor=vec4(vec3(1./(1.+l*.075)),1.);}'}));q.material.uniforms.d.value=g.ao.beautyRenderTarget.depthTexture;g.R.setRenderTarget(rt);q.render(g.R);g.R.setRenderTarget(null);const px=new Uint8Array(400*225*4);g.R.readRenderTargetPixels(rt,0,0,400,225,px);const c=document.createElement('canvas');c.width=400;c.height=225;const x=c.getContext('2d'),I=x.createImageData(400,225);for(let j=0;j<225;j++)for(let i=0;i<400;i++){const a=(j*400+i)*4,b=((224-j)*400+i)*4;I.data[a]=I.data[a+1]=I.data[a+2]=px[b];I.data[a+3]=255}x.putImageData(I,0,0);o.push(c.toDataURL('image/jpeg',.9).slice(23))}""")
os.makedirs('game/hero',exist_ok=True); ids=sys.argv[1:]; cnt=0
def go():
    p,b,g=start(w=1600,h=900,q=2); g.set_default_timeout(400000); g.evaluate("G.vol&&0"); g.evaluate(JS); return p,b,g
p=None
for id in ids:
    if all(os.path.exists(f'game/hero/{id}_{k}.jpg') for k in range(3)): continue
    if p is None or cnt%5==0:
        if p: b.close();p.stop()
        p,b,g=go()
    cnt+=1
    C=g.evaluate("id=>P.CAST[id]",id); S=g.evaluate("id=>F.FILM[id].b.map(b=>b.set)",id); pick=[]
    pr=[i for i,c in enumerate(C) if c not in('none','light','deny','heed')]+[i for i,c in enumerate(C) if c in('heed','light','deny')]+[i for i,c in enumerate(C) if c=='none']
    for i in pr:
        if len(pick)<3 and not any(C[i]==C[j] or S[i]==S[j] for j in pick): pick.append(i)
    for i in pr:
        if len(pick)<3 and i not in pick and not any(C[i]==C[j] and S[i]==S[j] for j in pick): pick.append(i)
    for i in range(len(C)):
        if len(pick)<3 and i not in pick: pick.append(i)
    for k,i in enumerate(pick[:3]):
        try: o,ms,ok=g.evaluate("a=>BT(...a)",[id,i,[0,1,0][k]])
        except Exception as e: print('HATA',id,i,str(e)[:300]); cnt=4; break
        open(f'game/hero/{id}_{k}.jpg','wb').write(base64.b64decode(o[0])); open(f'game/hero/{id}_{k}d.jpg','wb').write(base64.b64decode(o[1])); print(id,k,i,C[i],S[i],len(o[0])//1366,'KB',flush=True)
if p: b.close();p.stop()
print('BITTI')
