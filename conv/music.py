import numpy as np,soundfile as sf,subprocess,os
SR=32000; rs=np.random.RandomState(7)
def N(m): return 440*2**((m-69)/12)
def ks(f,d,v=1,br=.5):
    n=int(SR*d); p=max(2,int(SR/f)); b=rs.rand(p)*2-1
    k=int(p*.18); b=b-np.roll(b,k)
    for _ in range(int(3*(1-br))+1): b=(b+np.roll(b,1))/2
    out=np.zeros(n); reps=n//p+1; cur=b.copy(); dec=.996 if f<200 else .993
    for r in range(reps):
        s=r*p; e=min(n,s+p); out[s:e]=cur[:e-s]; cur=dec*(.5*cur+.5*np.roll(cur,1))
    t=np.arange(n)/SR; out*=np.minimum(1,(d-t)/.05).clip(0)
    return out/np.abs(out).max()*v
def ney(seq,total,v=1):
    n=int(SR*total); f=np.zeros(n); a=np.zeros(n); 
    for s,d,m in seq:
        i,j=int(s*SR),min(n,int((s+d)*SR)); f[i:j]=N(m); q=j-i; t=np.arange(q)/SR; a[i:j]=np.maximum(a[i:j],np.minimum(1,t/.16)*np.minimum(1,(d-t)/.22).clip(0)*(.82+.18*np.sin(np.pi*t/d)))
    last=N(69)
    idx=np.where(f>0,np.arange(n),0); np.maximum.accumulate(idx,out=idx); f=f[idx]; f[f==0]=last
    k=int(.045*SR); c=np.cumsum(np.concatenate([np.full(k,f[0]),f])); f=(c[k:]-c[:-k])/k; f=f[:n]
    t=np.arange(n)/SR; vib=1+.0062*np.sin(2*np.pi*5.1*t)*np.clip(a*1.2-.2,0,1); ph=2*np.pi*np.cumsum(f*vib)/SR
    x=np.sin(ph)+.42*np.sin(2*ph+.4)+.2*np.sin(3*ph+1)+.07*np.sin(4*ph)
    br=rs.randn(n); B=np.fft.rfft(br); fr=np.fft.rfftfreq(n,1/SR); B*=np.exp(-((fr-1700)/1300)**2); br=np.fft.irfft(B,n); br/=np.abs(br).max()
    return (x*.42+br*.5)*a*v
def drum(kind,v=1):
    d=.75 if kind=='d' else .22; n=int(SR*d); t=np.arange(n)/SR
    if kind=='d': return v*(np.sin(2*np.pi*(62*t+9*(1-np.exp(-t*28))))*np.exp(-t*6.5)+.12*rs.randn(n)*np.exp(-t*60))
    if kind=='t': return v*.5*(np.sin(2*np.pi*330*t)*np.exp(-t*34)+.55*rs.randn(n)*np.exp(-t*48))
    return v*.16*rs.randn(n)*np.exp(-t*70)
def pad(ms,d,v=1,bright=500):
    n=int(SR*d); t=np.arange(n)/SR; x=np.zeros(n)
    for m in ms:
        for det in (-.07,0,.08):
            f=N(m+det); 
            for h in range(1,9): x+=np.sin(2*np.pi*f*h*t+rs.rand()*6)/h*np.exp(-f*h/bright)
    e=np.minimum(1,t/2.2)*np.minimum(1,(d-t)/2.2).clip(0); return x*e*v/len(ms)*.25
def put(b,x,s): 
    i=int(s*SR); L=len(b); j=np.arange(len(x))+i; np.add.at(b,j%L,x)
def rev(x,t60=2.6,mix=.3):
    n=int(SR*t60); ir=rs.randn(n)*np.exp(-6.9*np.arange(n)/n); ir[:int(.012*SR)]=0; k=np.cumsum(ir); ir=ir*.6+np.convolve(ir,np.ones(6)/6,'same')*.8; ir/=np.sqrt((ir**2).sum())
    L=len(x); y=np.fft.irfft(np.fft.rfft(np.resize(ir,L) if len(ir)>L else np.pad(ir,(0,L-n)))*np.fft.rfft(x),L); return x*(1-mix*.4)+y*mix
def out(b,n,mix,t60=2.6,g=.8):
    y=np.stack([rev(b,t60,mix),rev(b,t60,mix)],1); y=np.tanh(y/np.percentile(np.abs(y),99.7)*.9)*g; sf.write('/tmp/m.wav',y,SR); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/m.wav','-b:a','96k',f'game/audio/m_{n}.mp3'],check=True); print(n,len(b)/SR,os.path.getsize(f'game/audio/m_{n}.mp3')//1024)
# Hüseynî / Uşşak benzeri dizi (La kararlı): A B C D E F# G
S=[57,59,60,62,64,66,67,69,71,72,74,76,78,79,81]
def phr(l,t0,b,up=0): 
    o=[];t=t0
    for d,du in l:
        if d is not None: o.append((t,du*b*.97,S[d+7]+up if d+7<len(S) else S[-1]))
        t+=du*b
    return o
def calm():
    b=.92; T=b*56; x=np.zeros(int(SR*T))
    for i,c in enumerate([[45,52,57],[43,50,59],[45,52,60],[41,48,57],[43,50,59],[45,52,57],[45,52,57]]): put(x,pad(c,b*9.5,.55),i*b*8)
    q=phr([(4,2),(3,1),(4,1),(2,3),(None,1),(3,1),(2,1),(1,1),(0,4),(None,1)],b*4,b)+phr([(0,1),(2,1),(4,2),(5,1),(4,1),(3,1),(2,2),(1,1),(2,3),(None,1)],b*22,b)+phr([(4,1),(3,1),(2,1),(1,1),(2,1),(1,1),(0,5)],b*40,b)
    put(x,ney(q,T,.5),0)
    for i in range(28):
        for j,m in enumerate([0,2,4,2] if i%4<2 else [1,3,4,3]):
            if rs.rand()<.62: put(x,ks(N(S[m]-(12 if j==0 else 0)),2.2,.2+.06*(j==0)),(i*2+j*.5)*b)
    out(x,'calm',.42)
