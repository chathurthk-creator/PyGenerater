"""Kannada storytelling support — offline (no model download needed)."""

import numpy as np

from src.audio.engines import get_engine, list_engines
from src.audio.engines.indic_parler import IndicParlerEngine, _clean, _letters, _pace, _resample
from src.studio.story import split_sentences
from src.studio.subtitles import _chunks, _wrap


def test_kannada_sentences_split_and_english_unchanged():
    kn = "ಹತ್ತು. ಡಿಶ್ ತಿರುಗುತ್ತಲೇ ಇದೆ. ನಿಧಾನವಾಗಿ, ಆದರೆ ಖಚಿತವಾಗಿ. ಹಾಗಾದರೆ, ಕಳಿಸಿದ್ದು ಯಾರು? ಮೌನ."
    assert split_sentences(kn) == ["ಹತ್ತು.", "ಡಿಶ್ ತಿರುಗುತ್ತಲೇ ಇದೆ.", "ನಿಧಾನವಾಗಿ, ಆದರೆ ಖಚಿತವಾಗಿ.",
                                   "ಹಾಗಾದರೆ, ಕಳಿಸಿದ್ದು ಯಾರು?", "ಮೌನ."]
    assert split_sentences("Ten. The dish turns. e.g. this stays.") == ["Ten.", "The dish turns. e.g. this stays."]


def test_engine_registered_and_free():
    names = {e["name"]: e for e in list_engines()}
    assert names["indic_parler"]["cost"] == "local-free"
    assert names["indic_parler"]["license"] == "Apache-2.0"
    assert isinstance(get_engine("indic_parler"), IndicParlerEngine)


def test_text_cleanup_and_pace():
    assert _clean("ಕೌಂಟ್‌ಡೌನ್ — ಹತ್ತರಿಂದ") == "ಕೌಂಟ್ಡೌನ್ , ಹತ್ತರಿಂದ."
    assert _pace(0.95) == "slightly slow" and _pace(1.0) == "moderate" and _pace(1.06) == "slightly fast"
    assert _letters("ಹತ್ತು.") == 3            # ಹ ತ ತ (vowel sign / virama don't count)


def test_resample_keeps_duration():
    x = np.sin(np.linspace(0, 2000, 44100)).astype(np.float32)
    y = _resample(x, 44100, 24000)
    assert len(y) == 24000 and np.isfinite(y).all()


def test_quality_check_flags_bad_takes():
    sr = 24000
    text = "ಕಂಟ್ರೋಲ್ ರೂಮಿನ ಪ್ರತಿಯೊಂದು ಮಾನಿಟರ್ ಮೇಲೂ, ಒಂದೇ ಸಲ, ಅದೇ ಸಂಖ್ಯೆ ಮಿಡಿಯುತ್ತಿದೆ."
    speech = lambda s: (0.3 * np.sin(np.arange(int(s * sr)) * 0.05)).astype(np.float32)
    assert IndicParlerEngine.check(speech(4.5), sr, text) == []
    assert any("too short" in m for m in IndicParlerEngine.check(speech(0.6), sr, text))
    assert any("too long" in m for m in IndicParlerEngine.check(speech(20), sr, text))
    gap = np.concatenate([speech(2), np.zeros(int(1.5 * sr), np.float32), speech(2)])
    assert any("gap" in m for m in IndicParlerEngine.check(gap, sr, text))


def test_kannada_subtitle_wrapping():
    t = "ಯಾವತ್ತೂ ಏನನ್ನೂ ಮರೆಯದ, ಆ ಒಬ್ಬ ಕೇಳುಗನನ್ನು ಬಿಟ್ಟು, ದಾಖಲಾಯಿತು, ಫೈಲ್ ಆಯಿತು, ಎಲ್ಲರೂ ಮರೆತುಬಿಟ್ಟರು ಮತ್ತು ಅದು ಕಲಿಯುತ್ತಲೇ ಇದೆ."
    for part in _chunks(t):
        lines = _wrap(part)
        assert 1 <= len(lines) <= 2
    assert " ".join(" ".join(_wrap(p)) for p in _chunks(t)) == t


def test_voice_consistency_gate():
    from src.audio.engines.indic_parler import voice_distance, voice_stats
    sr = 44100
    t = np.arange(int(2.0 * sr)) / sr
    voice = lambda f0: (0.3 * np.sign(np.sin(2 * np.pi * f0 * t)) * np.hanning(len(t))).astype(np.float32)
    st = voice_stats(voice(138), sr)
    assert abs(st["f0"] - 138) < 6
    ref = (st["f0"], st["cent"])
    assert voice_distance(voice_stats(voice(140), sr), ref)[0] <= 1.0          # same narrator
    d, notes = voice_distance(voice_stats(voice(185), sr), ref)               # ~5 semitones higher
    assert d > 1.0 and any("pitch" in n for n in notes)
