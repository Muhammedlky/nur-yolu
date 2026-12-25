import sys; sys.path.insert(0,'conv'); from h import *
hero=sys.argv[1]
p,b,g=start(ch=0,hero=hero)
print(g.evaluate("(()=>{const o={};G.w.traverse(m=>{if(m.isInstancedMesh)o[m.material.color.getHexString()+m.count]=(m.geometry.index?.count||m.geometry.attributes.position.count)/3*m.count});return o})()") if hero=='girl' else '')
g.evaluate('G.skip()'); g.evaluate('sim(1)'); g.evaluate('G.skip()'); g.evaluate('sim(.5)'); g.evaluate("document.querySelector('#cap').style.opacity=0;0")
g.evaluate('G.yaw=G.p.o.rotation.y+.5;G.dist=2.6;G.pitch=.05'); g.evaluate('sim(1.4)'); snap(g,hero+'1.png')
g.evaluate('G.dist=3.4;G.yaw=0;G.keys.u=1;0'); g.evaluate('sim(1.6)'); snap(g,hero+'2.png'); g.evaluate('G.yaw=1.5;G.keys.run=1;0'); g.evaluate('sim(1.3)'); g.evaluate('G.camP=null;0');  snap(g,hero+'3.png')
b.close();p.stop()
