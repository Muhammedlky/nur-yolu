import sys; sys.path.insert(0,'conv'); from h import *
p,b,g=start(w=1100,h=600,q=2)
i=0
for id,sk,cam in [('adem','dawn','[14,6,40],[4,8,0]'),('hud','gold','[4,3,40],[0,9,0]'),('salih','day','[8,4,50],[4,9,10]'),('ibrahim','night','[2,3,30],[0,14,-34]'),('nuh','storm','[30,5,30],[0,8,0]'),('ibrahim','clear','[20,5,20],[-10,9,-34]')]:
    g.evaluate("""async([id,sk,a,l])=>{const C={...await import('/game/js/chapters.js'),...await import('/game/js/chapters2.js')};document.getElementById('home').hidden=true;G.hid=false;G.mode='play';G.clear();await C[id].build(G);G.sky.set(sk);G.camFn=(d,c)=>{const y=G.h(a[0],a[2]);c.position.set(a[0],y+a[1],a[2]);c.lookAt(...l)};G.p.o.visible=false;await sim(.5)}""",[id,sk]+eval('['+cam+']')); snap(g,f'k{i}.png'); i+=1
b.close();p.stop()
