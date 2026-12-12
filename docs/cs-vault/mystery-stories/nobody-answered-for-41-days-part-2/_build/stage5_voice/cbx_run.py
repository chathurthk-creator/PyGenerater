import sys, torch, torchaudio as ta, time
sys.path.insert(0,'/tmp/claude-0/s/422331066858/scratchpad'); from lines import *
from chatterbox.tts import ChatterboxTTS
from chatterbox.tts_turbo import ChatterboxTurboTTS
torch.set_num_threads(4)
R='/tmp/claude-0/s/422331066858/scratchpad/refs/'; O='/tmp/claude-0/s/422331066858/scratchpad/aud2/'
which=sys.argv[1]
M=ChatterboxTTS.from_pretrained('cpu') if which=='std' else ChatterboxTurboTTS.from_pretrained('cpu')
jobs=[('narrator',NARRATOR,'ref_narrator.wav'),('halo',HALO,'ref_halo.wav'),('ira',IRA,'ref_ira.wav')]
jobs+=[(f'meera-{v}',MEERA,f'ref_meera_{v}.wav') for v in ['hf_alpha','af_sarah','af_bella']]
for role,L,ref in jobs:
    for sid,kind,segs in L:
        text=' '.join(t for t,_,_ in segs).replace('HALO','Halo')
        torch.manual_seed(7); t0=time.time()
        if which=='std':
            emo = kind in ('emotional','line 1 (P26)','line 2 (P27)','ending')
            w=M.generate(text,audio_prompt_path=R+ref,exaggeration=0.6 if emo else 0.45,cfg_weight=0.35 if emo else 0.45,temperature=0.75)
        else:
            w=M.generate(text,audio_prompt_path=R+ref,temperature=0.75,norm_loudness=False)
        ta.save(f'{O}{which}_{role}_{sid}.wav',w,M.sr); print(role,sid,round(time.time()-t0,1),'s',round(w.shape[-1]/M.sr,1),'s audio',flush=True)
