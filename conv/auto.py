import sys,time; sys.path.insert(0,'conv'); from h import *
ch=int(sys.argv[1]) if sys.argv[1].isdigit() else sys.argv[1]; lang=sys.argv[2]; hero=sys.argv[3]; lim=int(sys.argv[4]) if len(sys.argv)>4 else 400
p,b,g=start(ch=ch,hero=hero,lang=lang,w=960,h=560,q=int(sys.argv[5]) if len(sys.argv)>5 else 2); g.set_default_timeout(20000)
n=0; last=None; t0=time.time(); it=0; seen=0
def st(): return g.evaluate("({o:document.getElementById('obj').hidden?'':document.getElementById('objt').textContent,n:document.getElementById('objn').textContent,s:G.sayOn,goal:!!G.goal,tg:!!G.target,mini:document.getElementById('mini').className+(document.querySelector('#nun')?'nun':document.querySelector('#sbar')?'sew':document.querySelector('.stars')?'stars':document.querySelector('.opt')?'quiz':''),end:!document.getElementById('end').hidden,cap:document.getElementById('capt').textContent.slice(0,40),capv:!document.getElementById('cap').hidden,shot:!!G.shot,p:G.p.o.position.toArray().map(v=>+v.toFixed(1)),got:G.got})")
def snapn(tag):
    global n; n+=1; g.evaluate('sim(1.6)'); snap(g,f'c{ch}_{n:02d}.png'); print(n,tag,flush=True)
while time.time()-t0<lim:
    it+=1; s=st();
    if s['goal'] and not seen and g.evaluate('!!G.mount'): seen=1; g.evaluate('G.keys={u:1,run:1}'); g.evaluate('sim(1.4)'); snap(g,f'c{ch}_ride.png'); g.evaluate('G.keys={}')
    key=(s['o'],s['mini'],s['cap'] if s['capv'] else '')
    if key!=last: print(round(time.time()-t0),s['o'],s['n'],s['mini'],s['cap'] if s['capv'] else '',s['p'],flush=True); last=key; snapn('') 
    if not seen and time.time()-t0>25 and n==0: print('STUCK'); break
    if s['end']: snap(g,f'c{ch}_end.png'); print('END',s['got']); break
    if s['mini']=='nun':
        bx=g.locator('#nun').bounding_box(); g.evaluate("""()=>{const v=document.getElementById('nun'),r=v.getBoundingClientRect(),s=Math.min(r.width/480,r.height/330),ox=r.left+(r.width-480*s)/2,oy=r.top+(r.height-330*s)/2,gp=v.querySelector('.guide'),L=gp.getTotalLength();v.setPointerCapture=()=>{};const ev=(t,x,y)=>v.dispatchEvent(new PointerEvent(t,{clientX:ox+x*s,clientY:oy+y*s,buttons:1,pressure:.5,bubbles:true}));for(let i=0;i<=60;i++){const q=gp.getPointAtLength(L*i/60);ev(i?'pointermove':'pointerdown',q.x,q.y)}ev('pointerup',0,0);ev('pointerdown',238,84)}"""); g.wait_for_timeout(300); snap(g,f'c{ch}_nun.png'); g.wait_for_timeout(1500); continue
    if s['mini']=='sew':
        for _ in range(260):
            if g.evaluate("(()=>{if(!document.getElementById('sbar'))return 1;const q=G._sew();if(Math.abs(q.x-q.zc)<.1)q.hit();return 0})()"): break
            g.wait_for_timeout(16)
        continue
    if g.evaluate('!!G.gates'):
        g.evaluate('sim(1.2)'); snap(g,f'c{ch}_gate.png'); g.evaluate('(()=>{const q=G.gates?.find(q=>q.o==0);if(q)G.p.o.position.set(q.x,0,q.z)})()'); g.evaluate('sim(2)'); g.wait_for_timeout(200); continue
    if g.evaluate("!!document.querySelector('.arch')"):
        for _ in range(900):
            r=g.evaluate("(async()=>{if(!document.querySelector('.arch'))return 2;await sim(.04);const q=G._shoot();if(!q.busy&&Math.hypot(q.ox,q.oy)<.03){q.fire();await sim(.3);if(!window.AR){window.AR=1;return 1}}return 0})()")
            if r==1: snap(g,f'c{ch}_arch.png')
            if r==2: break
        continue
    if g.evaluate("!!document.querySelector('.scl')"):
        snap(g,f'c{ch}_scale.png'); g.evaluate('G._scale()'); g.wait_for_timeout(1500); continue
    if s['mini']=='stars':
        for i in range(g.evaluate("document.querySelectorAll('.stars g[tabindex]').length")): g.evaluate(f"document.querySelectorAll('.stars g')[{i}].dispatchEvent(new PointerEvent('pointerdown'))")
        g.wait_for_timeout(200); snap(g,f'c{ch}_star.png'); g.wait_for_timeout(2900); continue
    if s['mini']=='quiz': g.evaluate("[...document.querySelectorAll('.opt')].filter(b=>!b.disabled).forEach(b=>{if(!document.querySelector('.opt.ok'))b.click()})"); g.wait_for_timeout(1300); continue
    if s['s']: g.evaluate('G.skip()'); g.evaluate('sim(.4)'); continue
    if s['tg']: g.evaluate('G.press()'); g.evaluate('sim(1.2)'); g.evaluate('sim(2.6)'); g.wait_for_timeout(150); continue
    if s['goal'] and it%7==0: g.evaluate('G.p.o.position.set(G.goal[0]+.8,0,G.goal[1]+.9)'); g.evaluate('sim(.3)'); continue
    if s['goal']: g.evaluate('walk(4)'); g.evaluate('sim(.2)'); continue
    g.evaluate('sim(1)'); g.wait_for_timeout(120)
else: print('TIMEOUT',st())
b.close();p.stop()
