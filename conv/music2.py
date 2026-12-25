# Gerçek çalgı kayıtlarından (VSCO 2 CE, CC0) özgün müzik
import numpy as np,soundfile as sf,glob,re,os,subprocess,sys
from scipy.signal import resample_poly,fftconvolve
SR=44100; V=os.environ.get('VSCO','dl/vsco/'); rs=np.random.RandomState(4)
NM={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def mid(n): m=re.match(r'([A-G])(#|b)?(-?\d)',n); return 12*(int(m[3])+1)+NM[m[1]]+(1 if m[2]=='#' else -1 if m[2]=='b' else 0)
def rd(f):
    a,sr=sf.read(f,dtype='float32',always_2d=True)
    if a.shape[1]==1: a=np.repeat(a,2,1)
    if sr!=SR: a=resample_poly(a,SR,sr,axis=0).astype(np.float32)
    i=np.where(np.abs(a).max(1)>np.abs(a).max()*.02)[0][0]; return a[max(0,i-300):,:2]
def f0(a,g,os=(-12,0,12)):
    x=a[int(.3*SR):int(.3*SR)+8192].mean(1); 
    if len(x)<8192: return g
    x=x*np.hanning(8192); X=np.abs(np.fft.rfft(x,1<<17)); fr=np.fft.rfftfreq(1<<17,1/SR); b=[]
    for o in os:
        t=440*2**((g+o-69)/12); s=0
        for h in (1,2,3): q=(fr>t*h*.97)&(fr<t*h*1.03); s+=X[q].max()/h
        q=(fr>t*.97)&(fr<t*1.03); b.append((s+X[q].max(),g+o+12*np.log2(fr[q][X[q].argmax()]/t)))
    return max(b)[1]
class I:
    def __init__(s,pat,re_,loop=0,oc=12):
        s.d={}; s.loop=loop; s.oc=oc
        for f in sorted(glob.glob(V+pat)):
            m=re.search(re_,os.path.basename(f))
            if m: k=mid(m[1]); s.d.setdefault(k,[]).append(f)
        s.c={}
    def n(s,m,d,v=1,rel=.5,att=.01):
        k=min(s.d,key=lambda q:abs(q+s.oc-m)); f=s.d[k][rs.randint(len(s.d[k]))]
        if f not in s.c: a=rd(f); s.c[f]=(a,f0(a,k,(s.oc,)))
        a,p=s.c[f]; r=2**((m-p)/12)
        while r>1.7: r/=2
        while r<.59: r*=2
        N=int((d+rel)*SR); need=int(N*r)+2
        if len(a)<need and s.loop:
            A=int(len(a)*.3);B=int(len(a)*.8);seg=a[A:B];x=int(.25*SR);x=min(x,len(seg)//3);out=a[:B].copy()
            w=np.linspace(0,1,x)[:,None]
            while len(out)<need: t=seg.copy(); out[-x:]=out[-x:]*np.sqrt(1-w)+t[:x]*np.sqrt(w); out=np.concatenate([out,t[x:]])
            a=out
        i=np.arange(min(N,int((len(a)-2)/r)))*r; j=i.astype(int); fr=(i-j)[:,None]; y=a[j]*(1-fr)+a[j+1]*fr
        y/=max(.02,np.abs(y[:SR*2]).max()); L=len(y); e=np.ones(L); q=min(L,int(att*SR)); e[:q]=np.linspace(0,1,q)**.7; q=min(L,int(rel*SR)); e[-q:]*=np.linspace(1,0,q)**1.6; return (y*e[:,None]*v).astype(np.float32)
harp=I('Strings/Harp/*.wav',r'_([A-G]#?\d)_',0,0); fl=I('Woodwinds/Flute/susvib/*.wav',r'_([A-G]#?\d)_',1); ob=I('Woodwinds/Oboe/Vib/*.wav',r'_([A-G]#?\d)_',1)
vn=I('Strings/Violin Section/susVib/*.wav',r'_([A-G]#?\d)_',1); va=I('Strings/Viola Section/susvib/*.wav',r'_([A-G]#?\d)_',1); vc=I('Strings/Cello Section/susvib/*.wav',r'_([A-G]#?\d)_',1); pz=I('Strings/Cello Section/pizzT/*.wav',r'_([A-G]#?\d)_'); sv=I('Strings/Solo Violin/Arco Vib/*.wav',r'_([A-G]#?\d)_',1)
for n in 'harp fl ob vn va vc pz sv'.split(): assert globals()[n].d,n
P={k:[rd(f) for f in glob.glob(V+'Percussion/'+g)] for k,g in {'d':'Tumba-HitN_v2*','D':'BDrumNewhit_v3*','t':'Quinto-HitN_v1*','k':'Quinto-Tap1*','j':'Tamb1-Shake*','J':'Tamb1-Hit_v1*','C':'susCymb1-cresc-Median*','T':'Triangle6-Hit_v1*','B':'BellTree_Stroke1*'}.items()}
for k in P: P[k]=[a/np.abs(a).max() for a in P[k]]
def dr(k,v): a=P[k][rs.randint(len(P[k]))]; return a*v*(.88+.24*rs.rand())
class M:
    def __init__(s,T): s.L=int(T*SR); s.b=np.zeros((s.L,2),np.float32); s.w=np.zeros((s.L,2),np.float32)
    def put(s,x,t,wet=.4,pan=0):
        g=np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.3; x=x*g; i=int(t*SR); j=(np.arange(len(x))+i)%s.L; np.add.at(s.b,j,x*(1-wet*.35)); np.add.at(s.w,j,x*wet)
    def out(s,n,t60=2.8,mix=.9):
        N=int(t60*1.2*SR); k=np.arange(N)/SR; ir=rs.randn(N,2)*np.exp(-6.9*k/t60)[:,None]; ir[:int(.018*SR)]=0
        F=np.fft.rfftfreq(N,1/SR); 
        for c in (0,1): ir[:,c]=np.fft.irfft(np.fft.rfft(ir[:,c])*(1/(1+(F/4200)**2))*(F/(F+160)),N)
        ir/=np.sqrt((ir**2).sum(0)); y=s.b.copy()
        for c in (0,1): z=fftconvolve(s.w[:,c],ir[:,c]); z2=z[:s.L].copy(); z2[:len(z)-s.L]+=z[s.L:]; y[:,c]+=z2*mix
        y/=np.percentile(np.abs(y),99.9)/.8; y=np.tanh(y*.95); sf.write(f'/tmp/{n}.wav',y,SR)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'/tmp/{n}.wav','-af','equalizer=f=300:t=q:w=1:g=-1.5,loudnorm=I=-18:TP=-2:LRA=11,aresample=44100','-c:a','libmp3lame','-b:a','112k',f'game/audio/m_{n}.mp3'],check=True); print(n,round(s.L/SR),os.path.getsize(f'game/audio/m_{n}.mp3')//1024,flush=True)
# hüseynî dizisi (la): 0=A
H=[57,59,60,62,64,66,67]; HM=[57,58,61,62,64,65,68]   # ikinci: hicaz
def dg(k,sc=H): return sc[k%7]+12*(k//7)
def pad(m,t,d,ch,v=.5,sc=H):
    for i,k in enumerate(ch):
        x=dg(k,sc); ins=vc if x<55 else va if x<64 else vn
        m.put(ins.n(x,d,v*(1 if i else .9),rel=1.6,att=1.1),t,.55,[-.35,.3,-.15,.45][i%4])
def mel(m,ins,t,b,seq,v=.5,sc=H,up=0,pan=.1,wet=.5,hum=.02):
    for k,d in seq:
        if k is not None: m.put(ins.n(dg(k,sc)+up,d*b*.94,v*(.9+.2*rs.rand()),rel=.32,att=.05),t+rs.randn()*hum%m.L,wet,pan)
        t+=d*b
    return t
def arp(m,t,b,ks,v=.4,sc=H,st=.5,up=0):
    for i,k in enumerate(ks):
        if k is not None: m.put(harp.n(dg(k,sc)+up,2.6,v*(1 if i==0 else .7+.2*rs.rand()),rel=.9),max(0,t+i*st*b+rs.randn()*.008),.45,-.3+.6*(i%3)/2)
A1=[(4,2),(3,1),(4,1),(2,3),(3,1),(2,1),(1,1),(0,4),(None,2)]; A2=[(0,1),(2,1),(4,2),(5,1),(4,1),(3,1),(2,1),(1,2),(2,1),(1,1),(0,4)]; A3=[(7,3),(6,1),(5,2),(4,2),(5,1),(4,1),(3,1),(2,1),(1,2),(0,2)]
CH=[[-7,0,2,4],[-8,-1,3,4],[-5,2,4,6],[-7,0,2,4],[-4,-2,0,3],[-3,-1,2,4],[-8,-1,1,3],[-7,0,2,4]]
def calm():
    b=.8;m=M(b*8*12)
    for r in range(12): c=CH[r%8]; pad(m,r*8*b,8*b,c[:3],.34); arp(m,r*8*b,b,[c[0],c[1]+7,c[2]+7,c[3]+7,c[2]+7,c[1]+7,c[2]+7,None]+[c[0]+7,c[2]+7,c[3]+7,c[1]+14,None,c[2]+7,None,None],.4)
    mel(m,fl,8*b*2,b,A1,.5,up=12);mel(m,fl,8*b*4,b,A2,.5,up=12);mel(m,ob,8*b*7,b,A3,.36,up=12,pan=-.2);mel(m,fl,8*b*9,b,A2,.46,up=12);m.out('calm')
def night():
    b=1.0;m=M(b*8*10)
    for r in range(10): c=[[-7,0,4],[-3,2,4],[-8,-1,3],[-7,0,2]][r%4]; pad(m,r*8*b,8*b,c,.36); arp(m,r*8*b+2*b,b,[c[0]+14,c[1]+7,c[2]+14,None,c[1]+14],.3,st=1); m.put(dr('T',.05),(r*8+5)*b,.7,.5)
    mel(m,fl,8*b*2,b,[(4,3),(5,.5),(4,.5),(3,2),(2,4)],.42,up=0);mel(m,vc,8*b*5,b,A1,.34,up=-12);mel(m,fl,8*b*7,b,A3,.4,up=0);m.out('night',3.8,1.1)
def adventure():
    b=60/100;m=M(b*4*28)
    for r in range(28):
        c=CH[(r//2)%8]
        if r%2==0: pad(m,r*4*b,8*b,c[:3],.3)
        for p,k,v in [(0,'d',.6),(1,'t',.3),(1.5,'k',.3),(2,'d',.42),(2.5,'d',.32),(3,'t',.36),(3.5,'k',.28)]: m.put(dr(k,v),(r*4+p)*b,.25,-.1 if k=='d' else .25)
        for p in (.5,1.5,2.5,3.5): m.put(dr('j',.07),(r*4+p)*b,.2,.4)
        for p,k in enumerate([c[0],c[1],c[2],c[1],c[0]+7,c[2],c[3],c[2]]): m.put(pz.n(dg(k),.5,.34),(r*4+p*.5)*b,.3,-.25)
        if r%4==3: arp(m,r*4*b,b,[c[0]+7,c[1]+7,c[2]+7,c[3]+7,c[0]+14,c[1]+14,c[2]+14,c[3]+14],.3)
        if r%8==7: m.put(dr('C',.12),(r*4+0)*b,.5)
    q=[(4,1),(4,.5),(5,.5),(4,1),(2,1),(3,1),(2,.5),(1,.5),(2,2),(4,1),(4,.5),(5,.5),(6,1),(5,1),(4,1.5),(3,.5),(4,2)];q2=[(7,1.5),(6,.5),(5,1),(4,1),(5,1),(4,.5),(3,.5),(2,2),(1,1),(2,.5),(3,.5),(2,1),(1,1),(0,4)]
    mel(m,fl,16*b,b,q+q2,.46,up=12);mel(m,vn,48*b,b,q+q2,.42,up=12,pan=-.2);mel(m,ob,80*b,b,q+q2,.34,up=12);m.out('adventure',1.9,.6)
def chase():
    b=60/132;m=M(b*4*32);sc=HM
    for r in range(32):
        k0=[0,0,1,0,3,1,-1,0][r%8]
        for p,k,v in [(0,'D',.6),(.75,'d',.42),(1,'t',.45),(1.5,'d',.42),(2,'D',.5),(2.5,'t',.32),(3,'t',.45),(3.5,'d',.42),(3.75,'k',.4)]: m.put(dr(k,v),(r*4+p)*b,.25)
        for p in range(8): m.put(vc.n(dg(k0-7,sc)+(12 if p in(3,6) else 0),b*.32,.36,rel=.12,att=.015),(r*4+p*.5)*b,.25,-.3)
        if r%4==0: pad(m,r*4*b,16*b,[k0,k0+4,k0+7],.24,sc)
        if r%8==6: m.put(dr('C',.16),(r*4)*b,.4)
    for s in (8,20): mel(m,vn,s*4*b,b,[(4,1.5),(3,.5),(2,2),(3,1),(2,.5),(1,.5),(0,2),(1,1),(2,1),(3,2),(5,1.5),(4,.5),(3,1),(2,1),(1,2),(0,4)],.4,sc,12)
    m.out('chase',1.6,.5)
def lesson():
    b=60/92;m=M(b*4*24);MJ=[60,62,64,65,67,69,71];C=[[0,2,4],[-2,0,2],[3,5,7],[4,6,8]]
    for r in range(24):
        c=C[r%4]; arp(m,r*4*b,b,[c[0],c[1]+7,c[2],c[1]+7,c[2]+7,c[1]+7,c[2],None],.34,MJ)
        if r%2==0: pad(m,r*4*b,8*b,[c[0]-7,c[2]-7],.18,MJ)
        for p,k,v in [(0,'d',.2),(1.5,'k',.2),(2,'t',.14),(3,'j',.06)]: m.put(dr(k,v),(r*4+p)*b,.2)
    q=[(4,1),(5,1),(4,.5),(3,.5),(2,1),(2,1),(3,1),(4,2),(3,1),(2,1),(1,1),(3,1),(2,3),(None,1)]
    for s,i in ((4,fl),(10,ob),(16,fl)): mel(m,i,s*4*b,b,q,.36,MJ,12)
    m.out('lesson',1.8,.5)
def wonder():
    b=.75;m=M(b*8*12);MJ=[57,59,61,62,64,66,68]
    for r in range(12):
        c=[[-7,0,2,4],[-4,-2,0,3],[-3,-1,1,4],[-7,0,2,6]][r%4]; pad(m,r*8*b,8*b,c,.36,MJ); arp(m,r*8*b,b,[c[0]+7,c[1]+7,c[2]+7,c[3]+7,c[1]+14,c[2]+14,c[3]+14,c[2]+14,c[1]+14,c[3]+7,c[2]+7,c[1]+7],.34,MJ)
        if r%4==0: m.put(dr('B',.07),r*8*b,.8,.4)
    mel(m,vn,8*b*4,b,[(4,4),(6,2),(7,2),(5,4),(4,4),(2,4),(3,2),(4,2),(4,8)],.4,MJ,12);mel(m,fl,8*b*8,b,[(7,3),(6,1),(4,4),(5,3),(4,1),(2,4),(3,2),(2,2),(1,4),(0,8)],.4,MJ,12);m.out('wonder',3.4,1)
def sorrow():
    b=1.05;m=M(b*8*9)
    for r in range(9): c=[[-7,0,2],[-4,-2,0],[-8,-1,3],[-3,-1,1]][r%4]; pad(m,r*8*b,8*b,c,.36,HM if r%4==3 else H); arp(m,r*8*b+b,b,[c[0]+7,None,c[2]+7,None,c[1]+7],.24,st=1)
    mel(m,sv,8*b,b,A1,.34,up=12);mel(m,vc,8*b*3,b,A2,.36,up=0,pan=-.3);mel(m,ob,8*b*5,b,A3,.3,up=0);m.out('sorrow',3.4,1)
def epic():
    b=60/84;m=M(b*4*24)
    for r in range(24):
        c=CH[(r//2)%8]
        if r%2==0:
            pad(m,r*4*b,8*b,c,.42)
        for p,k,v in [(0,'D',.7),(1.5,'d',.4),(2,'D',.5),(3,'d',.4),(3.5,'d',.36)]: m.put(dr(k,v),(r*4+p)*b,.35)
        if r%4==3: m.put(dr('C',.15),(r*4)*b,.5)
    q=[(0,2),(2,1),(4,1),(4,3),(3,1),(5,2),(4,1),(3,1),(2,4),(4,2),(5,1),(6,1),(7,3),(6,1),(5,1),(4,1),(3,1),(1,1),(0,4)]
    mel(m,vn,16*b,b,q,.5,up=12);mel(m,vc,16*b,b,q,.36,up=0,pan=-.3);mel(m,vn,56*b,b,q,.5,up=12);mel(m,fl,56*b,b,q,.3,up=24);m.out('epic',2.6,.8)
for f in (sys.argv[1:] or 'calm night adventure chase lesson wonder sorrow epic'.split()): globals()[f]()
