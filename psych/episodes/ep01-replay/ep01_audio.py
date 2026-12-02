"""Episode 1 soundtrack: original procedural music bed + sound effects placed on the shot list, mixed to the
series standard. Music is composed here (no third-party recordings), so it is fully owned.

Review mode (no narration yet): music + SFX only, at a listening level, with a note in the QC report.
Final mode: adds the processed narration takes, keeps music ≥ 12 dB under the voice in the speech band,
programme −14 LUFS, true peak ≤ −1 dBTP, AAC 48 kHz stereo.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from src.audio import synth  # noqa: E402
SR = 48000

CHORDS = [[0, 4, 7, 11], [-3, 0, 4, 7], [5, 9, 12, 16], [2, 5, 9, 12]]          # Cmaj7 · Am7 · Fmaj7 · Dm7
MELODY = [[0, 2, 4], [4, 2, -1], [5, 4, 2], [2, 4, 7], [0, 2, 4, 7], [9, 7, 4], [5, 7, 4], [2, 0, -1]]

def bed(dur, sections):
    """sections: list of (start, end, mood) with mood in night | warm | cold | title"""
    n = int(dur * SR); t = np.arange(n) / SR
    pad, keys, arp = np.zeros(n), np.zeros(n), np.zeros(n)
    mood_at = lambda x: next((m for a, b, m in sections if a <= x < b), 'night')
    for k, st in enumerate(np.arange(0, dur, 4.0)):
        a, b = int(st * SR), min(n, int((st + 5.2) * SR)); tt = t[a:b] - st
        ch = CHORDS[k % 4]
        seg = sum(np.sin(2 * np.pi * 130.8 * 2 ** (s / 12) * tt) * (0.55 if s > 9 else 1) + 0.25 * np.sin(2 * np.pi * 261.6 * 2 ** (s / 12) * tt) for s in ch)
        pad[a:b] += seg * np.minimum(1, tt / 1.4) * np.minimum(1, np.maximum(0, 5.2 - tt) / 1.4) / 5
        m = mood_at(st)
        phrase = MELODY[k % len(MELODY)]
        if m != 'cold' and k % 2 == 0:
            for j, deg in enumerate(phrase):
                at = st + 0.5 + j * (0.9 if m == 'night' else 0.7)
                i0 = int(at * SR)
                if i0 >= n: continue
                f = 523.3 * 2 ** (deg / 12); tt2 = t[i0:] - at
                keys[i0:] += (np.sin(2 * np.pi * f * tt2) + .3 * np.sin(4 * np.pi * f * tt2) + .1 * np.sin(6 * np.pi * f * tt2)) * np.exp(-tt2 * 1.4) * .3
        if m == 'warm':     # soft plucked arpeggio for the café
            for j in range(8):
                at = st + j * .5; i0 = int(at * SR)
                if i0 >= n: continue
                f = 261.6 * 2 ** (ch[j % 4] / 12); tt2 = t[i0:min(n, i0 + SR)] - at
                arp[i0:i0 + len(tt2)] += np.sin(2 * np.pi * f * tt2) * np.exp(-tt2 * 5) * .16
    x = pad * .55 + keys + arp
    cold = np.zeros(n)
    for a, b, m in sections:
        if m == 'cold': cold[int(a * SR):int(b * SR)] = 1
    cold = np.convolve(cold, np.ones(int(.6 * SR)) / int(.6 * SR), 'same')
    lp = np.convolve(x, np.ones(28) / 28, 'same')
    x = x * (1 - cold) + lp * cold * .75
    return x / (np.abs(x).max() + 1e-9)

def place(bus, clip, at, db):
    clip = clip.mean(1) if clip.ndim > 1 else clip
    i = int(at * SR)
    if i >= len(bus) or i < 0: return
    m = min(len(clip), len(bus) - i); bus[i:i + m] += clip[:m] * 10 ** (db / 20)

def rewind(dur=.55):
    t = np.arange(int(dur * SR)) / SR
    f = 300 + 2600 * (t / dur) ** 2
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * .25 + synth.shaped_noise(dur, 800, 6000, 7) * .25) * np.minimum(1, t / .03) * np.minimum(1, (dur - t) / .1)

def murmur(dur, seed=21):
    t = np.arange(int(dur * SR)) / SR
    talk = synth.shaped_noise(dur, 250, 1500, seed) * (.6 + .4 * np.abs(np.sin(2 * np.pi * 1.7 * t)))
    clink = np.zeros_like(t)
    for c in np.arange(1.3, dur, 4.7):
        tt = t - c; m = tt >= 0
        clink[m] += np.sin(2 * np.pi * 3400 * tt[m]) * np.exp(-tt[m] * 60) * .4
    return (talk * .6 + clink) * np.minimum(1, t / 1.0) * np.minimum(1, (dur - t) / 1.0)

def room(dur, seed=3):
    return synth.shaped_noise(dur, 60, 900, seed) * .25

def build(data, out_wav, review=True):
    dur = data['duration'] + .5; n = int(dur * SR)
    shots = data['shots']
    secs = []
    for sh in shots:
        m = 'cold' if (sh['fx'] or '').startswith('replay') or sh['fx'] == 'darken' else 'warm' if sh['img'] in ('IL03', 'IL04', 'IL05', 'IL06', 'IL09', 'IL10', 'IL11', 'IL12') else 'night'
        secs.append((sh['start'], sh['end'], m))
    music = bed(dur, secs)
    sfx = np.zeros(n)
    for sh in shots:
        if sh['img'] == 'IL02':
            place(sfx, synth.clock_tick(seed=1, dur=min(6, sh['end'] - sh['start'])), sh['start'], -22)
        if sh['in'] == 'replay':
            place(sfx, rewind(), sh['start'] - .1, -16)
        if sh['fx'] == 'replay2':
            place(sfx, rewind(.4), sh['start'], -19)
        if sh['img'] in ('IL04', 'IL09', 'IL10', 'IL11', 'IL12') and not sh['fx']:
            place(sfx, murmur(sh['end'] - sh['start'] + .5, seed=int(sh['start'])), sh['start'], -30)
        if sh['text'] == 'TITLE':
            place(sfx, synth.soft_whoosh(seed=2), sh['start'] + .3, -20)
        if sh['img'] in ('IL01', 'IL07', 'IL14', 'IL15'):
            place(sfx, room(sh['end'] - sh['start']), sh['start'], -40)
    mix = music * 10 ** (-17 / 20) + sfx
    fade = np.minimum(1, np.arange(n) / (1.5 * SR)) * np.minimum(1, (n - np.arange(n)) / (2.5 * SR))
    mix *= fade
    st = np.stack([mix, mix], 1)
    st[:, 1] = np.roll(mix, int(.012 * SR)) * .97 + mix * .03          # gentle width
    import wave
    tmp = out_wav.with_suffix('.raw.wav')
    with wave.open(str(tmp), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(st / (np.abs(st).max() + 1e-9) * .5, -1, 1) * 32767).astype('<i2').tobytes())
    target = -23 if review else -14      # review: music + SFX only, at a listening level (it sits under the voice later)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(tmp), '-af', f'loudnorm=I={target}:TP=-1.5:LRA=11', '-ar', '48000', '-ac', '2', str(out_wav)], check=True)
    tmp.unlink()

if __name__ == '__main__':
    data = json.loads((ROOT / 'psych' / 'remotion' / 'public' / 'ep01' / 'review.json').read_text())
    B = HERE / 'build'; B.mkdir(exist_ok=True)
    build(data, B / 'review_mix.wav')
    print('mix ok')


def mix_section(data, voice_wav, out_dir, name):
    """music+SFX bed (stem) + voice (stem) -> final mix. Music is ducked under speech (≥ 12 dB below the voice in
    the speech band), programme −14 LUFS / −1.5 dBTP, AAC-ready 48 kHz stereo. Stems are kept separately."""
    import soundfile as sf
    bed_wav = out_dir / f'{name}_music_sfx.wav'
    build(data, bed_wav, review=True)                       # −23 LUFS bed stem
    v, _ = sf.read(voice_wav, dtype='float32'); m, _ = sf.read(bed_wav, dtype='float32')
    n = max(len(v), len(m)); v = np.pad(v, (0, n - len(v))); m = np.pad(m, ((0, n - len(m)), (0, 0)))
    env = np.sqrt(np.convolve(v ** 2, np.ones(int(.3 * SR)) / int(.3 * SR), 'same'))
    talk = np.clip(env / (env.max() * .08 + 1e-9), 0, 1)
    talk = np.convolve(talk, np.ones(int(.5 * SR)) / int(.5 * SR), 'same')
    duck = 10 ** (-(8 * talk) / 20)                          # extra 8 dB of ducking while speaking
    mix = np.stack([v, v], 1) * 10 ** (4 / 20) + m * duck[:, None] * 10 ** (-6 / 20)
    tmp = out_dir / f'{name}_mix.raw.wav'; sf.write(tmp, mix / (np.abs(mix).max() + 1e-9) * .6, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(tmp), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-ac', '2', str(out_dir / f'{name}_mix.wav')], check=True)
    tmp.unlink()
    return out_dir / f'{name}_mix.wav'
