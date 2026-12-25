import sys; sys.path.insert(0,'conv'); from h import *
p,b,g=start(w=1100,h=620,q=0); g.evaluate("window.STOP=0")
g.on('requestfailed',lambda r:print('FAIL',r.url[-50:]))
g.mouse.click(550,200); g.wait_for_timeout(500)
print(g.evaluate("""async()=>{const S=await import('/game/js/sound.js');S.unlock();const o={};S.ambience({wind:1,water:1,birds:1,sheep:1,gulls:1,crowd:1,howl:1,trees:1,crickets:1,fire:1,rain:1,sea:1,sand:1});await new Promise(r=>setTimeout(r,2500));let err=[];for(const k in S.fx){try{S.fx[k]()}catch(e){err.push(k+e)}}o.err=err;o.play=S.play('hoof');o.v=[...document.querySelectorAll('#cine video')].map(v=>[v.src.slice(-14),v.readyState,v.error?.message,v.canPlayType('video/mp4; codecs="avc1.640028"')]);return JSON.stringify(o)}"""))
g.evaluate("""window.AN=null"""); g.wait_for_timeout(800)
b.close();p.stop()
