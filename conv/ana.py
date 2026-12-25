# ana sayfa ve yol ekranı, seçilen boyutlarda: python3 conv/ana.py <cihaz,..> <çıktı klasörü> [dil]
import sys,os; sys.path.insert(0,'conv'); from h import *; from cihaz import CIHAZ,CHK
out=sys.argv[2]; os.makedirs(out,exist_ok=True)
for ad in sys.argv[1].split(','):
    w,h,m=CIHAZ[ad]; p,b,g=start(w=w,h=h,mobile=bool(m),q=0,lang=sys.argv[3] if len(sys.argv)>3 else 'tr'); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
    def cek(n): g.wait_for_timeout(1500); print(ad,n,'; '.join(g.evaluate(f'({CHK})()')) or 'tamam',er); g.screenshot(path=f'{out}/{ad}_{n}.png')
    cek('kapi'); g.evaluate("document.querySelectorAll('.kp')[0].click()"); cek('yol'); g.evaluate("document.querySelectorAll('#tabs button')[4].click()"); cek('ahlak'); g.evaluate("document.querySelector('#bk').click()"); g.wait_for_timeout(300); print(g.evaluate("document.querySelector('#home').className")); b.close(); p.stop()
