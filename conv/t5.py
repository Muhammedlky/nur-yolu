import sys; sys.path.insert(0,'conv'); from h import *
p,b,g=start(ch=1,lang='tr')
print(g.evaluate("(()=>{const o={};let n=0;G.w.traverse(m=>{if(m.isMesh){let r=m;while(r.parent!==G.w)r=r.parent;const k=(m.isSkinnedMesh?'skin':m.isInstancedMesh?'inst':'mesh')+[].concat(m.material).length;o[k]=(o[k]||0)+1}});G.hi=false;G.R.render(G.scene,G.cam);o.calls=G.R.info.render.calls;return o})()"))
g.evaluate('G.skip()'); g.evaluate("G.abort()"); g.evaluate("import('./js/chapters.js').then(m=>{window.CH=m;0})")
b.close();p.stop()
