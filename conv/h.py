import os
from playwright.sync_api import sync_playwright
EXE='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None  # bulut ortamında hazır tarayıcı
JS='''window.STOP=1;const D=G.draw;window.shot=()=>{G.draw=D;G.frame(.016)};window.sim=async(s)=>{G.draw=()=>{};for(let i=0;i<s*25;i++){G.frame(.04);if(i%3==0)await new Promise(r=>setTimeout(r,0))}};
window.walk=async(max=60)=>{for(let i=0;i<max*5;i++){if(!G.goal)return 'nogoal';const p=G.p.o.position;const d=Math.hypot(G.goal[0]-p.x,G.goal[1]-p.z);G.yaw=Math.atan2(G.goal[0]-p.x,G.goal[1]-p.z)+Math.PI;if(!G.goal||d<.9)break;if(G.lastp&&Math.hypot(G.lastp[0]-p.x,G.lastp[1]-p.z)<.05&&d>1.8)G.yaw+=1.1*(i%10<5?1:-1);G.lastp=[p.x,p.z];G.keys.u=1;G.keys.run=1;await sim(.2)}G.keys={};return 'ok'};'''
def start(w=1100,h=640,ch=None,mobile=False,hero='girl',lang='tr',q=2,age='s'):
    p=sync_playwright().start(); b=p.chromium.launch(executable_path=EXE,args=['--use-gl=angle','--use-angle=swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    g=b.new_page(viewport={'width':w,'height':h},has_touch=mobile,is_mobile=mobile) if mobile else b.new_page(viewport={'width':w,'height':h})
    g.on('console',lambda m:print('C',m.text[:900]) if m.type=='error' or m.type=='warning' and 'ReadPixels' not in m.text else None); g.on('pageerror',lambda e:print('ERR',str(e)[:900],(e.stack or '')[:500]))
    g.add_init_script("localStorage.setItem('nuryolu_isik','1');localStorage.setItem('nuryolu_q','%d');localStorage.setItem('nuryolu_age','\"%s\"');"%(q,age)+"localStorage.setItem('nuryolu_hero','\"%s\"');localStorage.setItem('nuryolu_lang','\"%s\"')"%(hero,lang))
    g.add_init_script("localStorage.setItem('nuryolu_seen',JSON.stringify(Object.fromEntries([...Array(25)].map((_,i)=>['p'+(i+1),1]))))")
    g.goto('http://localhost:8123/game/index.html'); g.wait_for_function('window.READY',timeout=45000); g.evaluate(JS)
    if ch is not None: 
        g.evaluate(f"playId('{ch}')") if isinstance(ch,str) else g.evaluate(f"(()=>{{const c=document.querySelectorAll('.cd')[{ch}];if(!c.classList.contains('sel'))c.click();document.querySelector('#hb .pri').click()}})()"); g.wait_for_function("!document.querySelector('#igo').disabled",timeout=90000); g.screenshot(path='intro.png'); g.evaluate("document.querySelector('#igo').click()"); g.wait_for_timeout(700)
    return p,b,g
def snap(g,n): g.evaluate('shot()'); g.wait_for_timeout(150); g.screenshot(path=n)