def adv():
    b=60/104; bars=24; T=b*4*bars; x=np.zeros(int(SR*T)); pat=[('d',0,.95),('t',1,.55),('k',1.5,.6),('d',2,.7),('d',2.5,.5),('t',3,.7),('k',3.5,.6)]
    for r in range(bars):
        for k,p,v in pat: put(x,drum(k,v*(.9+.2*rs.rand())),(r*4+p)*b)
        if r%4==3: 
            for p in (3.25,3.5,3.75): put(x,drum('t',.5),(r*4+p)*b)
        root=[0,0,-1,0,2,1,-1,0][r%8]; ms=[S[(root+q)%7]-12*(root+q<0) for q in (0,2,4)]
        for h,p in enumerate(np.arange(0,4,.5)): put(x,ks(N(ms[[0,1,2,1,0,2,1,2][h]]-(12 if h==0 else 0)),1.1,.34 if h%4==0 else .22),(r*4+p)*b)
    for i in range(bars//4): put(x,pad([[45,52,57],[43,50,55],[45,52,60],[48,55,60]][i%4],b*17,.4,700),i*16*b)
    m=[(4,1),(4,.5),(5,.5),(4,1),(2,1),(3,1),(2,.5),(1,.5),(2,2),(4,1),(4,.5),(5,.5),(6,1),(5,1),(4,1.5),(3,.5),(4,2)]; m2=[(7,1.5),(6,.5),(5,1),(4,1),(5,1),(4,.5),(3,.5),(2,2),(1,1),(2,.5),(3,.5),(2,1),(1,1),(0,4)]
    put(x,ney(phr(m,b*16,b)+phr(m2,b*32,b)+phr(m,b*64,b)+phr(m2,b*80,b),T,.55),0); out(x,'adventure',.24,1.8)
def chase():
    b=60/142; bars=32; T=b*4*bars; x=np.zeros(int(SR*T))
    for r in range(bars):
        for k,p,v in [('d',0,1),('d',.75,.6),('t',1,.7),('d',1.5,.7),('k',1.75,.6),('d',2,.9),('t',2.5,.5),('t',3,.8),('d',3.5,.6),('k',3.75,.8)]: put(x,drum(k,v),(r*4+p)*b)
        c=[45,45,46,45,48,46,43,45][r%8]
        for p in np.arange(0,4,.5): put(x,ks(N(c-(0 if p%1 else 12)),.5,.42),(r*4+p)*b)
    for i in range(8): put(x,pad([[45,52],[46,53],[45,52],[43,50]][i%4],b*17,.7,900),i*16*b)
    H=[69,70,73,74,76]; q=[];t=b*32
    for rep in range(2):
        for m,d in [(4,1.5),(3,.5),(2,2),(3,1),(2,.5),(1,.5),(0,2),(1,1),(2,1),(3,2),(2,1),(1,1),(0,2)]: q.append((t,d*b*.95,H[m])); t+=d*b
        t=b*32+b*48
    put(x,ney(q,T,.42),0); out(x,'chase',.2,1.4)
def night():
    b=1.05; T=b*48; x=np.zeros(int(SR*T))
    for i,c in enumerate([[45,52,59],[45,53,60],[43,50,57],[45,52,57]]): put(x,pad(c,b*14,.8,420),i*b*12)
    put(x,ney(phr([(4,3),(5,.5),(4,.5),(3,2),(2,4)],b*3,b)+phr([(2,1),(3,1),(4,1),(2,1),(1,1),(0,5)],b*18,b)+phr([(7,3),(6,.5),(5,.5),(4,4),(None,1),(3,1),(2,1),(1,1),(0,4)],b*29,b),T,.5),0)
    for i in range(24):
        if rs.rand()<.7: put(x,ks(N(S[[0,2,4,7,9][rs.randint(5)]]+12),2.8,.13),i*2*b+b*rs.randint(2)*.5)
    out(x,'night',.55,3.4)
def lesson():
    b=60/96; bars=16; T=b*4*bars; x=np.zeros(int(SR*T)); M=[60,62,64,65,67,69,71,72,74,76]; C=[[0,2,4],[5,0,2],[3,5,0],[4,6,1]]
    for r in range(bars):
        c=C[r%4]
        for p,j in [(0,0),(1,1),(1.5,2),(2,1),(3,2),(3.5,1)]: put(x,ks(N(M[c[j]]-(12 if p==0 else 0)),1.5,.3),(r*4+p)*b)
        for k,p,v in [('d',0,.42),('k',1,.7),('t',2,.24),('k',3,.7)]: put(x,drum(k,v),(r*4+p)*b)
        if r%8>3:
            for p,m in [(0,4),(1,5),(1.5,4),(2,2),(3,1)] if r%2 else [(0,7),(1,5),(2,4),(3,5)]: put(x,ks(N(M[m]+12),1.3,.24),(r*4+p)*b)
    for i in range(4): put(x,pad([[48,55,64],[45,52,60],[41,53,57],[43,50,59]][i],b*17,.35),i*16*b)
    out(x,'lesson',.25,1.6)
calm();adv();chase();night();lesson()
