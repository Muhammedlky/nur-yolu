# Uygulama simgeleri ve açılış görüntüsü: python3 conv/simge.py  (sunucu 8123'te açık olmalı)
from h import *
LOGO='<path fill="#ffd27a" d="M24 1l6.7 6.7h9.6v9.6L47 24l-6.7 6.7v9.6h-9.6L24 47l-6.7-6.7H7.7v-9.6L1 24l6.7-6.7V7.7h9.6z"/><path fill="#173a8c" d="M29.5 14.3a11 11 0 1 0 0 19.4 9 9 0 1 1 0-19.4z"/>'
def svg(n,k,r): m=n*(1-k)/2; return f'<svg xmlns="http://www.w3.org/2000/svg" width="{n}" height="{n}" style="display:block"><defs><radialGradient id="g" cy=".38" r=".75"><stop stop-color="#2a56bd"/><stop offset="1" stop-color="#0c1f55"/></radialGradient></defs><rect width="{n}" height="{n}" rx="{r*n}" fill="url(#g)"/><svg x="{m}" y="{m}" width="{n*k}" height="{n*k}" viewBox="0 0 48 48">{LOGO}</svg></svg>'
if __name__=='__main__':
    p=sync_playwright().start(); b=p.chromium.launch(executable_path=EXE,args=['--use-gl=angle','--use-angle=swiftshader','--ignore-gpu-blocklist'])
    for ad,n,k,r in [('192',192,.74,.22),('512',512,.74,.22),('dolu512',512,.58,0),('apple',180,.7,0)]:
        g=b.new_page(viewport={'width':n,'height':n}); g.set_content(f'<body style="margin:0;background:transparent">{svg(n,k,r)}'); g.screenshot(path=f'game/simge/{ad}.png',omit_background=True); g.close()
    for ad,w,h,s in [('genis',1280,720,1),('dik',360,640,2)]:
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=s); g=c.new_page(); g.goto('http://localhost:8123/game/'); g.wait_for_timeout(5000); g.screenshot(path=f'game/simge/{ad}.jpg',type='jpeg',quality=82); c.close()
    b.close(); p.stop()
