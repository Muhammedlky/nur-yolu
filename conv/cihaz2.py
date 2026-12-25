# Film, soru, ders ve kelime ekranları: python3 conv/cihaz2.py <cihaz,cihaz> [çıktı klasörü] [dil]
# "ozellik" cihazı: tam ekran, geri tuşu, ekran kilidi ve internetsiz açılış denemesi
import sys,os; sys.path.insert(0,'conv'); from cihaz import *
def ekran(ad,out,lang):
    w,h,m=CIHAZ[ad]; p,b,g=start(w=w,h=h,mobile=bool(m),q=0,lang=lang); g.set_default_timeout(150000)
    cik=[47,21,0,0] if m and h>w else [0,21,47,47] if m and h<500 else [0]*4
    if any(cik): g.context.new_cdp_session(g).send('Emulation.setSafeAreaInsetsOverride',{'insets':dict(zip(['top','bottom','left','right'],cik))})
    def cek(n): g.wait_for_timeout(350); r=g.evaluate(f'({CHK})()'); g.screenshot(path=f'{out}/{ad}_{n}.png'); print(ad,n,'tamam' if not r else '; '.join(r),flush=True)
    ac=lambda a,i:(g.evaluate(f"document.querySelectorAll('#tabs button')[{a}].click()"),g.wait_for_timeout(500),g.evaluate(f"(()=>{{const c=document.querySelectorAll('.cd')[{i}];if(!c.classList.contains('sel'))c.click()}})()"),g.wait_for_timeout(300))
    g.evaluate("G.known=['dua','sabir','allah','peygamber','umit','adalet'];document.querySelector('#wb').click()"); cek('a_kelimeler'); g.evaluate("document.querySelector('#wx').click()")
    ac(3,0); g.evaluate("document.querySelector('#hb .pri').click()"); g.wait_for_timeout(600); n=0
    for k in range(12):
        c=g.evaluate("document.getElementById('lbody').className")
        if g.evaluate("document.getElementById('les').hidden"): break
        if not os.path.exists(f'{out}/{ad}_b_{c}.png'): cek('b_'+c)
        g.evaluate("(()=>{for(let i=0;i<12;i++)document.querySelectorAll('#lbody .ww button,#lbody .ords button:not(.used),#lbody .opt').forEach(b=>b.disabled||b.click());document.getElementById('lnext').disabled=false;document.getElementById('lnext').click()})()"); g.wait_for_timeout(200)
    if not g.evaluate("document.getElementById('les').hidden"): g.evaluate("document.getElementById('lx').click()")
    g.evaluate('window.STOP=0'); ac(1,0); cek('c_uzun'); g.evaluate("document.querySelector('#hb .pri').click()"); g.wait_for_function("document.querySelector('#sc').textContent.length>5"); g.wait_for_timeout(1200); cek('d_film')
    g.evaluate("document.querySelector('#sfx').click();window.STOP=1")
    g.wait_for_function("document.querySelectorAll('#sg_ .pk button').length>1"); g.wait_for_timeout(700)
    for k in range(3):
        cek(f'e_soru{k}'); g.evaluate("(async()=>{for(const x of document.querySelectorAll('#sg_ .pk button'))if(!x.disabled&&!document.querySelector('#sg_ .ok')){x.click();await new Promise(r=>setTimeout(r,100))}})()"); g.wait_for_timeout(2100)
    cek('f_yildiz'); b.close(); p.stop()
def ozellik():
    p=sync_playwright().start(); b=p.chromium.launch(executable_path=EXE,args=['--use-gl=angle','--use-angle=swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':780,'height':360},has_touch=True,is_mobile=True); g=c.new_page(); g.on('pageerror',lambda e:print('HATA',e)); g.set_default_timeout(60000)
    g.add_init_script("localStorage.setItem('nuryolu_q','0')")
    g.goto('http://localhost:8123/game/'); g.wait_for_function('window.READY'); g.evaluate("navigator.serviceWorker.ready.then(()=>1)")
    print('kurulum engelleri',c.new_cdp_session(g).send('Page.getInstallabilityErrors')['installabilityErrors'], c.new_cdp_session(g).send('Page.getAppManifest')['errors'])
    st=lambda n:print(n,g.evaluate("({tam:!!document.fullscreenElement,yon:screen.orientation.type,oyun:!document.getElementById('hud').hidden,mola:!document.getElementById('pause').hidden,ana:!document.getElementById('home').hidden,film:!document.getElementById('story').hidden,ny:!!history.state?.ny,url:location.pathname})"),flush=True)
    st('ilk'); (g.evaluate("document.querySelector('.gate')&&document.querySelectorAll('.kp')[0].click()"),g.wait_for_timeout(500),g.tap('#hb .pri')); g.wait_for_timeout(3000); st('film basladi'); g.evaluate('history.back()'); g.wait_for_timeout(1200); st('filmde geri')
    g.evaluate("localStorage.setItem('nuryolu_seen','{\"p1\":1}')"); g.reload(); g.wait_for_function('window.READY'); (g.evaluate("document.querySelector('.gate')&&document.querySelectorAll('.kp')[0].click()"),g.wait_for_timeout(500),g.tap('#hb .pri')); g.wait_for_function("!document.querySelector('#igo').disabled"); g.tap('#igo'); g.wait_for_timeout(1500); st('oyunda')
    g.evaluate('history.back()'); g.wait_for_timeout(1000); st('geri 1'); g.evaluate('history.back()'); g.wait_for_timeout(1200); st('geri 2')
    c.set_offline(True); g.reload(); g.wait_for_function('window.READY'); g.wait_for_timeout(1500); st('internetsiz'); (g.evaluate("document.querySelector('.gate')&&document.querySelectorAll('.kp')[0].click()"),g.wait_for_timeout(500),g.tap('#hb .pri')); g.wait_for_function("!document.querySelector('#igo').disabled"); print('internetsiz bolum acildi'); b.close(); p.stop()
if __name__=='__main__':
    out=sys.argv[2] if len(sys.argv)>2 else 'conv/out'; os.makedirs(out,exist_ok=True)
    for ad in sys.argv[1].split(','): ozellik() if ad=='ozellik' else ekran(ad,out,sys.argv[3] if len(sys.argv)>3 else 'tr')
