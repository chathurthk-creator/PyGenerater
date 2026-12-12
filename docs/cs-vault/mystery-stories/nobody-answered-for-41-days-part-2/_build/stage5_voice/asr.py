import sys, subprocess, numpy as np, json
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8')
def load(f):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32)
res={}
for f in sys.argv[1:]:
    s,_=m.transcribe(load(f),beam_size=5,language='en'); res[f]=' '.join(x.text.strip() for x in s)
print(json.dumps(res,indent=0))
