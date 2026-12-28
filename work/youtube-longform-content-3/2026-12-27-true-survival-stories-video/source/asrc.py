import sherpa_onnx as s,glob,soundfile as sf,json
d=glob.glob('../asr/*/')[0];g=lambda p:sorted(glob.glob(d+p))[0]
r=s.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx'),decoder=g('*decoder.int8.onnx'),tokens=g('*tokens.txt'))
from scipy.signal import resample_poly
a,sr=sf.read('vo.wav',dtype='float32');q=json.load(open('vo.json'))
for i in range(int(__import__('sys').argv[1]),len(q),12):
    k=q[i:i+4];st=r.create_stream();st.accept_waveform(sr,a[int(max(0,k[0]['start']-.1)*sr):int((k[-1]['end']+.15)*sr)]);r.decode_stream(st);print(i,st.result.text)
