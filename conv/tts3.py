# yeni kayıt zinciri: tts3.py <dil> paket...  (çocuk sesi, doğal duraklar, yankısız temiz ses)
import sys,json,re,os,subprocess,numpy as np,soundfile as sf; sys.path.insert(0,'conv'); import vt,sherpa_onnx as so
exec(open('conv/tts2.py').read().split("D=vt.D")[0].split("only=sys.argv[2:]")[1].strip() and "FIX="+open('conv/tts2.py').read().split("\nFIX=")[1].split("\n")[0])
lg=sys.argv[1]; li=['tr','en','ru'].index(lg); L=json.load(open('conv/lines.json')); only=sys.argv[2:]
D=vt.D; ST=int(os.environ.get('ST','8')); OUT='conv/v4'
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin'),num_threads=1)))
W=vt.W; R=so.OfflineRecognizer.from_whisper(encoder=W+'small-encoder.int8.onnx',decoder=W+'small-decoder.int8.onnx',tokens=W+'small-tokens.txt',language=lg,task='transcribe',num_threads=1)
WB='voices/wb/sherpa-onnx-whisper-base/'; R0=so.OfflineRecognizer.from_whisper(encoder=WB+'base-encoder.int8.onnx',decoder=WB+'base-decoder.int8.onnx',tokens=WB+'base-tokens.txt',language=lg,task='transcribe',num_threads=1)
def chk(a,s):
    q,h=vt.score(a,SR,R0,s)
    return (max(q,.93),h) if q>.9 else vt.score(a,SR,R,s)
SR=44100; KID=int(os.environ.get('KID','1')); KP=1.1
def ff(a,af):
    p=subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-ar',str(SR),'-ac','1','-'],input=a.astype(np.float32).tobytes(),stdout=subprocess.PIPE,check=True); return np.frombuffer(p.stdout,np.float32).copy()
def trim(a):
    i=np.where(np.abs(a)>.01)[0]
    if not len(i): return a
    a=a[max(0,i[0]-int(.04*SR)):i[-1]+int(.14*SR)].copy(); n=int(.012*SR); a[:n]*=np.linspace(0,1,n); m=int(.08*SR); a[-m:]*=np.linspace(1,0,m)**1.5; return a
def lvl(a):
    w=int(.05*SR); e=np.array([np.sqrt((a[i:i+w]**2).mean()) for i in range(0,max(1,len(a)-w),w)]); r=np.sqrt((e[e>e.max()*.18]**2).mean()); return a*(.11/max(r,1e-3))
def norm(s):
    for a,b in FIX[lg]: s=s.replace(a,b)
    return s
bad=[]
for ch in only:
    f=f'{OUT}/{ch}_{lg}.json'
    if os.path.exists(f): continue
    buf=[];pos=0;m={}
    for k,o in L[ch].items():
        s=norm(o['t'][li]); kid=o['v']=='c'; sid=KID if kid else (5 if ch[:3]=='f_t' or ch=='act2' else 2) if o['v']==9 else o['v']
        mg=[]
        for x in [x for x in re.split(r'(?<=[.!?])\s+',s) if x]:
            if mg and len(mg[-1])<12: mg[-1]+=' '+x
            else: mg.append(x)
        def mk(bst=0): return [trim(vt.gen(t,x,lg,sid,speed=1.0 if kid else .93,steps=ST+bst)[0]) for x in mg]
        def jn(c): return np.concatenate([np.concatenate([a,np.zeros(int(.3*SR),np.float32)]) for a in c])
        best=None
        for tr in range(3):
            c=mk(3 if tr else 0)
            if len(s)<9: best=(1,c,''); break
            q,h=chk(jn(c),s)
            if best is None or q>best[0]: best=(q,c,h)
            if q>.925: break
        if best[0]<.9: bad.append((ch,k,round(best[0],2),s,best[2]))
        clips=[]
        for a in best[1]:
            if kid: a=trim(ff(a,f'asetrate={int(SR*KP)},aresample={SR},atempo={1/KP*1.0:.4f}'))
            clips.append(lvl(a))
        parts=[];off=[];n=0
        for x,a in zip(mg,clips):
            g=np.zeros(int(SR*(.52 if x[-1] in '?!' else .4)),np.float32); off.append([round(n/SR,2),round(len(a)/SR,2),len(x)]); parts+=[a,g]; n+=len(a)+len(g)
        a=np.concatenate(parts); m[k]=[round(pos/SR,2),round(len(a)/SR,2),off]; a=np.concatenate([a,np.zeros(int(SR*.25),np.float32)]); buf.append(a); pos+=len(a)
    w=f'/tmp/{ch}_{lg}.wav'; sf.write(w,np.clip(np.concatenate(buf),-1,1),SR)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-af','afftdn=nr=7:nf=-52,highpass=f=65,equalizer=f=190:t=q:w=1:g=1.6,equalizer=f=480:t=q:w=1.1:g=-1.6,equalizer=f=3000:t=q:w=1.2:g=1.4,treble=g=1.8:f=9500,deesser=i=0.22,acompressor=threshold=-20dB:ratio=2:attack=12:release=180:makeup=1.6,volume=3dB,alimiter=limit=.89','-ac','1','-ar','44100','-c:a','libmp3lame','-b:a','72k','-compression_level','0',f'{OUT}/{ch}_{lg}.mp3'],check=True); os.remove(w)
    json.dump(m,open(f,'w')); json.dump(bad,open(f'{OUT}/bad_{lg}_{only[0]}.json','w'),ensure_ascii=False,indent=0); print(ch,lg,round(pos/SR),'s',flush=True)
print('DONE',lg,len(bad),flush=True)
