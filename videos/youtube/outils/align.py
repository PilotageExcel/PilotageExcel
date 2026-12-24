"""python align.py module out_prefix a1.mp3 a2.mp3 ... -> <out>.wav + <out>.json (par segment: debut, fin, [[index_caractere, temps],...])"""
import sys,re,json,subprocess,importlib,difflib,unicodedata,numpy as np,soundfile as sf
from num2words import num2words
def nz(w):
    w=unicodedata.normalize('NFD',w.lower());return re.sub(r'[^a-z0-9]','',''.join(c for c in w if unicodedata.category(c)!='Mn'))
def toks(x):
    "liste (index car, mot normalise)"
    r=[]
    for m in re.finditer(r"\d{1,3}(?: \d{3})+|\d+|[^\W\d_]+",x):
        w=m[0]
        if w[0].isdigit():r+=[(m.start(),nz(q)) for q in re.split(r'[ -]',num2words(int(w.replace(' ','')),lang='fr'))]
        elif w in('TVA','TTC'):r+=[(m.start(),nz(w))]
        else:r.append((m.start(),nz(w)))
    return r
def run(S,out,files):
    wavs=[];W=[];off=0;SR=44100
    import sherpa_onnx as so
    if not hasattr(run,'M'):
        d='/home/claude/asr/sherpa-onnx-whisper-small/small';run.M=so.OfflineRecognizer.from_whisper(encoder=d+'-encoder.int8.onnx',decoder=d+'-decoder.int8.onnx',tokens=d+'-tokens.txt',language='fr',task='transcribe',num_threads=2)
    M=run.M
    for f in files:
        y=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
        h=int(.02*SR);e=np.sqrt(np.convolve(y**2,np.ones(h)/h,'same')[::h]);th=max(.006,e.max()*.035);on=e>th
        segs=[];st=None;q0=0
        for k,o in enumerate(on):
            if o:
                if st is None:st=k
                q0=k
            elif st is not None and k-q0>=11:
                if q0-st>4:segs.append((st*.02,q0*.02+.02))
                st=None
        if st is not None:segs.append((st*.02,q0*.02+.02))
        mg=[]
        for a,b in segs:
            if mg and b-mg[-1][0]<2.2:mg[-1]=(mg[-1][0],b)
            else:mg.append((a,b))
        y16=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
        for a,b in mg:
            st_=M.create_stream();st_.accept_waveform(16000,np.concatenate([np.zeros(3200,np.float32),y16[int(max(0,a-.05)*16000):int((b+.1)*16000)],np.zeros(8000,np.float32)]));M.decode_stream(st_);tx=st_.result.text
            tt=toks(re.sub(r'(\d)[ \u202f\xa0.](\d{3})',r'\1 \2',tx.replace('€',' euros').replace('T.V.A.','TVA').replace('T.T.C.','TTC')));L=sum(len(q)+1 for _,q in tt) or 1;p=0
            for _,q in tt:W.append((q,off+a+(b-a)*p/L));p+=len(q)+1
        wavs+=[y,np.zeros(int(.35*SR),np.float32)];off+=len(y)/SR+.35
    sf.write(out+'.wav',np.concatenate(wavs),SR)
    T=[(i,a,q) for i,x in enumerate(S) for a,q in toks(x[0])]
    sm=difflib.SequenceMatcher(None,[q for _,_,q in T],[w[0] for w in W],autojunk=False);tm=[None]*len(T)
    for a,b,n in sm.get_matching_blocks():
        for k in range(n):tm[a+k]=W[b+k][1]
    print(out,'mots',len(T),'alignes',sum(t is not None for t in tm))
    miss=[(T[i][2]) for i in range(len(T)) if tm[i] is None];print('ecarts',miss[:60])
    kn=[i for i in range(len(T)) if tm[i] is not None]
    tm=[float(np.interp(i,kn,[tm[j] for j in kn])) if tm[i] is None else float(tm[i]) for i in range(len(T))]
    R=[]
    for s in range(len(S)):R.append([[a,round(tm[i],3)] for i,(q,a,_) in enumerate(T) if q==s])
    json.dump(dict(total=off,seg=R),open(out+'.json','w'));return R,off
if __name__=='__main__':run(importlib.import_module(sys.argv[1]).S,sys.argv[2],sys.argv[3:])
