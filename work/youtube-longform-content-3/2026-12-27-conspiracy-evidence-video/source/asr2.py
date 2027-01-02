import sys,json,soundfile as sf,sherpa_onnx as so,re,difflib,glob
from scipy.signal import resample_poly
D='../asr/sherpa-onnx-whisper-base.en/';g=lambda p:[x for x in glob.glob(D+p)][0]
R=so.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx'),decoder=g('*decoder.int8.onnx'),tokens=g('*tokens.txt'),num_threads=1)
y,sr=sf.read('m4.wav');y=resample_poly(y.mean(1),1,3).astype('float32');J=json.load(open('vo.json'));k=int(sys.argv[1]);n=lambda s:re.sub(r"[^a-z0-9 ]",'',s.lower().replace('-',' ')).split()
for i in range(k,len(J),4):
    q=J[i];a=y[int((q['start']+3.25-.25)*16000):int((q['end']+3.25+.3)*16000)];s=R.create_stream();s.accept_waveform(16000,a);R.decode_stream(s);h=s.result.text.strip();r=difflib.SequenceMatcher(None,n(q['text']),n(h)).ratio()
    if r<.93:print(i,round(r,2),'|',q['text'],'|',h)
