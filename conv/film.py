import sys,base64,os,time,subprocess; sys.path.insert(0,'conv'); from h import *
JS="""async(id)=>{window.STOP=1;const m={SC:{...(await import('/conv/scenes.js')).SC,...(await import('/conv/scenes2.js')).SC2}},ER=(await import('/conv/scenes2.js')).ER;for(const i of ['home','cine','fade'])document.getElementById(i).style.display='none';const g=G;g.hid=false;g.mode='idle';g.clear();g.rain.userData.k=0;g.sky.flash=0;g.scene.fog.density=.004;g.ground=null;g.nightK=0;g.t=2;await g.era(ER[id]||'arab');g.p.o.visible=false;const f=await m.SC[id](g);g.p.o.visible=false;g.motes.userData.set('#ffe9bf',.5,[.35,.06,.2],24);window.K=0;g.camFn=(d,c)=>{const [a,l]=f(window.K);c.position.set(...a);const h=g.h(a[0],a[2])+.8;if(a[1]<h&&h<60)c.position.y=h;if(c.fov!=46){c.fov=46;c.updateProjectionMatrix()}c.lookAt(...l)};g.shot={};g.wind=.8;const D=g.draw;g.draw=()=>{};for(let i=0;i<30;i++){g.frame(.05);if(i%6==0)await new Promise(r=>setTimeout(r,30))}g.draw=D;g.frame(.02);await new Promise(r=>setTimeout(r,700));g.frame(.02);return 1}"""
FR="""([k,dt])=>{window.K=k;G.shot={};G.frame(dt);return G.cv.toDataURL('image/jpeg',.94).slice(23)}"""
def run(ids,n,secs,w=1280,h=720):
    p,b,g=start(w=w,h=h,q=2); g.set_default_timeout(240000); g.evaluate("G.scale=1;G.R.setPixelRatio(1);G.quality(2)")
    for id in ids:
        t=time.time(); os.makedirs(f'film/{id}',exist_ok=True); g.evaluate(JS,id)
        for i in range(n):
            f=f'film/{id}/{i:03d}.jpg'; d=g.evaluate(FR,[i/max(1,n-1),secs/n]); open(f,'wb').write(base64.b64decode(d))
        print(id,round(time.time()-t),'s',flush=True)
    b.close();p.stop()
if __name__=='__main__': run(sys.argv[3].split(','),int(sys.argv[1]),float(sys.argv[2]))
