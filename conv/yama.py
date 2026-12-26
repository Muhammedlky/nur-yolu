# Chatterbox kayıtlarındaki hatalı parçaları (kısa cevap, rakam, düşük doğruluk) aynı anlatıcının temiz sesiyle değiştirir.
# python3 conv/yama.py <dil> <ayar>/<paket> ...   conv/ses/<ayar>/<paket>_<dil>.mp3 → conv/v4/   (kayıt yoksa atlar)
import sys,json,re,os,subprocess,difflib,numpy as np; sys.path.insert(0,'conv'); import vt,sherpa_onnx as so
from sayi import yaz
from parca import ekle
lg=sys.argv[1]; li=['tr','en','ru'].index(lg); L=ekle(json.load(open('conv/lines.json'))); SR=32000; SID={'abla':0,'dede':9,'agabey':7,'rehber':2}
exec('FIX='+open('conv/tts2.py').read().split('\nFIX=')[1].split('\n')[0])
def norm(s):
    for a,b in FIX[lg]: s=s.replace(a,b)
    return s
D=vt.D; t=vt.mk(); R=vt.asr(lg)
def dec(f): return np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32)
def rms(a):
    w=int(.05*SR); e=np.array([np.sqrt((a[i:i+w]**2).mean()) for i in range(0,max(1,len(a)-w),w)]); return np.sqrt((e[e>e.max()*.18]**2).mean()) if len(e) and e.max()>0 else 1e-3
def ff(a,af,o=SR,i=44100):
    return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(i),'-ac','1','-i','-','-af',af,'-f','f32le','-ar',str(o),'-ac','1','-'],input=a.astype(np.float32).tobytes(),stdout=subprocess.PIPE,check=True).stdout,np.float32)
def trim(a):
    i=np.where(np.abs(a)>.01)[0]; a=a[max(0,i[0]-int(.04*SR)):i[-1]+int(.14*SR)].copy(); n=int(.012*SR); a[:n]*=np.linspace(0,1,n); k=int(.08*SR); a[-k:]*=np.linspace(1,0,k)**1.5; return a
nz=lambda s:re.sub(r'[^\w]+',' ',s.lower().replace('ё','е')).strip()
def oku(x,sid,kid):
    best=None
    for tr in range(4):
        a=vt.gen(t,yaz(lg,x),lg,sid,speed=1.0 if kid else .93,steps=8+3*tr)[0]; a=trim(ff(a,'highpass=f=65,'+(f'asetrate={int(44100*1.1)},aresample=44100,atempo={1/1.1:.4f},' if kid else '')+'treble=g=1.8:f=9500,acompressor=threshold=-20dB:ratio=1.8:attack=12:release=180:makeup=1.6'))
        s=np.concatenate([np.zeros(int(.3*SR),np.float32),a,np.zeros(int(.4*SR),np.float32)]); h=vt.score(s,SR,R,x)[1]; q=max(difflib.SequenceMatcher(None,nz(z),nz(h)).ratio() for z in(x,yaz(lg,x)))
        if best is None or q>best[0]: best=(q,a,h)
        if q>.93: break
    return best
for it in sys.argv[2:]:
    ay,ch=it.split('/'); b=f'conv/ses/{ay}/{ch}_{lg}'
    if not os.path.exists(b+'.mp3'): print('YOK',it,lg); continue
    J=json.load(open(b+'.json')); A=dec(b+'.mp3'); rp=json.load(open(f'conv/ses/{ay}/rapor_{ch}_{lg}.json')); kotu={}
    for k,q,x,h in rp['supheli']:
        e=max(difflib.SequenceMatcher(None,nz(z),nz(h)).ratio() for z in(x,yaz(lg,x)))
        if e<.82: kotu[(k,x)]=e
    N={};buf=[];pos=0;say=0;dus=[];ref=np.median([rms(A[int((v[0]+o[0])*SR):int((v[0]+o[0]+o[1])*SR)]) for v in list(J.values())[:40] for o in v[2]])
    for k,v in J.items():
        o=L[ch].get(k) or L[{'qx':'quiz','wx':'words'}[ch]][k]; s=norm(o['t'][li]); kid=o['v']=='c'; mg=[]
        for x in [x for x in re.split(r'(?<=[.!?])\s+',s) if x]:
            if mg and len(mg[-1])<18: mg[-1]+=' '+x
            else: mg.append(x)
        assert len(mg)==len(v[2]),(ch,k); parts=[];off=[];n=0
        for x,(st,du,_) in zip(mg,v[2]):
            a=A[int((v[0]+st)*SR):int((v[0]+st+du)*SR)]
            if re.search(r'\d',x) or (len(x)<20 and ch[:2] in('qu','qx','wx','wo','st')) or (k,x) in kotu:
                q,c,h=oku(x,1 if kid else SID[ay],kid)
                if (k,x) in kotu and q<kotu[(k,x)]+.05: c=None   # düzelmediyse anlatıcının kendi kaydı kalır
                if c is not None: a=np.clip(c*(ref/max(rms(c),1e-3)),-.95,.95); say+=1
                if q<.8: dus.append([k,round(q,2),x,h.strip()[:60]])
            g=np.zeros(int(SR*(.5 if x[-1] in '?!' else .4)),np.float32); off.append([round(n/SR,2),round(len(a)/SR,2),len(x)]); parts+=[a,g]; n+=len(a)+len(g)
        a=np.concatenate(parts); N[k]=[round(pos/SR,2),round(len(a)/SR,2),off]; a=np.concatenate([a,np.zeros(int(SR*.25),np.float32)]); buf.append(a); pos+=len(a)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','56k',f'conv/v4/{ch}_{lg}.mp3'],input=np.concatenate(buf).astype(np.float32).tobytes(),check=True); json.dump(N,open(f'conv/v4/{ch}_{lg}.json','w'))
    print(it,lg,'değişen',say,'/',sum(len(v[2]) for v in J.values()),'düşük',dus,flush=True)
