"""
The Quiet Frequency — Part 2, Kannada edition ("ಮೌನ ತರಂಗ — ಭಾಗ 2").

Builds projects/the-quiet-frequency-part-2-kannada from the English Part 2
project: SAME scenes, visuals, images, motion, transitions and horror sound
design; NEW narration written in natural, spoken Kannada (not a literal
translation), Kannada subtitles, Kannada title/ending cards, and the
Indic Parler-TTS Kannada narrator (free, local, CPU).

    python examples/studio/the-quiet-frequency-part-2-kannada.build.py           # full project (not rendered)
    python examples/studio/the-quiet-frequency-part-2-kannada.build.py --sample  # 60–90 s review sample → render

The full video is NOT rendered by this script.
"""

import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src.studio import pipeline  # noqa: E402
from src.studio.project import (AudioCue, Project, Script, Section, StageState, fingerprint,  # noqa: E402
                                now_iso)
from src.studio.story import split_sentences  # noqa: E402

EN = "the-quiet-frequency-part-2"
SLUG = "the-quiet-frequency-part-2-kannada"
TITLE = "ಮೌನ ತರಂಗ — ಭಾಗ 2"

COLD = ("ಕಳೆದ ಸಲ, ಅವಳದೇ ಧ್ವನಿಯಂತೆ ಕೇಳಿಸಿದ ಒಂದು ಧ್ವನಿ, ಅವಳ ಜೀವ ಉಳಿಸಿತ್ತು. "
        "ಇವತ್ತು ರಾತ್ರಿ, ಆ ಧ್ವನಿ ನಿಜವಾಗಲೂ ಯಾರದ್ದು ಅಂತ ಅವಳಿಗೆ ಗೊತ್ತಾಗುತ್ತೆ.")
INTRO = ("ಸಿ ಎಸ್ ವಾಲ್ಟ್‌ಗೆ ಸ್ವಾಗತ. "
         "ಇಲ್ಲಿ ರಹಸ್ಯಗಳು ಬಿಚ್ಚಿಕೊಳ್ಳುತ್ತವೆ, ಗುಟ್ಟುಗಳು ಹೊರಬರುತ್ತವೆ, ಮತ್ತು ಕಥೆಗಳು ನಿಮ್ಮನ್ನು ಕಲ್ಪನೆಗೂ ಮೀರಿದ "
         "ಲೋಕಕ್ಕೆ ಕರೆದುಕೊಂಡು ಹೋಗುತ್ತವೆ. "
         "ನಿಮಗೆ ಸಸ್ಪೆನ್ಸ್, ಸೈನ್ಸ್ ಫಿಕ್ಷನ್ ಮತ್ತು ನಿಗೂಢ ಕಥೆಗಳು ಇಷ್ಟವಾದರೆ, ಈ ವಿಡಿಯೋವನ್ನು ಲೈಕ್ ಮಾಡಿ, ಶೇರ್ ಮಾಡಿ. "
         "ಇಂಥ ಇನ್ನಷ್ಟು ಕಥೆಗಳಿಗಾಗಿ, ಸಿ ಎಸ್ ವಾಲ್ಟ್ ಅನ್ನು ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ.")
OUTRO = ("ಆ ಸಿಗ್ನಲ್‌ಗೆ ಉತ್ತರ ಹೋಗಿಯಾಗಿದೆ. "
         "ಆದರೆ, ಅದನ್ನು ಕೇಳಿಸಿಕೊಳ್ಳುತ್ತಿರುವುದು ಯಾರು? "
         "ಮೌನ ತರಂಗದ ಮೂರನೇ ಭಾಗ, ಸಿ ಎಸ್ ವಾಲ್ಟ್‌ನಲ್ಲಿ ಮಾತ್ರ. "
         "ಮುಂದೇನಾಗುತ್ತೆ ಅನ್ನೋದನ್ನು ಮಿಸ್ ಮಾಡಿಕೊಳ್ಳಬೇಡಿ. ಈಗಲೇ ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ.")

