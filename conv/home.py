import sys; sys.path.insert(0,'conv'); from h import *
for (w,h,m,l,n) in [(1366,768,False,'tr','ha'),(390,780,True,'ru','hb')]:
    p,b,g=start(w=w,h=h,q=0,lang=l,mobile=m); g.wait_for_timeout(2500); g.evaluate("document.querySelectorAll('#tabs button')[1].click()"); g.wait_for_timeout(3000); g.screenshot(path=n+'1.png'); g.wait_for_timeout(9500); g.screenshot(path=n+'2.png'); b.close();p.stop()
