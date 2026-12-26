# Chatterbox Multilingual (MIT) ile doğal seslendirme. GitHub Actions'ta çalışır: .github/workflows/ses.yml
# python3 conv/tts4.py <dil> <paket> <ayar> <çıktı klasörü>   ayar (anlatıcı): rehber | abla | dede | agabey
# Çıktı <paket>_<dil>.mp3 ve .json; biçim conv/v4 ile aynı: {cümle:[başlangıç,süre,[[başlangıç,süre,harf]...]]}
import sys; sys.path.insert(0,'conv')
from sayi import yaz
from parca import ekle
import sys,json,re,os,time,subprocess,difflib,numpy as np,soundfile as sf,torch,librosa
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from faster_whisper import WhisperModel
lg,ch,mode,OUT=sys.argv[1:5]; li=['tr','en','ru'].index(lg); os.makedirs(OUT,exist_ok=True); torch.set_num_threads(os.cpu_count()); torch.manual_seed(7)
SET={'rehber':dict(exaggeration=.6,cfg_weight=.4,temperature=.75),'abla':dict(exaggeration=.65,cfg_weight=.35,temperature=.78),'dede':dict(exaggeration=.6,cfg_weight=.35,temperature=.72),'agabey':dict(exaggeration=.7,cfg_weight=.35,temperature=.78),'cocuk':dict(exaggeration=.7,cfg_weight=.35,temperature=.78)}[mode]
V=open('game/js/voices.js').read(); V=json.JSONDecoder().raw_decode(V[V.index('=')+1:].lstrip())[0]; L=ekle(json.load(open('conv/lines.json')))
exec('FIX='+open('conv/tts2.py').read().split('\nFIX=')[1].split('\n')[0]); SR=24000
def norm(s):
    for a,b in FIX[lg]: s=s.replace(a,b)
    return s
# örnek ses: oyundaki rehberin ve çocuğun kendi kayıtlarından ~10 sn
def ref(kid):
    if not kid and mode!='rehber': return f'conv/ref/{mode}_{lg}.mp3'
    o=f'/tmp/ref_{lg}_{int(kid)}.wav'; P=[];n=0
    for k in [f'f_s{i}' for i in range(1,18)]:
        if n>10: break
        a,_=librosa.load(f'game/audio/{k}_{lg}.mp3',sr=SR)
        for i,x in L[k].items():
            if (x['v']=='c')!=kid or n>10: continue
            q=V[f'{k}_{lg}'][i]; c=a[int(q[0]*SR):int((q[0]+q[1])*SR)]; P+=[c,np.zeros(int(.25*SR),np.float32)]; n+=len(c)/SR
    sf.write(o,np.concatenate(P),SR); return o
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu'); C={}
def voice(kid):
    if kid not in C: m.prepare_conditionals(ref(kid),exaggeration=SET['exaggeration']); C[kid]=m.conds
    m.conds=C[kid]
W=WhisperModel('small',device='cpu',compute_type='int8')
nz=lambda s:re.sub(r'[^\w ]','',s.lower().replace('â','a').replace('î','i').replace('û','u').replace('i̇','i').replace('ё','е'))
def score(a,s): h=' '.join(x.text for x in W.transcribe(librosa.resample(a,orig_sr=SR,target_sr=16000),language=lg,beam_size=1)[0]); return difflib.SequenceMatcher(None,nz(s),nz(h).strip()).ratio(),h
def trim(a):
    i=np.where(np.abs(a)>.012)[0]
    if not len(i): return a
    a=a[max(0,i[0]-int(.04*SR)):i[-1]+int(.14*SR)].copy(); n=int(.012*SR); a[:n]*=np.linspace(0,1,n); k=min(len(a),int(.08*SR)); a[-k:]*=np.linspace(1,0,k)**1.5; return a
def lvl(a):
    w=int(.05*SR); e=np.array([np.sqrt((a[i:i+w]**2).mean()) for i in range(0,max(1,len(a)-w),w)]); r=np.sqrt((e[e>e.max()*.18]**2).mean()); return a*(.11/max(r,1e-3))
buf=[];pos=0;J={};bad=[];t0=time.time();top=[]
for k,o in L[ch].items():
    s=norm(o['t'][li]); kid=o['v']=='c'; voice(kid); mg=[]
    for x in [x for x in re.split(r'(?<=[.!?])\s+',s) if x]:
        if mg and len(mg[-1])<18: mg[-1]+=' '+x
        else: mg.append(x)
    clips=[]
    for x in mg:
        best=None
        for tr in range(4):
            
            try: a=trim(m.generate(yaz(lg,x),language_id=lg,**SET).squeeze(0).numpy()); assert len(a)>SR*.15
            except (IndexError,RuntimeError,AssertionError): voice(kid); continue   # model bazen hiç ses vermez; yeniden dener
            q,h=score(a,x); q=max(q,score(a,yaz(lg,x))[0]) if re.search(r'\d',x) else q; cps=len(x)/(len(a)/SR)
            if not 6<cps<24: q-=.2   # yutulan ya da uzayan okuma
            if best is None or q>best[0]: best=(q,a,h)
            if q>.93: break
        if best is None: best=(0,np.zeros(int(SR*.4),np.float32),'')   # yama.py yerine koyar
        top.append(best[0]); clips.append(lvl(best[1]))
        if best[0]<.88: bad.append([k,round(best[0],2),x,best[2]])
    parts=[];off=[];n=0
    for x,a in zip(mg,clips): g=np.zeros(int(SR*(.5 if x[-1] in '?!' else .4)),np.float32); off.append([round(n/SR,2),round(len(a)/SR,2),len(x)]); parts+=[a,g]; n+=len(a)+len(g)
    a=np.concatenate(parts); J[k]=[round(pos/SR,2),round(len(a)/SR,2),off]; a=np.concatenate([a,np.zeros(int(SR*.25),np.float32)]); buf.append(a); pos+=len(a); print(k,round(pos/SR),'sn ses',round(time.time()-t0),'sn is',flush=True)
w=f'/tmp/{ch}_{lg}.wav'; sf.write(w,np.clip(np.concatenate(buf),-1,1),SR)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-af','highpass=f=60,acompressor=threshold=-20dB:ratio=1.8:attack=12:release=180:makeup=1.6,volume=3dB,alimiter=limit=.89','-ac','1','-ar','32000','-c:a','libmp3lame','-b:a','56k',f'{OUT}/{ch}_{lg}.mp3'],check=True)
json.dump(J,open(f'{OUT}/{ch}_{lg}.json','w')); json.dump({'ses_sn':round(pos/SR),'is_sn':round(time.time()-t0),'ortalama_dogruluk':round(float(np.mean(top)),3),'supheli':bad},open(f'{OUT}/rapor_{ch}_{lg}.json','w'),ensure_ascii=False,indent=1)