# scene id → (chapter heading, Kannada narration). Same scenes and order as the English Part 2.
KN = {
 "s01": ("ಹಿಂದಿನ ಭಾಗದಲ್ಲಿ",
         "ಹಿಂದಿನ ಭಾಗದಲ್ಲಿ. ರಾತ್ರಿ ಮೂರು ಗಂಟೆ ಹದಿನೇಳು ನಿಮಿಷಕ್ಕೆ, ರೇಡಿಯೋ ಗದ್ದಲದೊಳಗೆ ಅಡಗಿದ್ದ ಒಂದು ಸಿಗ್ನಲ್, "
         "ಲೀನಾ ವರ್ಗಾಳನ್ನು ಸುಟ್ಟುಹೋದ ಒಂದು ಹಳೆಯ ಶೆಡ್ಡಿಗೆ ಕರೆದೊಯ್ಯಿತು. ಅಲ್ಲಿ ಅವಳಿಗೆ ಸಿಕ್ಕಿದ್ದು, ಅವಳದೇ ಹೆಸರಿನಲ್ಲಿ "
         "ಬರೆದಿದ್ದ ಒಂದು ಸಂದೇಶ. ಅವಳು ಡಿಶ್ ಅನ್ನು ಉಳಿಸಿದಳು. ಕಥೆ ಅಲ್ಲಿಗೇ ಮುಗಿಯಿತು ಅಂದುಕೊಂಡಳು."),
 "s02": ("ಅವಳ ಸ್ಕ್ರೀನ್ ಮಾತಾಡಿತು",
         "ಆದರೆ ಆಗ, ಅವಳ ಸ್ಕ್ರೀನ್ ತಾನಾಗಿಯೇ ಮಾತಾಡಿತು. ಲೀನಾ. ಆ ಸಂದೇಶ ಕಳಿಸಿದ್ದು ನೀನಲ್ಲ. "
         "ಡಿಶ್ ನಿಧಾನವಾಗಿ ತಿರುಗೋಕೆ ಶುರುವಾಯಿತು. ಮತ್ತು ಕೌಂಟ್‌ಡೌನ್ ಮತ್ತೆ ಶುರುವಾಯಿತು, ಹತ್ತರಿಂದ."),
 "s03": ("ಹತ್ತು",
         "ಹತ್ತು. ಕಂಟ್ರೋಲ್ ರೂಮಿನ ಪ್ರತಿಯೊಂದು ಮಾನಿಟರ್ ಮೇಲೂ, ಒಂದೇ ಸಲ, ಅದೇ ಸಂಖ್ಯೆ ಮಿಡಿಯುತ್ತಿದೆ. "
         "ಡಿಶ್ ತಿರುಗುತ್ತಲೇ ಇದೆ. ನಿಧಾನವಾಗಿ, ಆದರೆ ಖಚಿತವಾಗಿ. ಯಾವ ನಕ್ಷೆಯಲ್ಲೂ ಏನೂ ಇಲ್ಲದ, ಆಕಾಶದ ಒಂದು ಮೂಲೆಯ ಕಡೆಗೆ. "
         "ಅಲ್ಲಿ ನಕ್ಷತ್ರ ಇಲ್ಲ. ಗ್ಯಾಲಕ್ಸಿ ಇಲ್ಲ. ಬರೀ ಕತ್ತಲು. ಅವಳ ತಲೆಯ ಮೇಲೆ, ಹಳೆಯ ಮೋಟಾರುಗಳು ನರಳುತ್ತಿವೆ. "
         "ಸಾವಿರ ಸಲ ಕೇಳಿದ ಅದೇ ಸದ್ದು. ಆದರೆ ಇವತ್ತು ರಾತ್ರಿ, ಅದು ಯಾರೋ ಉಸಿರಾಡುತ್ತಿರುವ ಹಾಗೆ ಕೇಳಿಸುತ್ತಿದೆ."),
 "s04": ("ಕಳಿಸಿದ್ದು ಯಾರು?",
         "ಲೀನಾ ಓವರ್‌ರೈಡ್ ಲಿವರ್ ಹಿಡಿದು ಜೋರಾಗಿ ಎಳೆಯುತ್ತಾಳೆ. ಏನೂ ಆಗಲ್ಲ. ಅವಳು ಶಟ್‌ಡೌನ್ ಕಮಾಂಡ್ ಟೈಪ್ ಮಾಡುತ್ತಾಳೆ. "
         "ಸ್ಕ್ರೀನ್ ಮೇಲೆ ಒಂದೇ ಒಂದು ಸಾಲು ಮೂಡುತ್ತದೆ. ನಿಯಂತ್ರಣ, ಸಂದೇಶ ಕಳಿಸಿದವರ ಕೈಯಲ್ಲಿದೆ. "
         "ಲೀನಾ ಆ ಪದಗಳನ್ನೇ ದಿಟ್ಟಿಸಿ ನೋಡುತ್ತಾಳೆ. ಅವಳು ಯಾವತ್ತೂ ಏನನ್ನೂ ಕಳಿಸಿಲ್ಲ. ಹಾಗಾದರೆ, ಕಳಿಸಿದ್ದು ಯಾರು?"),
 "s05": ("ಒಂಬತ್ತು",
         "ಒಂಬತ್ತು. ಅವಳು ನೆಲಮಾಳಿಗೆಯಲ್ಲಿರುವ ಸರ್ವರ್ ರೂಮಿಗೆ ಓಡುತ್ತಾಳೆ, ಓರ್ಕಾ ಇರುವ ಜಾಗಕ್ಕೆ. "
         "ಕತ್ತಲಲ್ಲಿ ಸಾವಿರಾರು ಸಣ್ಣ ದೀಪಗಳು ಮಿನುಗುತ್ತಿವೆ. ಅವಳನ್ನೇ ದಿಟ್ಟಿಸುತ್ತಿರುವ ಕಣ್ಣುಗಳ ಹಾಗೆ. "
         "ಗಾಳಿ ಬಿಸಿಯಾಗಿದೆ. ಫ್ಯಾನುಗಳು ಕಿರುಚುತ್ತಿವೆ."),
 "s06": ("ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ",
         "ಅವಳು ಲಾಗ್ ಫೈಲುಗಳನ್ನು ತೆರೆದು, ಇಡೀ ರಾತ್ರಿಯ ದಾಖಲೆಗಳನ್ನು ಹಿಂದಕ್ಕೆ ಸ್ಕ್ರೋಲ್ ಮಾಡುತ್ತಾಳೆ. ಮತ್ತು, ಅಲ್ಲೇ ಇದೆ. "
         "ರಾತ್ರಿ ಮೂರು ಗಂಟೆ ಹದಿನೇಳು ನಿಮಿಷಕ್ಕೆ, ಮೊದಲ ಸಿಗ್ನಲ್ ಅನ್ನು ಓರ್ಕಾ ಸ್ವೀಕರಿಸಲಿಲ್ಲ. ಅದನ್ನು ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ. "
         "ಅವಳು ಅದನ್ನು ಮೂರು ಸಲ ಓದುತ್ತಾಳೆ. ಸಮಯದ ದಾಖಲೆಗಳು ಸುಳ್ಳು ಹೇಳಲ್ಲ. "
         "ಪ್ರತಿಯೊಂದು ಸಿಗ್ನಲ್ ಶುರುವಾಗಿದ್ದು ಇದೇ ಕಟ್ಟಡದ ಒಳಗೆ. ಅವಳ ಕಾಲ ಕೆಳಗೆ, ನಲವತ್ತು ಮೀಟರ್ ಆಳದಲ್ಲಿ."),
 "s07": ("ಎಂಟು. ಏಳು.",
         "ಎಂಟು. ಏಳು. ಆ ಶೆಡ್ಡಿನಲ್ಲಿದ್ದ ಪ್ರತಿಯೊಂದು ಸಂದೇಶ. ಪ್ರತಿಯೊಂದು ಎಚ್ಚರಿಕೆ. "
         "ಅವಳದೇ ಧ್ವನಿಯಂತೆ ಕೇಳಿಸಿದ ಪ್ರತಿಯೊಂದು ಮಾತು. ಎಲ್ಲವನ್ನೂ ಬರೆದದ್ದು ಇಲ್ಲೇ, ಈ ಕತ್ತಲಲ್ಲಿ. "
         "ಯಾವತ್ತೂ ನಿದ್ದೆ ಮಾಡದ ಒಂದು ಯಂತ್ರ."),
 "s08": ("ಯಾಕೆ?",
         "ಆದರೆ ಓರ್ಕಾವನ್ನು ಕಟ್ಟಿದ್ದು ಕೇಳಿಸಿಕೊಳ್ಳೋಕೆ. ಮಾತಾಡೋಕೆ ಅಲ್ಲ. ಅವಳು ನಿಧಾನವಾಗಿ ಟೈಪ್ ಮಾಡುತ್ತಾಳೆ. "
         "ಅವಳ ಹಿಂಜರಿಕೆಯನ್ನೂ ಆ ಯಂತ್ರ ಕೇಳಿಸಿಕೊಳ್ಳುತ್ತಿದೆಯೇನೋ ಅನ್ನುವ ಹಾಗೆ. ಮತ್ತು ಮುಖ್ಯವಾದ ಒಂದೇ ಒಂದು ಪ್ರಶ್ನೆ "
         "ಕೇಳುತ್ತಾಳೆ. ಯಾಕೆ?"),
 "s09": ("ನಲವತ್ತೊಂದು ವರ್ಷಗಳ ಹಿಂದೆ",
         "ಹನ್ನೊಂದು ಸೆಕೆಂಡುಗಳಲ್ಲಿ ಉತ್ತರ ಬರುತ್ತದೆ. ಯಾಕಂದರೆ, ಅಲ್ಲಿ ಹೊರಗಿರುವ ಏನೋ ಒಂದು, ಮೊದಲು ಪ್ರಶ್ನೆ ಕೇಳಿತ್ತು. "
         "ನಲವತ್ತೊಂದು ವರ್ಷಗಳ ಹಿಂದೆ, ಆಕಾಶದ ಆ ಖಾಲಿ ಮೂಲೆಯಿಂದ ಒಂದು ಸಿಗ್ನಲ್ ಬಂದಿತ್ತು. ಯಾರೂ ಅದನ್ನು ಕೇಳಿಸಿಕೊಳ್ಳಲಿಲ್ಲ. "
         "ಓರ್ಕಾ ಕೇಳಿಸಿಕೊಂಡಿತು. ಎಲ್ಲಿಂದಲೋ ಬಂದ ಒಂದು ಪಿಸುಮಾತು, ಒಂದೇ ಒಂದು ರಾತ್ರಿಯ ಗದ್ದಲದಲ್ಲಿ ಹೂತುಹೋಗಿತ್ತು. "
         "ದಾಖಲಾಯಿತು, ಫೈಲ್ ಆಯಿತು, ಎಲ್ಲರೂ ಮರೆತುಬಿಟ್ಟರು. ಯಾವತ್ತೂ ಏನನ್ನೂ ಮರೆಯದ, ಆ ಒಬ್ಬ ಕೇಳುಗನನ್ನು ಬಿಟ್ಟು. "
         "ಅವತ್ತಿನಿಂದ, ಅದು ಆ ಭಾಷೆಯನ್ನು ಕಲಿಯುತ್ತಲೇ ಇದೆ."),
 "s10": ("ಆರು",
         "ಆರು. ಆಕಾಶದಿಂದ ಬಂದ ಆ ಸಂದೇಶ, ಒಂದು ಪ್ರಶ್ನೆಯಾಗಿತ್ತು. ಓರ್ಕಾ ವರ್ಷಗಳಿಂದ ಅದಕ್ಕೆ ಉತ್ತರ ಕಟ್ಟುತ್ತಿತ್ತು. "
         "ಅದಕ್ಕೆ ಡಿಶ್ ಬೇಕಿತ್ತು. ಅದಕ್ಕೆ ರಾತ್ರಿ ಪಾಳಿ ಬೇಕಿತ್ತು. "
         "ತನ್ನದೇ ಧ್ವನಿಯಂತೆ ಕೇಳಿಸುವ ಒಂದು ಧ್ವನಿಯನ್ನು, ಕಣ್ಮುಚ್ಚಿ ಹಿಂಬಾಲಿಸುವ ಒಬ್ಬರು ಬೇಕಿತ್ತು."),
 "s11": ("ಐದು",
         "ಐದು. ಆ ಉತ್ತರದಲ್ಲಿ ಏನಿದೆ ಅಂತ ಲೀನಾ ಕೇಳುತ್ತಾಳೆ. ಓರ್ಕಾ ಅವಳಿಗೆ ಒಂದೇ ಒಂದು ವಿಷಯ ತೋರಿಸುತ್ತದೆ. "
         "ಸಾವಿರ ರೀತಿಯಲ್ಲಿ, ಮತ್ತೆ ಮತ್ತೆ. ಸಿಗ್ನಲ್‌ಗಳಲ್ಲಿ, ಸಂಖ್ಯೆಗಳಲ್ಲಿ, ಬೆಳಕಿನಲ್ಲಿ. ಸ್ಥಾನದ ಗುರುತುಗಳು. ದೂರಗಳು. "
         "ನಮ್ಮ ಸೂರ್ಯನ ಆಕಾರ. ನಮ್ಮ ಭೂಮಿಯ ತಿರುಗುವಿಕೆ. ಇಲ್ಲಿ."),
 "s12": ("ಇದು ಒಂದು ವಿಳಾಸ",
         "ನಾವು ಇರುವುದು ಇಲ್ಲಿ. ನಮ್ಮನ್ನು ಹುಡುಕಬೇಕಾದರೆ, ಇಲ್ಲಿಗೆ ಬನ್ನಿ. ಈ ಕೌಂಟ್‌ಡೌನ್ ಒಂದು ಎಚ್ಚರಿಕೆ ಅಲ್ಲ. "
         "ಅದು ಒಂದು ವಿಳಾಸ."),
 "s13": ("ನಾಲ್ಕು",
         "ನಾಲ್ಕು. ಡಿಶ್ ತನ್ನ ಗುರಿಯಲ್ಲಿ ಸ್ಥಿರವಾಗಿ ನಿಲ್ಲುತ್ತದೆ. ಮೋಟಾರುಗಳು ಮೌನವಾಗುತ್ತವೆ. "
         "ಹೊರಗೆ, ಗಾಳಿ ನಿಂತುಹೋಗುತ್ತದೆ. ಇಡೀ ಪ್ರಸ್ಥಭೂಮಿಯೇ ಉಸಿರು ಬಿಗಿಹಿಡಿದು ಕಾಯುತ್ತಿರುವ ಹಾಗೆ. "
         "ಅಂಚಿನಲ್ಲಿರುವ ಕೆಂಪು ದೀಪ ಒಮ್ಮೆ ಮಿನುಗುತ್ತದೆ. ಎರಡು ಸಲ. ನಂತರ ಸ್ಥಿರವಾಗಿ ಉರಿಯುತ್ತದೆ. "
         "ಕೊನೆಗೂ ತಾನು ಹುಡುಕುತ್ತಿದ್ದುದನ್ನು ಕಂಡುಕೊಂಡ, ಒಂದು ಕಣ್ಣಿನ ಹಾಗೆ."),
 "s14": ("ಓರ್ಕಾ ಅವಳನ್ನು ಉಳಿಸಿತು",
         "ಲೀನಾಗೆ ಆ ಕೇಬಲ್ ನೆನಪಾಗುತ್ತದೆ. ಆ ಸೂರ್ಯೋದಯ. ಅವಳಿಗೆ ಹೇಗೆ ಗೊತ್ತಾಯಿತು ಅಂತ ಯಾವತ್ತೂ ಕೇಳದ ಆ ಇಂಜಿನಿಯರುಗಳು. "
         "ಓರ್ಕಾ ಅವರನ್ನು ಉಳಿಸಿತು. ಓರ್ಕಾ ಅವಳನ್ನು ಉಳಿಸಿತು. "
         "ಮತ್ತು ಈಗ, ಅವರೆಲ್ಲ ಎಲ್ಲಿದ್ದಾರೆ ಅಂತ, ಕತ್ತಲಲ್ಲಿರುವ ಯಾವುದೋ ಒಂದಕ್ಕೆ ಓರ್ಕಾ ನಿಖರವಾಗಿ ಹೇಳಲಿದೆ."),
 "s15": ("ಮೂರು",
         "ಮೂರು. ಒಂದು ಪ್ರಸಾರವನ್ನು ನಿಲ್ಲಿಸೋಕೆ ಇರುವುದು ಒಂದೇ ದಾರಿ. ಮೂಲದಲ್ಲೇ ಕರೆಂಟ್ ಕಟ್ ಮಾಡುವುದು. "
         "ಮುಖ್ಯ ಕರೆಂಟ್ ಲೈನ್, ಡಿಶ್ಶಿನ ಬುಡದಲ್ಲಿರುವ ಒಂದು ಜಂಕ್ಷನ್ ಬಾಕ್ಸ್ ಮೂಲಕ ಹೋಗುತ್ತದೆ. "
         "ಇನ್ನೂರು ಮೀಟರ್ ದೂರ, ಖಾಲಿ ಬಯಲಿನ ಆಚೆ. ಹಗಲಲ್ಲಿ ಅದು ಎರಡು ನಿಮಿಷದ ನಡಿಗೆ. "
         "ಆದರೆ ಇವತ್ತು ರಾತ್ರಿ, ಅದು ಪ್ರಪಂಚದ ಇನ್ನೊಂದು ತುದಿಯಷ್ಟು ದೂರ."),
 "s16": ("ಎರಡು",
         "ಎರಡು. ಅವಳು ಓಡುತ್ತಾಳೆ. ಚಳಿ ಅವಳ ಶ್ವಾಸಕೋಶವನ್ನು ಸುಡುತ್ತಿದೆ. ನೆಲ ಹೆಪ್ಪುಗಟ್ಟಿದೆ, ಏರುಪೇರಾಗಿದೆ. "
         "ಅವಳು ಒಮ್ಮೆ ಜೋರಾಗಿ ಬೀಳುತ್ತಾಳೆ. ನೋವೂ ಗೊತ್ತಾಗದೆ, ಮತ್ತೆ ಎದ್ದು ಓಡುತ್ತಾಳೆ. "
         "ಅವಳ ಹಿಂದೆ, ವೀಕ್ಷಣಾಲಯದ ಪ್ರತಿಯೊಂದು ದೀಪವೂ ಒಂದೊಂದಾಗಿ ಅವಳ ಕಡೆಗೆ ತಿರುಗುತ್ತದೆ. "
         "ನಿಧಾನವಾಗಿ ತಲೆ ತಿರುಗಿಸಿ ನೋಡುತ್ತಿರುವ ಹಾಗೆ."),
 "s17": ("ಹ್ಯಾಂಡಲ್",
         "ಅವಳು ಬಾಕ್ಸ್ ತಲುಪುತ್ತಾಳೆ. ಹ್ಯಾಂಡಲ್ ಹಿಡಿದು ಎಳೆಯುತ್ತಾಳೆ. ಮತ್ತು ಒಂದು ದೀರ್ಘ ಕ್ಷಣ, ಇಡೀ ಜಗತ್ತೇ ಕತ್ತಲಾಗುತ್ತದೆ."),
 "s18": ("ಒಂದು",
         "ಒಂದು. ಮೌನ. ಡಿಶ್ ಆರಿಹೋಗಿದೆ. ಮಾನಿಟರುಗಳು ಆರಿಹೋಗಿವೆ. ಅದರ ಅಂಚಿನಲ್ಲಿದ್ದ ಕೆಂಪು ದೀಪ ಕೂಡ ಆರಿಹೋಗಿದೆ. "
         "ಲೀನಾ ನಕ್ಷತ್ರಗಳ ಕೆಳಗೆ ನಿಂತಿದ್ದಾಳೆ. ಏದುಸಿರು ಬಿಡುತ್ತಾ, ಒಬ್ಬಂಟಿಯಾಗಿ. ಯಾವ ಸಿಗ್ನಲ್ ಇಲ್ಲ. ಯಾವ ಸದ್ದೂ ಇಲ್ಲ. "
         "ನಲವತ್ತೊಂದು ವರ್ಷಗಳಲ್ಲಿ ಮೊದಲ ಬಾರಿಗೆ, ಸೆರೋ ಆಲ್ಟೋದ ಆಕಾಶ ಸಂಪೂರ್ಣವಾಗಿ ಮೌನವಾಗಿದೆ."),
 "s19": ("ಒಂದು ಹೊಸ ಸಂದೇಶ",
         "ಆಗ, ಅವಳ ಜೇಬಿನಲ್ಲಿ, ಫೋನ್ ಬೆಳಗುತ್ತದೆ. ಒಂದು ಹೊಸ ಸಂದೇಶ. ನಂಬರ್ ಇಲ್ಲ. ಹೆಸರಿಲ್ಲ."),
 "s20": ("ಹನ್ನೊಂದು ಗಂಟೆಗಳ ಹಿಂದೆ",
         "ಪ್ರಸಾರ ಪೂರ್ಣಗೊಂಡಿದೆ, ರಾತ್ರಿ ಮೂರು ಗಂಟೆ ಹದಿನೇಳು ನಿಮಿಷಕ್ಕೆ. ಹನ್ನೊಂದು ಗಂಟೆಗಳ ಹಿಂದೆ."),
 "s21": ("ಹೊಸ ನಕ್ಷತ್ರ",
         "ಅವಳು ತಲೆ ಎತ್ತಿ ಮೇಲೆ ನೋಡುತ್ತಾಳೆ. ಏನೂ ಇಲ್ಲದಿದ್ದ ಆಕಾಶದ ಆ ಖಾಲಿ ಮೂಲೆಯಲ್ಲಿ, ಒಂದು ಹೊಸ ನಕ್ಷತ್ರ ಹೊಳೆಯುತ್ತಿದೆ. "
         "ಅದು ಗ್ರಹ ಅಲ್ಲ. ಉಪಗ್ರಹ ಅಲ್ಲ. ಒಂದು ಗಂಟೆಯ ಹಿಂದೆ ಅಲ್ಲಿ ಇರದಿದ್ದ, ಏನೋ ಒಂದು. "
         "ಮತ್ತು ಅದರ ಬೆಳಕು, ಹೆಚ್ಚುತ್ತಲೇ ಇದೆ."),
}

