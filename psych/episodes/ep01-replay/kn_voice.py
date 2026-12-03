"""Kannada-English AI narration v2 (TEMPORARY; Indic Parler-TTS, local, Apache-2.0).

Fixes for v1 (phrase-by-phrase clips drifting in pitch/tone, weak starts/ends):
  1. One generation per SENTENCE (pause marks inside a sentence become commas), short sentences joined; no 1-word clips.
  2. One fixed voice ANCHOR per speaker: the anchor take's pitch, brightness and spectral fingerprint become the
     reference; every sentence is generated up to 8 times and the closest-to-anchor take is kept, then gently
     EQ-matched (±4 dB max) to the anchor and levelled to the same speech loudness.
  3. Same description text and lower sampling temperature for every sentence of a speaker.
  4. Assembly: soft trim at −45 dB with 60 ms pre-roll / 150 ms tail, 15 ms fade-in / 40 ms fade-out, short natural
     gaps (0.45 s between sentences, 0.8 s for //, 1.3 s for ///), one gentle loudness normalisation per take.
Voices: narrator = Suresh, Asha = Anu, Kabir = Chetan (always).
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
import src.audio.engines.indic_parler as IP  # noqa: E402

Q = "The recording is of very high quality, with the speaker's voice sounding clear and very close up, with no background noise."
DESC = {
    'Suresh': "Suresh speaks in a warm, friendly and expressive voice at a moderate pace, like someone telling an interesting story to a close friend. " + Q,
    'Anu': "Anu speaks in a bright, warm and lively voice with a friendly, casual tone, at a moderate pace. " + Q,
    'Vidya': "Vidya speaks in a natural, clear and calm voice with a warm, casual tone, at a moderate pace, like an adult woman chatting with a close friend. " + Q,
    'Female': "A woman in her early thirties speaks in a natural, clear, mid-pitched voice with a warm, relaxed and casual tone, at a moderate pace, like she is chatting with a close friend. " + Q,
    'Mary': "Mary speaks in a warm, relaxed and natural voice with a clear Indian English accent and a casual, friendly tone, at a moderate pace, like an adult woman chatting with a close friend over coffee. " + Q,
    'Thoma': "Thoma speaks in a relaxed, friendly voice with a clear Indian English accent and a casual, slightly amused tone, at a moderate pace, like a man chatting with an old friend. " + Q,
    'SureshEN': "Suresh speaks in English with a clear Indian accent, in a warm, friendly and expressive voice at a moderate pace, like someone telling an interesting story to a close friend. " + Q,
    'Dinesh': "Dinesh speaks in a warm, friendly and expressive voice with a clear Indian English accent, at a moderate pace, like someone telling an interesting story to a close friend. " + Q,
    'Chetan': "Chetan speaks in a relaxed, warm voice with a casual, slightly amused tone, at a moderate pace. " + Q,
}
ENGLISH = {'Mary', 'Thoma', 'SureshEN', 'Dinesh'}
SPEAKER = {'n': 'Suresh', 'a': 'Anu', 'k': 'Chetan'}
ANCHOR_TEXT = {'Suresh': "ಆಶಾ ಈ ಹೊತ್ತಿಗೆ ನಿದ್ದೆ ಮಾಡ್ಬೇಕಿತ್ತು, ಆದ್ರೆ ಅವಳು ಇನ್ನೂ ಒಂದು ಕಾನ್ವರ್ಸೇಶನ್ ಮಧ್ಯದಲ್ಲೇ ಇದ್ದಾಳೆ.",
               'Anu': "ಅಯ್ಯೋ, ನಾನು ಅದನ್ನ ಹಾಗೆ ಹೇಳ್ಬಾರ್ದಿತ್ತು, ಸುಮ್ಮನೆ ಬಾಯಿ ತಪ್ಪಿ ಬಂತು ಅಷ್ಟೇ.",
               'Vidya': "ಅಯ್ಯೋ, ನಾನು ಅದನ್ನ ಹಾಗೆ ಹೇಳ್ಬಾರ್ದಿತ್ತು, ಸುಮ್ಮನೆ ಬಾಯಿ ತಪ್ಪಿ ಬಂತು ಅಷ್ಟೇ.",
               'Female': "ಅಯ್ಯೋ, ನಾನು ಅದನ್ನ ಹಾಗೆ ಹೇಳ್ಬಾರ್ದಿತ್ತು, ಸುಮ್ಮನೆ ಬಾಯಿ ತಪ್ಪಿ ಬಂತು ಅಷ್ಟೇ.",
               'Mary': "Oh no, I really shouldn't have said it like that, it just came out wrong, that's all.",
               'Thoma': "Hmm, no, it's fine, honestly, you weren't wrong, you know.",
               'SureshEN': "Asha should have been asleep by now, but her mind was still stuck in a conversation from earlier tonight.",
               'Dinesh': "Asha should have been asleep by now, but her mind was still stuck in a conversation from earlier tonight.",
               'Chetan': "ಹೂಂ, ಪರವಾಗಿಲ್ಲ ಬಿಡು, ಅದರಲ್ಲಿ ಏನೂ ತಪ್ಪಿಲ್ಲ, ನಿಜಾನೇ ಹೇಳಿದ್ದೀಯ."}
TRANSLIT = {'evening': 'ಈವನಿಂಗ್', 'friend': 'ಫ್ರೆಂಡ್', 'dinner': 'ಡಿನ್ನರ್', 'bus stop': 'ಬಸ್ ಸ್ಟಾಪ್', 'long walk': 'ಲಾಂಗ್ ವಾಕ್', 'sentence': 'ಸೆಂಟೆನ್ಸ್', 'conversation': 'ಕಾನ್ವರ್ಸೇಶನ್', 'job': 'ಜಾಬ್', 'support': 'ಸಪೋರ್ಟ್', 'happy': 'ಹ್ಯಾಪಿ', 'second': 'ಸೆಕೆಂಡ್'}
GAP = {'': .45, '/': .45, '//': .8, '///': 1.3}
SR = 24000
CACHE = HERE / 'narration' / 'kn_anchors'

class Engine(IP.IndicParlerEngine):
    seed_offset = 0
    def _describe(self, voice, speed):
        return DESC[voice]
    def _generate_codes(self, text, desc, seed, max_frames):
        return super()._generate_codes(text, desc, seed + self.seed_offset, max_frames)

_ASR = None
def asr_match(a, text):
    """English only: how well a take matches the script (0..1), by local Whisper"""
    global _ASR
    import difflib, os
    os.environ.setdefault('HF_HUB_DISABLE_XET', '1')
    if _ASR is None:
        from faster_whisper import WhisperModel
        _ASR = WhisperModel('small.en', device='cpu', compute_type='int8')
    a16 = np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a).astype(np.float32)
    heard = ' '.join(x.text for x in _ASR.transcribe(a16, beam_size=3)[0])
    norm = lambda t: re.sub(r"[^a-z0-9' ]", ' ', t.lower().replace("'s", ' is')).split()
    return difflib.SequenceMatcher(None, norm(text), norm(heard)).ratio(), heard.strip()

def say(t):
    for en, kn in TRANSLIT.items():
        t = re.sub(rf'\b{en}\b', kn, t, flags=re.I)
    return t

def anchors(e):
    """generate 6 candidates of a fixed anchor sentence per voice; keep the most typical one as the reference"""
    CACHE.mkdir(parents=True, exist_ok=True)
    for v, txt in ANCHOR_TEXT.items():
        jf = CACHE / f'{v}.json'
        if jf.exists():
            continue
        cands = []
        IP.VOICE_REF.pop(v, None)
        orig = IP.load_timbre; IP.load_timbre = lambda _v: None
        for s in range(6):
            codes = e._generate_codes(IP._clean(txt), DESC[v], 1000 + s * 7919, int(IP.FRAME_RATE * (2.5 + IP._letters(txt) * .2)) + 40)
            a = IP._resample(e._decode(codes), IP.SR_MODEL, SR)
            if e.check(a, SR, txt):
                continue
            st = IP.voice_stats(a, SR)
            if st['f0'] > 0:
                cands.append((st, IP.mel_profile(a, SR), a))
        IP.load_timbre = orig
        f0m = np.median([c[0]['f0'] for c in cands]); cm = np.median([c[0]['cent'] for c in cands])
        st, prof, a = min(cands, key=lambda c: abs(np.log2(c[0]['f0'] / f0m)) * 4 + abs(c[0]['cent'] / cm - 1))
        sf.write(CACHE / f'{v}_anchor.wav', a, SR)
        jf.write_text(json.dumps({'f0': st['f0'], 'cent': st['cent'], 'mel_db': prof.tolist(), 'candidates': len(cands)}))
        print('anchor', v, round(st['f0']), round(st['cent']), 'from', len(cands))

def use_anchor(v):
    j = json.loads((CACHE / f'{v}.json').read_text())
    IP.VOICE_REF[v] = (j['f0'], j['cent'])
    IP.load_timbre = lambda vv, _j=j, _v=v: np.array(_j['mel_db']) if vv == _v else None

def soft_trim(a):
    w = int(.02 * SR); rms = np.sqrt(np.convolve(a ** 2, np.ones(w) / w, 'same'))
    on = np.where(rms > 10 ** (-45 / 20))[0]
    if not len(on):
        return a
    a = a[max(0, on[0] - int(.06 * SR)): on[-1] + int(.15 * SR)].copy()
    fi, fo = int(.015 * SR), int(.04 * SR)
    a[:fi] *= np.linspace(0, 1, fi); a[-fo:] *= np.linspace(1, 0, fo)
    return a

def units(script_lines):
    """script_lines: [(speaker, text_with_pause_marks)] -> [(speaker, display_text, tts_text, gap_after)]"""
    out = []
    for spk, text in script_lines:
        parts = re.split(r'\s*(///|//|/)\s*', text.strip())
        sent, marks = '', ''
        for i in range(0, len(parts), 2):
            ph = parts[i].strip(); mk = parts[i + 1] if i + 1 < len(parts) else '///'
            if not ph: continue
            sent = (sent + ' ' + ph).strip() if sent else ph
            ends = sent.endswith(('.', '?', '!', '"', ':')) and mk in ('//', '///') or (sent.endswith(('.', '?', '!')) and len(sent.split()) >= 4) or i + 1 >= len(parts) - 1
            if ends:
                out.append([spk, sent, mk]); sent = ''
            elif not sent.endswith((',', ':', '?', '.')):
                sent += ','
        if sent:
            out.append([spk, sent, '///'])
    merged = []                                         # join very short sentences to a neighbour (same speaker)
    for u in out:
        if merged and merged[-1][0] == u[0] and len(merged[-1][1].split()) < 3 and merged[-1][2] != '///':
            merged[-1] = [u[0], merged[-1][1] + ' ' + u[1], u[2]]
        elif merged and merged[-1][0] == u[0] and len(u[1].split()) < 3 and merged[-1][2] != '///':
            merged[-1] = [u[0], merged[-1][1] + ' ' + u[1], u[2]]
        else:
            merged.append(u)
    return [(s, d, say(d.replace('"', '').replace('*', '')), GAP[m]) for s, d, m in merged]

def render(script_lines, out_path, e):
    buf, timing, t = [np.zeros(int(.3 * SR), np.float32)], [], .3
    stem_marks = []
    for spk, disp, tts, gap in units(script_lines):
        v = SPEAKER[spk]
        if v in ENGLISH:                      # English dialogue: no Kannada transliteration
            tts = IP._clean(disp.replace('"', ''))
        import hashlib
        tag = 'asr2|' if v in ENGLISH and v not in ('Mary', 'Thoma') else ''
        cf = HERE / 'narration' / 'kn_cache' / (hashlib.sha1(f'{tag}{v}|{DESC[v]}|{tts}'.encode()).hexdigest()[:16] + '.wav')
        cf.parent.mkdir(parents=True, exist_ok=True)
        if cf.exists():
            a, _ = sf.read(cf, dtype='float32'); info = json.loads(cf.with_suffix('.json').read_text())
        elif tag:                                       # English narrator: script-verified take selection
            use_anchor(v); e.temperature = 0.8
            import os; os.environ['CSV_TTS_TRIES'] = '3'
            best = None
            for k, off in enumerate((0, 104729, 209459, 314159, 419431)):
                e.seed_offset = off
                s = e.synthesize(tts, v); a_ = soft_trim(s.audio); inf = dict(e.last_info)
                m, heard = asr_match(a_, disp.replace('"', '').replace('*', ''))
                score = (1 - m) * 10 + inf['voice_distance']
                print(f'     try {k}: match {m:.2f} dist {inf["voice_distance"]:.2f} | {heard[:60]}')
                if best is None or score < best[0]:
                    best = (score, a_, inf, m, heard)
                if m >= 0.97 and inf['voice_distance'] <= 1.0:
                    break
            e.seed_offset = 0
            _, a, info, m, heard = best; info['asr_match'] = m; info['heard'] = heard
            sf.write(cf, a, SR); cf.with_suffix('.json').write_text(json.dumps({k: info[k] for k in ('attempts', 'voice_distance', 'f0', 'asr_match', 'heard')}))
        else:
            use_anchor(v); e.temperature = 0.8
            s = e.synthesize(tts, v); a = soft_trim(s.audio); info = dict(e.last_info)
            sf.write(cf, a, SR); cf.with_suffix('.json').write_text(json.dumps({k: info[k] for k in ('attempts', 'voice_distance', 'f0')}))
        e.last_info = info
        timing.append({'speaker': v, 'text': disp, 'start': round(t, 3), 'end': round(t + len(a) / SR, 3), 'tries': e.last_info['attempts'],
                       'voice_distance': e.last_info['voice_distance'], 'f0': e.last_info['f0']})
        buf += [a, np.zeros(int(gap * SR), np.float32)]; t += len(a) / SR + gap
        stem_marks.append(('narr' if spk == 'n' else 'dlg', sum(len(b) for b in buf[:-2]), len(a)))
        print(f"  {v:7s} tries {e.last_info['attempts']} dist {e.last_info['voice_distance']:.2f} f0 {e.last_info['f0']:.0f} | {disp[:60]}")
    x = np.concatenate(buf)
    stems = {}
    for kind in ('narr', 'dlg'):                       # separate stems on the same timeline as the mix
        st = np.zeros_like(x)
        for k, i0, n in stem_marks:
            if k == kind: st[i0:i0 + n] = x[i0:i0 + n]
        stems[kind] = st
    # one linear gain (measured on the mix) for mix and stems, so stems sum exactly to the mix
    raw = out_path.with_suffix('.raw.wav'); sf.write(raw, x, SR)
    r = subprocess.run(['ffmpeg', '-nostats', '-i', str(raw), '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); raw.unlink()
    g = 10 ** ((-16 - lufs) / 20)
    g = min(g, 0.89 / (np.abs(x).max() + 1e-9))       # keep peaks below about -1 dBFS
    def write(path, sig):
        y = sig * g
        y = np.interp(np.arange(0, len(y), SR / 48000), np.arange(len(y)), y).astype(np.float32)
        sf.write(path, y, 48000)
    write(out_path, x)
    for kind, st in stems.items():
        write(out_path.with_name(out_path.stem + f'_{kind}.wav'), st)
    out_path.with_suffix('.json').write_text(json.dumps(timing, indent=1, ensure_ascii=False))
    return timing

TRANSLIT.update({'post-event processing': 'ಪೋಸ್ಟ್ ಇವೆಂಟ್ ಪ್ರೋಸೆಸಿಂಗ್'})

TEST_V3 = [('n', "ಈಗ ರಾತ್ರಿ ಎರಡು ಗಂಟೆ ಏಳು ನಿಮಿಷ. // ಆಶಾ ಈ ಹೊತ್ತಿಗೆ ನಿದ್ದೆ ಮಾಡ್ಬೇಕಿತ್ತು. / ಆದ್ರೆ, / ಅವಳ ತಲೆ ಇನ್ನೂ ಐದು ಗಂಟೆ ಹಿಂದೆ ಮುಗಿದ ಒಂದು ಮಾತುಕತೆಯಲ್ಲೇ ಸಿಕ್ಕಾಕೊಂಡಿದೆ. ///"),
           ('n', "ಸಂಜೆ ಚೆನ್ನಾಗೇ ಕಳೀತು. / ಹಳೇ ಸ್ನೇಹಿತನ ಜೊತೆ ಊಟ, / ಸಿಕ್ಕಾಪಟ್ಟೆ ನಗು, / ಬಸ್ ಸ್ಟಾಪ್ ತನಕ ಮಾತಾಡ್ತಾ ನಡ್ಕೊಂಡು ಹೋಗಿದ್ದು. // ಆದ್ರೆ ಒಂದೇ ಒಂದು ಮಾತು ಮಾತ್ರ ಮತ್ತೆ ಮತ್ತೆ ತಲೆಗೆ ಬರ್ತಾನೇ ಇದೆ. / ಅವಳೇ ಹೇಳಿದ ಮಾತು. ///"),
           ('n', "ಆಮೇಲೆ ಕಬೀರ್, ಕೆಲಸ ಬಿಡೋ ಯೋಚನೆ ಇದೆ ಅಂತ ಹೇಳ್ತಾನೆ. / ಆಶಾ, / ಅವನಿಗೆ ಧೈರ್ಯ ಕೊಡೋಣ ಅಂತ, / ಹೇಳ್ತಾಳೆ: //"),
           ('a', "\"ಅಯ್ಯೋ, ನೀನು ಅಲ್ಲಿ ಇದ್ದಾಗ ಖುಷಿಯಾಗೇ ಇರಲಿಲ್ಲ ಅಲ್ವಾ.\" //"),
           ('n', "ಕಬೀರ್ ಒಂದು ಕ್ಷಣ ಸುಮ್ಮನಾಗ್ತಾನೆ. / ಒಂದೇ ಒಂದು ಕ್ಷಣ. / ಆಮೇಲೆ ನಕ್ಕು, ಹೇಳ್ತಾನೆ, //"),
           ('k', "\"ಹೂಂ, / ಅದೂ ನಿಜ ಬಿಡು.\" ///")]

TEST_V4 = [t for t in TEST_V3 if t[0] == 'n'][:3] + [
           ('a', "\"Well, you were never really happy there anyway, no?\" //"),
           ('n', "ಕಬೀರ್ ಒಂದು ಕ್ಷಣ ಸುಮ್ಮನಾಗ್ತಾನೆ. / ಒಂದೇ ಒಂದು ಕ್ಷಣ. / ಆಮೇಲೆ ನಕ್ಕು, ಹೇಳ್ತಾನೆ, //"),
           ('k', "\"Hmm, / yeah, that's fair.\" ///")]

# English test: exact wording from SCRIPT.md (N01, start of N02, N06); dialogue lines as approved in v4
TEST_EN = [('n', "It's seven minutes past two in the morning. // Asha should be asleep. / Instead, / she's in the middle of a conversation / that ended five hours ago. ///"),
           ('n', "The evening went well. / Dinner with an old friend, / easy laughter, / a long walk to the bus stop. // But one sentence keeps coming back. / Her sentence. ///"),
           ('n', "Then Kabir mentions he's thinking of leaving his job. / And Asha, / wanting to be supportive, / says: //"),
           ('a', "\"Well, you were never really happy there anyway, no?\" //"),
           ('n', "Kabir pauses. / Just for a second. / Then he laughs, / and says, //"),
           ('k', "\"Hmm, / yeah, that's fair.\" ///")]

if __name__ == '__main__':
    e = Engine(); anchors(e)
    SPEAKER['a'], SPEAKER['k'] = 'Mary', 'Thoma'
    for opt, nar in (('1_Suresh', 'SureshEN'), ('2_Dinesh', 'Dinesh')):
        SPEAKER['n'] = nar
        print('==', opt)
        render(TEST_EN, HERE / 'kn_test' / f'v5_english_{opt}.wav', e)
