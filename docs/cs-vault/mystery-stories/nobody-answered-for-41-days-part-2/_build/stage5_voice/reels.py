# Build comparison reels: same approved lines, same order, dry voice, only level-matched (-18 LUFS), 1.2 s gaps.
import sys, subprocess, numpy as np, soundfile as sf, os
sys.path.insert(0,'/tmp/claude-0/s/422331066858/scratchpad'); from lines import *
A='/tmp/claude-0/s/422331066858/scratchpad/aud2/'
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
def load(f):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.float32).copy(); i=np.where(np.abs(a)>0.004)[0]; return a[max(0,i[0]-960):i[-1]+2400]
def reel(files,name):
    parts=[np.zeros(24000,np.float32)]
    for f in files: parts+=[load(f),np.zeros(57600,np.float32)]
    a=np.concatenate(parts); tmp=OUT+'/_t.wav'; sf.write(tmp,a,48000)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',tmp,'-af','highpass=f=60,loudnorm=I=-18:TP=-2:LRA=11','-ar','48000','-c:a','aac','-b:a','192k',f'{OUT}/{name}.m4a'],check=True); os.remove(tmp)
for role,L,key in [('Narrator',NARRATOR,'narrator'),('HALO',HALO,'halo'),('Ira',IRA,'ira')]:
    ids=[s for s,_,_ in L]
    for eng,lab in [('kokoro1','1_Kokoro_current'),('kokoro2','2_Kokoro_improved'),('std','3_Chatterbox'),('turbo','4_ChatterboxTurbo')]:
        fs=[f'{A}{eng}_{key}_{i}.wav' for i in ids]
        if all(os.path.exists(f) for f in fs): reel(fs,f'{role}_{lab}')
ids=[s for s,_,_ in MEERA]
for eng,v,lab in [('kokoro2','af_bella','1_Kokoro_improved_af_bella'),('kokoro2','af_sarah','2_Kokoro_improved_af_sarah'),('kokoro2','hf_alpha','3_Kokoro_improved_hf_alpha'),('kokoro2','blend_hfalpha_afheart','4_Kokoro_improved_blend'),
                  ('std','af_bella','5_Chatterbox_af_bella'),('std','af_sarah','6_Chatterbox_af_sarah'),('std','hf_alpha','7_Chatterbox_hf_alpha'),
                  ('turbo','af_bella','8_Turbo_af_bella'),('turbo','af_sarah','9_Turbo_af_sarah'),('turbo','hf_alpha','10_Turbo_hf_alpha')]:
    fs=[f'{A}{eng}_meera-{v}_{i}.wav' for i in ids]
    if all(os.path.exists(f) for f in fs): reel(fs,f'Meera_{lab}')
print(sorted(os.listdir(OUT)))