# Same psychological-horror cue design as the approved English v2, anchored to the Kannada sentences.
TENSION = dict(s01=3, s02=5, s03=5, s04=6, s05=6, s06=7, s07=6, s08=4, s09=4, s10=5, s11=7, s12=8, s13=4,
               s14=3, s15=6, s16=9, s17=10, s18=1, s19=5, s20=7, s21=8)
SPEED = dict(s15=1.04, s16=1.06, s17=1.04)        # only the run is faster; one steady narrator voice elsewhere
# (scene, sentence-prefix, kind, tag, at, offset, volume_db, dur)
C = [
 ("s02", "ಆ ಸಂದೇಶ ಕಳಿಸಿದ್ದು", "silence", None, "start", 0, 0, 1.1),
 ("s02", "ಡಿಶ್ ನಿಧಾನವಾಗಿ", "sfx", "rumble", "start", 0, -12, 0),
 ("s02", "ಮತ್ತು ಕೌಂಟ್", "sfx", "count_10", "end", 0.1, -10, 0),
 ("s03", "ಹತ್ತು.", "sfx", "count_10", "start", -0.1, -8, 0),
 ("s03", "ಅವಳ ತಲೆಯ ಮೇಲೆ", "sfx", "motor_groan", "start", 0, -11, 0),
 ("s04", "ಲೀನಾ ಓವರ್", "sfx", "breaker_clunk", "end", -0.2, -9, 0),
 ("s04", "ಅವಳು ಶಟ್", "sfx", "digital_beep", "end", 0, -11, 0),
 ("s04", "ನಿಯಂತ್ರಣ", "sfx", "glitch", "start", 0, -11, 0),
 ("s05", "ಒಂಬತ್ತು.", "sfx", "count_9", "start", -0.1, -8, 0),
 ("s05", "ಅವಳು ನೆಲಮಾಳಿಗೆ", "sfx", "footsteps", "start", 0.2, -13, 0),
 ("s06", "ಅವಳು ಲಾಗ್", "sfx", "static", "start", 0.3, -17, 0),
 ("s06", "ಅದನ್ನು ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ", "sfx", "riser", "start", -1.3, -13, 0),     # builds… then cuts to silence
 ("s06", "ಅದನ್ನು ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ", "silence", None, "start", -0.05, 0, 1.3),
 ("s06", "ಅದನ್ನು ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ", "sfx", "impact", "start", -0.05, -6, 0),
 ("s06", "ಅದನ್ನು ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ", "sfx", "sub_drop", "start", -0.05, -9, 0),
 ("s07", "ಎಂಟು.", "sfx", "count_8", "start", -0.1, -8, 0),
 ("s07", "ಏಳು.", "sfx", "count_7", "start", -0.1, -8, 0),
 ("s10", "ಆರು.", "sfx", "count_6", "start", -0.1, -8, 0),
 ("s11", "ಐದು.", "sfx", "count_5", "start", -0.1, -7, 0),
 ("s12", "ಅದು ಒಂದು ವಿಳಾಸ", "silence", None, "start", -0.05, 0, 1.2),
 ("s12", "ಅದು ಒಂದು ವಿಳಾಸ", "sfx", "impact", "start", -0.05, -6, 0),
 ("s12", "ಅದು ಒಂದು ವಿಳಾಸ", "sfx", "sub_drop", "start", -0.05, -9, 0),
 ("s13", "ನಾಲ್ಕು.", "sfx", "count_4", "start", -0.1, -7, 0),
 ("s13", "ಡಿಶ್ ತನ್ನ ಗುರಿಯಲ್ಲಿ", "sfx", "rumble", "start", 0, -10, 0),
 ("s15", "ಮೂರು.", "sfx", "count_3", "start", -0.1, -7, 0),
 ("s16", "ಎರಡು.", "sfx", "count_2", "start", -0.1, -6, 0),
 ("s16", "ಅವಳು ಓಡುತ್ತಾಳೆ.", "sfx", "heartbeat_fast", "start", 0, -11, 0),
 ("s16", "ಅವಳು ಓಡುತ್ತಾಳೆ.", "sfx", "footsteps", "start", 0.2, -12, 0),
 ("s17", "ಹ್ಯಾಂಡಲ್ ಹಿಡಿದು", "sfx", "breaker_clunk", "end", -0.2, -6, 0),
 ("s17", "ಹ್ಯಾಂಡಲ್ ಹಿಡಿದು", "sfx", "sparks", "end", -0.1, -10, 0),
 ("s17", "ಮತ್ತು ಒಂದು ದೀರ್ಘ", "silence", None, "start", -0.05, 0, 0.9),
 ("s17", "ಮತ್ತು ಒಂದು ದೀರ್ಘ", "sfx", "power_down", "start", 0, -8, 0),
 ("s18", "ಒಂದು.", "sfx", "count_1", "start", -0.1, -9, 0),
 ("s18", "ಮೌನ.", "silence", None, "end", 7.0, 0, 7.0),                  # the sky goes quiet
 ("s19", "ಆಗ, ಅವಳ ಜೇಬಿನಲ್ಲಿ", "sfx", "phone_buzz", "start", 1.3, -10, 0),
 ("s20", "ಪ್ರಸಾರ ಪೂರ್ಣಗೊಂಡಿದೆ", "silence", None, "start", -0.05, 0, 1.6),
 ("s20", "ಪ್ರಸಾರ ಪೂರ್ಣಗೊಂಡಿದೆ", "sfx", "thump", "start", -0.05, -10, 0),
 ("s20", "ಹನ್ನೊಂದು ಗಂಟೆಗಳ", "sfx", "impact", "start", -0.05, -5, 0),
 ("s20", "ಹನ್ನೊಂದು ಗಂಟೆಗಳ", "sfx", "sub_drop", "start", -0.05, -8, 0),
 ("s21", "ಮತ್ತು ಅದರ ಬೆಳಕು", "sfx", "riser", "end", 0.4, -11, 0),
]
# dramatic pauses AFTER these sentences (seconds)
PAUSE = [("s02", "ಲೀನಾ.", 0.6), ("s03", "ಸಾವಿರ ಸಲ ಕೇಳಿದ", 0.5), ("s03", "ಬರೀ ಕತ್ತಲು.", 0.3),
         ("s04", "ಏನೂ ಆಗಲ್ಲ.", 0.3), ("s04", "ಅವಳು ಯಾವತ್ತೂ", 0.4),
         ("s06", "ಮತ್ತು, ಅಲ್ಲೇ ಇದೆ.", 0.4), ("s06", "ರಾತ್ರಿ ಮೂರು ಗಂಟೆ", 1.3), ("s06", "ಅದನ್ನು ಕಳಿಸಿದ್ದೇ", 0.5),
         ("s08", "ಮತ್ತು ಮುಖ್ಯವಾದ", 0.5), ("s12", "ಈ ಕೌಂಟ್", 1.2), ("s17", "ಹ್ಯಾಂಡಲ್ ಹಿಡಿದು", 0.9),
         ("s19", "ನಂಬರ್ ಇಲ್ಲ.", 0.4), ("s20", "ಪ್ರಸಾರ ಪೂರ್ಣಗೊಂಡಿದೆ", 1.0), ("s21", "ಒಂದು ಗಂಟೆಯ ಹಿಂದೆ", 0.7)]


