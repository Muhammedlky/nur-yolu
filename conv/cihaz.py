# Cihaz boyutları denemesi: python3 conv/cihaz.py [cihaz,cihaz|hepsi] [çıktı klasörü]
# Her boyutta ana sayfa, ayarlar, bölüm girişi, oyun, konuşma, soru ve mola ekranını çeker; taşan, küçük ya da üst üste binen düğmeleri yazar.
import sys,os; sys.path.insert(0,'conv'); from h import *
CIHAZ={'tel_dik':(390,780,1),'tel_yat':(780,360,1),'kucuk_dik':(360,640,1),'kucuk_yat':(640,340,1),'buyuk_yat':(932,430,1),'tab_dik':(820,1180,1),'tab_yat':(1180,820,1),'tabk_yat':(1024,768,1),'pc':(1366,768,0),'pcb':(1920,1080,0)}
CHK='''(ad)=>{const W=innerWidth,H=innerHeight,out=[];const vis=e=>{if(!e.offsetParent&&getComputedStyle(e).position!='fixed')return 0;const c=getComputedStyle(e);if(c.visibility=='hidden'||+c.opacity<.05)return 0;const r=e.getBoundingClientRect();return r.width>1&&r.height>1};
const nm=e=>e.id||e.className||e.tagName;const top=[...document.querySelectorAll('button,input,#obj,#orb,#cap,#toast,#help,.card,.sheet,.gq')].filter(vis);
const inScroll=e=>{for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement){const o=getComputedStyle(p);if(/auto|scroll/.test(o.overflowX+o.overflowY)&&(p.scrollWidth>p.clientWidth+1||p.scrollHeight>p.clientHeight+1))return 1}return 0};
for(const e of top){const r=e.getBoundingClientRect();if(!inScroll(e)&&(r.left<-1||r.top<-1||r.right>W+1||r.bottom>H+1))out.push('TAŞIYOR '+nm(e)+' '+[r.left,r.top,r.right,r.bottom].map(Math.round));if(e.tagName=='BUTTON'&&!e.classList.contains('kw')&&(r.height<38||r.width<38))out.push('KÜÇÜK '+nm(e)+' '+Math.round(r.width)+'x'+Math.round(r.height))}
const L=['obj','tr','act','jmp','cap','help','toast'].map(i=>document.getElementById(i)).filter(e=>e&&vis(e));for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i].getBoundingClientRect(),b=L[j].getBoundingClientRect();if(a.left<b.right-2&&b.left<a.right-2&&a.top<b.bottom-2&&b.top<a.bottom-2)out.push('ÜST ÜSTE '+L[i].id+'+'+L[j].id)}
for(const e of document.querySelectorAll('.card,.sheet,#hero,#intro'))if(vis(e)&&e.scrollHeight>e.clientHeight+2)out.push('KAYDIRMALI '+nm(e)+' '+e.scrollHeight+'>'+e.clientHeight);
if(document.documentElement.scrollWidth>W)out.push('SAYFA GENİŞ');return out}'''
def main():
    want=sys.argv[1] if len(sys.argv)>1 else 'hepsi'; out=sys.argv[2] if len(sys.argv)>2 else 'conv/out'; lang=sys.argv[3] if len(sys.argv)>3 else 'tr'; os.makedirs(out,exist_ok=True)
    for ad in (CIHAZ if want=='hepsi' else want.split(',')):
        w,h,m=CIHAZ[ad]; p,b,g=start(w=w,h=h,mobile=bool(m),q=1 if m else 2,lang=lang); g.set_default_timeout(150000)
        cik=[47,21,0,0] if m and h>w else [0,21,47,47] if m and h<500 else [0]*4  # çentik payı
        if any(cik): g.context.new_cdp_session(g).send('Emulation.setSafeAreaInsetsOverride',{'insets':dict(zip(['top','bottom','left','right'],cik))})
        def cek(n):
            g.wait_for_timeout(350); r=g.evaluate(f'({CHK})()'); g.screenshot(path=f'{out}/{ad}_{n}.png'); print(ad,n,'tamam' if not r else '; '.join(r),flush=True)
        g.wait_for_timeout(2500); cek('1ana'); g.evaluate("document.querySelectorAll('.kp')[0].click()"); cek('1yol')
        g.evaluate("document.querySelector('#sb').click()"); cek('2ayar'); g.evaluate("document.querySelector('#sok').click()")
        g.evaluate("(()=>{const c=document.querySelectorAll('.cd')[0];if(!c.classList.contains('sel'))c.click();document.querySelector('#hb .pri').click()})()"); g.wait_for_function("!document.querySelector('#igo').disabled"); cek('3giris')
        g.evaluate("document.querySelector('#igo').click()"); g.wait_for_timeout(700); g.evaluate('sim(1.5)'); g.evaluate('shot()'); cek('4konusma')
        for _ in range(30):
            if g.evaluate("G.sayOn"): g.evaluate("G.skip()"); g.evaluate("sim(.4)")
            elif g.evaluate("!!G.goal"): break
            else: g.evaluate("sim(.5)")
        g.evaluate("(()=>{const a=document.getElementById('act');a.hidden=false;document.getElementById('actt').textContent=G.ui('b_stone');const s=document.getElementById('stick');s.classList.add('on')})()"); g.evaluate('shot()'); g.evaluate("document.getElementById('act').hidden=false"); cek('5oyun')
        g.evaluate("document.querySelector('#pb').click()"); cek('6mola'); g.evaluate("document.querySelector('#pr').click()")
        g.evaluate("import('./js/mini.js').then(m=>{m.quiz(G,'yusuf')})"); g.wait_for_timeout(600); cek('7soru')
        g.evaluate("import('./js/mini.js').then(m=>{m.writeNun(G)})"); g.wait_for_timeout(500); cek('8nun'); g.evaluate("document.getElementById('mini').innerHTML='';G.word('dua')"); cek('9kelime'); b.close(); p.stop()
if __name__=='__main__': main()
