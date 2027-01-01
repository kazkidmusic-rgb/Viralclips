import sys,json,soundfile as sf,sherpa_onnx as so,re,difflib,glob
from scipy.signal import resample_poly
D='../asr/sherpa-onnx-whisper-base.en/';g=lambda p:glob.glob(D+p)[0]
R=so.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx'),decoder=g('*decoder.int8.onnx'),tokens=g('*tokens.txt'),num_threads=2)
y,sr=sf.read(sys.argv[1]);y=y.mean(1) if y.ndim>1 else y;y=resample_poly(y,160,sr*160//16000 if sr%16000==0 else 441 if sr==44100 else 480).astype('float32') if sr!=16000 else y.astype('float32')
J=json.load(open('vo.json'));n=lambda s:re.sub(r"[^a-z0-9 ]",'',s.lower().replace('-',' ')).split();out=[]
for i,q in enumerate(J):
    a=y[int(max(0,q['start']+3.25-.2)*16000):int((q['end']+3.25+.25)*16000)];s=R.create_stream();s.accept_waveform(16000,a);R.decode_stream(s);h=s.result.text.strip();A,B=n(q['text']),n(h);m=difflib.SequenceMatcher(None,A,B)
    out.append(dict(sentence=i,start=round(q['start']+3.25,2),end=round(q['end']+3.25,2),ratio=round(m.ratio(),3),script=q['text'],heard=h,differences=[[o,' '.join(A[a:b]),' '.join(B[c:d])] for o,a,b,c,d in m.get_opcodes() if o!='equal']))
json.dump(out,open(sys.argv[2],'w'),indent=1,ensure_ascii=False);print(len(out),sum(not o['differences'] for o in out))
for o in out:o['differences'] and print(o['sentence'],o['start'],o['differences'])