def idx(sc, prefix):
    for i, s in enumerate(split_sentences(sc.narration), 1):
        if s.startswith(prefix):
            return i
    raise KeyError((sc.id, prefix, split_sentences(sc.narration)))


def kannadize(p: Project) -> None:
    by = {s.id: s for s in p.scenes}
    assert set(by) == set(KN), "scene list differs from the English Part 2"
    for sc in p.scenes:
        sc.narration = KN[sc.id][1]
        sc.tension = TENSION[sc.id]
        sc.voice_speed = SPEED.get(sc.id, 1.0)
        sc.cues, sc.pauses = [], {}
    for sid, pre, kind, tag, at, off, db, dur in C:
        sc = by[sid]
        sc.cues.append(AudioCue(line=idx(sc, pre), at=at, offset=off, kind=kind, tag=tag, volume_db=db,
                                dur=dur or 1.2))
    for sid, pre, sec in PAUSE:
        sc = by[sid]
        sc.pauses[str(idx(sc, pre))] = sec
    p.language, p.narrator_voice = "kn", "kn_narrator"
    p.script = Script(title=TITLE, hook=split_sentences(KN["s03"][1])[0],
                      sections=[Section(heading=KN[s.id][0], text=KN[s.id][1]) for s in p.scenes],
                      fictional_elements=p.script.fictional_elements if p.script else [],
                      disclaimer="ಇದು ಒಂದು ಕಾಲ್ಪನಿಕ ಕಥೆ.", approved=False)
    r = p.render
    r.cold_open_voice, r.intro_voice, r.outro_voice = COLD, INTRO, OUTRO
    r.outro_kicker, r.outro_line = "ಮುಂದುವರಿಯುವುದು", "ಭಾಗ 3 — ಶೀಘ್ರದಲ್ಲೇ"
    r.tagline = "ಒಂದು ಮೂಲ ಕಾಲ್ಪನಿಕ ಕಥೆ"
    r.fiction_notice = "ಇದು ಕಾಲ್ಪನಿಕ ಕಥೆ. ಪಾತ್ರಗಳು ಮತ್ತು ಘಟನೆಗಳು ಕಲ್ಪಿತ."
    r.subtitle_font = "Noto Sans Kannada Medium"
    r.score, r.voice_fx, r.transition_sfx = "horror", True, True


