import sys,json,re,os,subprocess,numpy as np,soundfile as sf; sys.path.insert(0,'conv'); import vt,sherpa_onnx as so
lg=sys.argv[1]; li=['tr','en','ru'].index(lg); L=json.load(open('conv/lines.json')); only=sys.argv[2:] 
FIX={'tr':[('â','a'),('î','i'),('û','u'),("Kur'an","Kuran"),('İbn ','İbni '),('Sübhanallah','Subhanallah'),('sübhanallah','subhanallah'),('...','.')],'en':[("Qur'an",'Quran'),('Şırnak','Shirnak'),('Türkiye','Turkey'),('Söğüt','Soghut'),('İznik','Iznik'),('Süleyman','Suleiman'),('Çelebi','Chelebi'),('ü','u'),('ç','ch'),('ğ','g'),('...','.')],'ru':[('...','.'),('«',''),('»','')]}
D=vt.D; ST=int(os.environ.get("ST","12")); OUT=os.environ.get("VO","conv/v")
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin'),num_threads=1)))
W=vt.W; R=so.OfflineRecognizer.from_whisper(encoder=W+'small-encoder.int8.onnx',decoder=W+'small-decoder.int8.onnx',tokens=W+'small-tokens.txt',language=lg,task='transcribe',num_threads=1)
def trim(a,sr):
    i=np.where(np.abs(a)>.012)[0]; return a[max(0,i[0]-int(.03*sr)):i[-1]+int(.09*sr)] if len(i) else a
os.makedirs(OUT,exist_ok=True); bad=[]
for ch in (only or L):
    f=f'{OUT}/{ch}_{lg}.json'
    if os.path.exists(f): continue
    buf=[];pos=0;m={};SR=44100
    for k,o in L[ch].items():
        s=o['t'][li]
        for a,b in FIX[lg]: s=s.replace(a,b)
        parts=[];off=[];n=0
        sens=[x for x in re.split(r'(?<=[.!?:])\s+',s) if x]
        # çok kısa cümleleri birleştir
        mg=[]
        for x in sens:
            if mg and (len(mg[-1])<14): mg[-1]+=' '+x
            else: mg.append(x)
        def one(x):
            a,sr=vt.gen(t,x,lg,o['v'],speed=.97 if o['v']==9 else .98,steps=ST); globals()['SR']=sr; return trim(a,sr)
        clips=[one(x) for x in mg]
        def join(c): return np.concatenate([np.concatenate([a,np.zeros(int(SR*.24),np.float32)]) for a in c])
        if len(s)>18:
            q,h=vt.score(join(clips),SR,R,s)
            if q<.93:
                b=(q,clips)
                for tr in range(2):
                    c2=[one(x) for x in mg]; q2,h2=vt.score(join(c2),SR,R,s)
                    if q2>b[0]: b=(q2,c2); h=h2
                    if q2>.93: break
                clips=b[1]; q=b[0]
            if q<.88: bad.append((ch,k,round(q,2),s,h))
        for x,a in zip(mg,clips):
            a=a*(.82/max(.05,np.abs(a).max())); off.append([round(n/SR,2),round(len(a)/SR,2),len(x)]); gap=np.zeros(int(SR*.24),np.float32); parts+=[a,gap]; n+=len(a)+len(gap)
        a=np.concatenate(parts); m[k]=[round(pos/SR,2),round(len(a)/SR,2),off]; a=np.concatenate([a,np.zeros(int(SR*.3),np.float32)]); buf.append(a); pos+=len(a)
    w=f'/tmp/{ch}_{lg}.wav'; sf.write(w,np.concatenate(buf),SR); 
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-af','highpass=f=55,equalizer=f=160:t=q:w=1:g=2,equalizer=f=420:t=q:w=1:g=-1.5,equalizer=f=3400:t=q:w=1.4:g=1.2,treble=g=2:f=9000,deesser=i=0.25,acompressor=threshold=-22dB:ratio=2.4:attack=8:release=140:makeup=2.2,aecho=0.9:0.25:23|41:0.07|0.05,loudnorm=I=-17:TP=-1.5:LRA=9,alimiter=limit=.9','-ac','1','-ar','44100','-b:a','64k',f'{OUT}/{ch}_{lg}.mp3'],check=True); os.remove(w)
    json.dump(m,open(f,'w')); print(ch,lg,round(pos/SR),'s',flush=True)
json.dump(bad,open(f'{OUT}/bad_{lg}.json','w'),ensure_ascii=False,indent=0); print('DONE',lg,len(bad),flush=True)
