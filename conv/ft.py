# film akışı: ft.py act idx lang prefix [m]
import sys,time; sys.path.insert(0,'conv'); from h import *
a,i,lg,pre=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]; m=len(sys.argv)>5
p,b,g=start(w=390 if m else 720,h=780 if m else 420,q=0,lang=lg,mobile=m); g.set_default_timeout(120000)
g.evaluate("window.STOP=0")
g.evaluate(f"document.querySelectorAll('#tabs button')[{a}].click()"); g.wait_for_timeout(500)
g.evaluate(f"(()=>{{const c=document.querySelectorAll('.cd')[{i}];if(!c.classList.contains('sel'))c.click()}})()"); g.wait_for_timeout(1500); g.screenshot(path=pre+'_00.png')
g.evaluate("document.querySelector('#hb .pri').click()")
t0=time.time(); n=0; last=''
while time.time()-t0<float(__import__('os').environ.get('T','100')):
    g.wait_for_timeout(2500); s=g.evaluate("[document.getElementById('story').hidden,document.querySelector('#fcs')?.children.length,document.querySelector('#fbar')?.style.width,document.querySelector('#sc').textContent.slice(0,60),G.hid,!!document.getElementById('sg_')?.children.length,G.t|0]")
    n+=1; k=str(s[1:4]);
    if k!=last and n<60: g.screenshot(path=f'{pre}_{n:02d}.png'); print(n,round(time.time()-t0),s)
    last=k
    if s[0] or s[5]: break
print(s); g.screenshot(path=pre+'_zz.png'); b.close();p.stop()