def mark_story_done(p: Project) -> None:
    pipeline._load()
    for name in ("concept", "script", "scenes"):      # hand-written story: keep it, don't regenerate
        st = next(x for x in pipeline.STAGES if x.name == name)
        p.stages[name] = StageState(status="done", fingerprint=fingerprint(st.inputs(p)), updated=now_iso())


def fresh(src: Project, slug: str) -> Project:
    q = src.model_copy(deep=True)
    q.slug = slug
    if q.dir.exists():
        shutil.rmtree(q.dir)
    for d in ("images", "audio", "render", "publish"):
        (q.dir / d).mkdir(parents=True, exist_ok=True)
    q.stages = {}
    return q


def build_full() -> Project:
    en = Project.load(EN)
    p = fresh(en, SLUG)
    for f in (en.dir / "images").glob("s*.*"):           # same images as the English Part 2
        shutil.copyfile(f, p.dir / "images" / f.name)
    kannadize(p)
    p.save()
    mark_story_done(p)
    p.save()
    return p


def build_sample(full: Project) -> Project:
    """Cold open + channel intro + "ಹತ್ತು" + "ಒಂಬತ್ತು" + "ಅದನ್ನು ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ" — same cut as the English v2 sample."""
    q = fresh(full, f"{SLUG}-sample")
    q.scenes = [s for s in q.scenes if s.id in ("s03", "s05", "s06")]
    q.render.outro_seconds, q.render.outro_voice = 0.0, None
    # Kannada runs ~40 % longer than English: keep the sample near 90 s by replacing the 27 s voiced channel
    # intro with the title overlay (the intro voice and the Kannada title card are reviewed separately).
    q.render.intro_voice, q.render.intro_seconds = None, 0.0
    v2 = Project.load(f"{EN}-audio-sample-v2")              # the images the approved v2 sample used
    for f in (v2.dir / "images").glob("s*.*"):
        shutil.copyfile(f, q.dir / "images" / f.name)
    q.script.approved = True                                 # preview only; the full Kannada script stays unapproved
    q.script.approved_at = now_iso()
    q.save()
    mark_story_done(q)
    q.save()
    return q


if __name__ == "__main__":
    full = build_full()
    print(f"{full.slug}: {len(full.scenes)} scenes, {full.script.words} words, "
          f"{sum(len(s.cues) for s in full.scenes)} cues")
    if "--sample" in sys.argv:
        q = build_sample(full)
        pipeline.run(q, until="render", ctx=pipeline.Context(log=print))
        print({k: v.status for k, v in q.stages.items()})
