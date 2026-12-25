import sys; sys.path.insert(0,'conv'); from h import *
src=open('conv/beat.py').read(); JS=src[src.find('g.evaluate("""')+14:src.find('""")\nrows')]
p,b,g=start(w=480,h=270,q=1); g.set_default_timeout(200000); g.evaluate(JS)
for id,i in [("p8",2),("s13",0),("t4",1)]:
    g.evaluate("a=>BT(...a)",[id,i,1])
    print(id,i,g.evaluate("""()=>{const L={};G.scene.traverseVisible(m=>{if(!m.isMesh)return;const g=m.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3*(m.isInstancedMesh?m.count:1);const k=([].concat(m.material)[0].name||m.material.type)+(m.isInstancedMesh?"*"+m.count:"")+(m.isSkinnedMesh?" S":"")+(m.castShadow?" c":"");L[k]=(L[k]||0)+n});return Object.entries(L).sort((a,b)=>b[1]-a[1]).slice(0,9).map(e=>e[0]+":"+(e[1]/1000|0)+"k")}"""),flush=True)
b.close();p.stop()
