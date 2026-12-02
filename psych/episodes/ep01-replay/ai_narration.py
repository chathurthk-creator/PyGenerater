"""TEMPORARY AI narration (Kokoro-82M, Apache-2.0, local; synthetic voices, not modelled on any real person).

Every take is synthesised phrase by phrase from SCRIPT.md, exact wording, with the script's pause marks turned into
silences (/ 0.5 s, // 1.1 s, /// 2.0 s). Quoted dialogue is voiced by a separate character voice.
Output: narration/ai_temp/<ID>.wav (voice only, −16 LUFS, 48 kHz mono) + narration/ai_temp/<ID>.json (phrase timings).
Replacing a take later = drop your recording in narration/real/<ID>.m4a; the build prefers real takes.

    python ai_narration.py N01 N02 …      (default: batch 1)
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from src.audio.engines.kokoro import KokoroEngine  # noqa: E402

VOICES = {'narrator': ('hm_omega', 'en-us', 0.90), 'asha': ('hf_beta', 'en-us', 0.95), 'kabir': ('hm_psi', 'en-us', 0.95)}
# pronunciation fixes applied to the TTS input only (subtitles and timings keep the exact script wording)
SAY = [(r"\bAsha('s)?\b", r"Ah-sha\1")]
PHON = [('bˈʌs', 'bˈɑs')]
PAUSE = {'/': .5, '//': 1.1, '///': 2.0}
OUT = HERE / 'narration' / 'ai_temp'
SR = 48000

def takes():
    s = (HERE / 'SCRIPT.md').read_text()
    return {m.group(1): " ".join(l.strip() for l in m.group(2).splitlines())
            for m in re.finditer(r'\*\*(N\d+b?)\*\*\n(.*?)(?=\n\n|\Z)', s, re.S)}

def speaker_runs(text):
    """split into (speaker, text, pause_after) using pause marks; quoted lines go to the character who says them"""
    parts = re.split(r'\s*(///|//|/)\s*', text.replace('*', ''))
    runs, quote_owner, in_q = [], None, False
    for i in range(0, len(parts), 2):
        ph = parts[i].strip(); pause = PAUSE[parts[i + 1]] if i + 1 < len(parts) else 0
        if not ph: continue
        spk = 'narrator'
        if ph.startswith('"') or in_q:
            prev = " ".join(r[1] for r in runs[-3:])
            quote_owner = quote_owner or ('kabir' if re.search(r'Kabir|he laughs|and says', prev) else 'asha')
            spk = quote_owner; in_q = not ph.rstrip('.').endswith('"') and ph.count('"') % 2 == 1 if not in_q else not ph.endswith('"')
            if not in_q: pass
        else:
            quote_owner = None
        runs.append([spk, ph, pause])
        if spk != 'narrator' and ph.endswith('"'): quote_owner = None
    return runs

def resample(a, sr):
    return np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a).astype(np.float32) if sr != SR else a

def main(ids):
    e = KokoroEngine(); T = takes(); OUT.mkdir(parents=True, exist_ok=True)
    for tid in ids:
        runs = speaker_runs(T[tid]); buf, timing, t = [], [], 0.0
        buf.append(np.zeros(int(.25 * SR), np.float32)); t = .25
        for spk, ph, pause in runs:
            v, lang, sp = VOICES[spk]
            say = ph.replace('"', '')
            for a_, b_ in SAY: say = re.sub(a_, b_, say)
            k = e._load(v); phon = k.tokenizer.phonemize(say, lang)
            for a_, b_ in PHON: phon = phon.replace(a_, b_)
            audio, sr = k.create(phon, v, speed=sp, lang=lang, is_phonemes=True)
            a = resample(np.asarray(audio, np.float32), sr)
            nz = np.where(np.abs(a) > 0.01)[0]                       # trim the engine's own leading/trailing silence
            if len(nz): a = a[max(0, nz[0] - 240): nz[-1] + 1200]
            timing.append({'speaker': spk, 'text': ph, 'start': round(t, 3), 'end': round(t + len(a) / SR, 3)})
            buf.append(a); t += len(a) / SR
            gap = pause if pause else .25
            buf.append(np.zeros(int(gap * SR), np.float32)); t += gap
        x = np.concatenate(buf)
        raw = OUT / f'{tid}.raw.wav'; sf.write(raw, x / (np.abs(x).max() + 1e-9) * .7, SR)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(raw), '-af', 'highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', str(SR), '-ac', '1', str(OUT / f'{tid}.wav')], check=True)
        raw.unlink()
        (OUT / f'{tid}.json').write_text(json.dumps({'id': tid, 'source': 'AI-temporary (Kokoro)', 'voices': {k: v[0] for k, v in VOICES.items()},
                                                     'duration': round(t, 3), 'phrases': timing}, indent=1))
        print(tid, round(t, 1), 's', [r[0] for r in runs if r[0] != 'narrator'])

if __name__ == '__main__':
    main(sys.argv[1:] or [f'N0{i}' for i in range(1, 10)])
