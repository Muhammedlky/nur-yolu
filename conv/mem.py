import sys,subprocess; sys.path.insert(0,'conv'); from h import *
p,b,g=start(w=480,h=270,q=1); g.set_default_timeout(200000)
g.evaluate("(async()=>{window.F=await import('/game/js/film.js');for(const i of ['home','cine','fade'])document.getElementById(i).style.display='none'})()")
S=['kabe','istanbul','adem','spring','market','night','kabe','istanbul','adem','spring','market','night','kabe','istanbul']
for s in S:
    r=g.evaluate("async s=>{const g=G;await F.stage(g,s,'day','arab1');g.hid=false;const a=g.cam;for(let i=0;i<3;i++)g.frame(.02);const m=g.R.info.memory;return [m.geometries,m.textures,g.R.info.programs.length,performance.memory.usedJSHeapSize>>20]}",s)
    o=subprocess.run("ps -eo rss,args | grep gpu-process | grep -v grep | sort -n | tail -1 | awk '{print int($1/1024)}'",shell=True,capture_output=True,text=True).stdout.strip()
    print(s,r,'gpuMB',o,flush=True)
b.close();p.stop()
