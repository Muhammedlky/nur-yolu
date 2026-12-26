# arapca.mp3'e yalnız yeni kelimeleri ekler: python3 conv/arek.py <id>...   (kelimeler game/js/arapca.js içinde olmalı)
import sys,re,json,subprocess,difflib,numpy as np; sys.path.insert(0,'conv'); import vt
t=vt.mk(); R=vt.asr('ar'); s=open('game/js/arapca.js').read(); M=json.loads(re.search(r'ARS=(\{.*\})',s)[1]); F='game/audio/arapca.mp3'; sr0=44100
W=dict(l.split('|')[:2] for l in re.search(r'fromEntries\(`(.*?)`',s,re.S)[1].split('\n'))
base=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',F,'-ac','1','-ar','44100','-f','f32le','-']),np.float32); buf=[base]; p=len(base)
N=lambda s:re.sub('[إأآٱ]','ا',re.sub(r'[^\u0621-\u064a]','',re.sub('[\u064b-\u0652\u0670]','',s))).replace('ة','ه')
def trim(a,sr): k=np.where(np.abs(a)>.012)[0]; a=a[max(0,k[0]-sr//25):k[-1]+sr//8].copy(); m=sr//16; a[-m:]*=np.linspace(1,0,m); q=sr//80; a[:q]*=np.linspace(0,1,q); return a/np.abs(a).max()*.62
for k in sys.argv[1:]:
    if k in M: print(k,'zaten var'); continue
    x=W[k]; out=[]
    for sids,sp in(((0,3,1),.72),((7,2,8,4),.92)):
        b=None
        for sid in sids:
            a,sr=vt.gen(t,x+'.','ar',sid,sp,10); assert sr==sr0; a=trim(a,sr)
            z=R.create_stream(); z.accept_waveform(sr,np.concatenate([np.zeros(sr//3,np.float32),a,np.zeros(sr//2,np.float32)])); R.decode_stream(z); h=z.result.text; q=difflib.SequenceMatcher(None,N(x),N(h)).ratio()
            if b is None or q>b[0]+.01: b=(q,h,sid,a)
            if q>.99: break
        out.append(b)
    print(k,[(round(b[0],2),b[1],b[2]) for b in out])
    a,b=out[0][3],out[1][3]
    if out[0][0]<.9 and out[1][0]>.95: a=b
    if out[1][0]<.85 and out[0][0]>.95: b=a
    g=np.zeros(int(.45*sr0),np.float32); y=np.concatenate([a,g,b,np.zeros(int(.3*sr0),np.float32)]); M[k]=[round(p/sr0,3),round((len(a)+len(g)+len(b))/sr0+.05,3),round((len(a)+len(g)*.6)/sr0,3)]; buf.append(y); p+=len(y)
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(sr0),'-ac','1','-i','-','-ar','32000','-b:a','72k',F],input=np.concatenate(buf).astype(np.float32).tobytes(),check=True)
open('game/js/arapca.js','w').write(re.sub(r'ARS=\{.*\}',lambda _:'ARS='+json.dumps(M,separators=(',',':')),s))
