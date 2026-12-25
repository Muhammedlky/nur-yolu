import sys; sys.path.insert(0,'conv'); from h import *
eras=sys.argv[1].split(','); 
JS2="""async([e,cam,an])=>{const W=await import('/game/js/world.js'),A=await import('/game/js/actors.js');for(const i of ['home','cine','fade'])document.getElementById(i).style.display='none';const g=G;g.hid=false;g.mode='idle';g.clear();g.h=()=>0;g.w.add(W.terrain(()=>0,{dry:1.1,tintB:'#cdb48e'}));g.sky.set('day');g.p.o.visible=false;await g.era(e);g.p.o.visible=false;const L=[];const E=A.ERA[e];let x=0;const T=E.men.length+E.wom.length+2;const put=(p)=>{p.o.position.x=(x++-(T-1)/2)*.92;g.w.add(p.o);p.play(an||'Idle_Loop',0);L.push(p)};for(let i=0;i<E.men.length;i++)put(new A.Person('boy',{i}));for(let i=0;i<E.wom.length;i++)put(new A.Person('girl',{i}));put(new A.Person('boy',{child:true,i:0}));put(new A.Person('girl',{child:true,i:0}));g.upd=[dt=>L.forEach(p=>p.tick(dt))];g.sky.sun.position;g.camFn=(d,c)=>{c.position.set(...cam[0]);c.lookAt(...cam[1]);if(c.fov!=34){c.fov=34;c.updateProjectionMatrix()}};await sim(1.3)}"""
if __name__=='__main__':
    p,b,g=start(w=1400,h=620,q=2); g.set_default_timeout(120000)
    for i,e in enumerate(eras):
        g.evaluate(JS2,[e,[[1.4,1.5,4.6],[1.4,1.0,0]],sys.argv[2] if len(sys.argv)>2 else None]); g.wait_for_timeout(500); snap(g,f'e{i}.png')
    b.close();p.stop()
