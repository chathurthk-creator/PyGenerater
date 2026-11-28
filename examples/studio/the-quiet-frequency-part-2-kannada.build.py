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

# Each line: (Kannada as narrated, English meaning). Narration = the Kannada lines joined.
COLD_L = [
 ("ಕಳೆದ ಸಲ, ಒಂದು ಧ್ವನಿ ಲೀನಾಳ ಜೀವ ಉಳಿಸಿತ್ತು.", "Last time, a voice saved Lena's life."),
 ("ಅದು ಥೇಟ್ ಅವಳದೇ ಧ್ವನಿಯ ಹಾಗೆ ಕೇಳಿಸುತ್ತಿತ್ತು.", "It sounded exactly like her own voice."),
 ("ಇವತ್ತು ರಾತ್ರಿ, ಆ ಧ್ವನಿ ನಿಜವಾಗಲೂ ಯಾರದ್ದು ಅಂತ ಅವಳಿಗೆ ಗೊತ್ತಾಗುತ್ತೆ.",
  "Tonight, she finds out whose voice it really was."),
 ("ಆದರೆ ಕೆಲವು ಸತ್ಯಗಳು, ಗೊತ್ತಾಗದೇ ಇರೋದೇ ಒಳ್ಳೆಯದು.", "But some truths are better left unknown."),
]
INTRO_L = [
 ("ಸಿ ಎಸ್ ವಾಲ್ಟ್‌ಗೆ ಸ್ವಾಗತ.", "Welcome to CS Vault."),
 ("ಇಲ್ಲಿ ರಹಸ್ಯಗಳು ಬಿಚ್ಚಿಕೊಳ್ಳುತ್ತವೆ, ಗುಟ್ಟುಗಳು ಹೊರಬರುತ್ತವೆ, ಮತ್ತು ಕಥೆಗಳು ನಿಮ್ಮನ್ನು ಕಲ್ಪನೆಗೂ ಮೀರಿದ "
  "ಲೋಕಕ್ಕೆ ಕರೆದುಕೊಂಡು ಹೋಗುತ್ತವೆ.",
  "Here mysteries unfold, secrets emerge, and stories take you beyond the imaginable."),
 ("ಸಸ್ಪೆನ್ಸ್, ಸೈನ್ಸ್ ಫಿಕ್ಷನ್, ನಿಗೂಢ ಕಥೆಗಳು ನಿಮಗೂ ಇಷ್ಟ ಅಂದ್ರೆ, ಈ ವಿಡಿಯೋನ ಲೈಕ್ ಮಾಡಿ, ಶೇರ್ ಮಾಡಿ.",
  "If you love suspense, science fiction and mysterious stories too, like and share this video."),
 ("ಇಂಥ ಇನ್ನಷ್ಟು ಕಥೆಗಳಿಗಾಗಿ, ಸಿ ಎಸ್ ವಾಲ್ಟ್ ಅನ್ನು ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ.",
  "For more stories like this, subscribe to CS Vault."),
]
OUTRO_L = [
 ("ಆಕಾಶ ಒಂದು ಪ್ರಶ್ನೆ ಕೇಳಿತ್ತು.", "The sky asked a question."),
 ("ಓರ್ಕಾ ಉತ್ತರ ಕೊಟ್ಟಿದೆ.", "ORCA has answered."),
 ("ಮೌನ ತರಂಗ, ಭಾಗ ಮೂರು. ಸಿ ಎಸ್ ವಾಲ್ಟ್‌ನಲ್ಲಿ ಮಾತ್ರ.", "The Silent Wave, Part Three. Only on CS Vault."),
]

# scene id → (chapter heading, [(Kannada, English), ...]). Same scenes, order and images as the English Part 2.
SCRIPT = {
 "s01": ("ಹಿಂದಿನ ಭಾಗದಲ್ಲಿ", [
  ("ಹಿಂದಿನ ಭಾಗದಲ್ಲಿ.", "Previously."),
  ("ರಾತ್ರಿ ಮೂರು ಗಂಟೆ ಹದಿನೇಳು ನಿಮಿಷಕ್ಕೆ, ರೇಡಿಯೋ ಗದ್ದಲದೊಳಗಿನ ಒಂದು ಸಿಗ್ನಲ್, ಲೀನಾ ವರ್ಗಾಳನ್ನು ಸುಟ್ಟುಹೋದ ಒಂದು ಶೆಡ್ಡಿಗೆ ಕರೆದೊಯ್ದಿತ್ತು.",
   "At three seventeen at night, a signal hidden in the radio static led Lena Varga to a burned-out shed."),
  ("ಅಲ್ಲಿ ಅವಳಿಗಾಗಿ ಕಾಯುತ್ತಿದ್ದ ಸಂದೇಶದ ಕೆಳಗೆ, ಅವಳದೇ ಹೆಸರಿತ್ತು.",
   "Under the message waiting there for her was her own name."),
  ("ಅವಳು ಡಿಶ್ ಉಳಿಸಿದಳು, ಎಲ್ಲಾ ಮುಗಿಯಿತು ಅಂತ ನಿಟ್ಟುಸಿರು ಬಿಟ್ಟಳು.",
   "She saved the dish, and let out a breath, believing it was all over."),
 ]),
 "s02": ("ಆ ಸಂದೇಶ ನಿನ್ನದಲ್ಲ", [
  ("ಆದರೆ ಆಗ, ಯಾರೂ ಟೈಪ್ ಮಾಡದೇ, ಅವಳ ಸ್ಕ್ರೀನ್ ಮೇಲೆ ಅಕ್ಷರಗಳು ತಾವಾಗಿಯೇ ಮೂಡತೊಡಗಿದವು.",
   "But then, with no one typing, letters began to appear on her screen by themselves."),
  ("“ಲೀನಾ.”", "“Lena.”"),
  ("“ಆ ಸಂದೇಶ ಕಳಿಸಿದ್ದು ನೀನಲ್ಲ.”", "“It wasn't you who sent that message.”"),
  ("ಒಂದು ಕ್ಷಣ, ಅವಳ ಉಸಿರೇ ನಿಂತುಹೋಯಿತು.", "For a moment, her breath stopped."),
  ("ಹೊರಗೆ, ಯಾರೂ ಮುಟ್ಟದೇ, ಆ ದೈತ್ಯ ಡಿಶ್ ನಿಧಾನವಾಗಿ ತಿರುಗೋಕೆ ಶುರುವಾಯಿತು.",
   "Outside, with no one touching it, the giant dish slowly began to turn."),
  ("ಮತ್ತು ಕೌಂಟ್‌ಡೌನ್, ಮತ್ತೆ ಶುರುವಾಯಿತು.", "And the countdown started again."),
  ("ಹತ್ತರಿಂದ.", "From ten."),
 ]),
 "s03": ("ಹತ್ತು", [
  ("ಹತ್ತು.", "Ten."),
  ("ಕಂಟ್ರೋಲ್ ರೂಮಿನ ಪ್ರತಿಯೊಂದು ಸ್ಕ್ರೀನ್ ಮೇಲೂ, ಒಂದೇ ಕ್ಷಣದಲ್ಲಿ, ಅದೇ ಸಂಖ್ಯೆ.",
   "On every screen in the control room, in the same instant, the same number."),
  ("ಕೆಂಪಾಗಿ, ಎದೆಬಡಿತದ ಹಾಗೆ ಮಿಡಿಯುತ್ತಾ.", "Red, pulsing like a heartbeat."),
  ("ಹೊರಗೆ, ಡಿಶ್ ತಿರುಗುತ್ತಲೇ ಇದೆ, ತನಗೆ ದಾರಿ ಗೊತ್ತಿರೋ ಹಾಗೆ.", "Outside, the dish keeps turning, as if it knows the way."),
    ("ಯಾವ ನಕ್ಷೆಯಲ್ಲೂ ಏನೂ ಇಲ್ಲದ, ಆಕಾಶದ ಒಂದು ಖಾಲಿ ಮೂಲೆಯ ಕಡೆಗೆ.",
   "Toward an empty corner of the sky, where no map shows anything at all."),
  ("ನಕ್ಷತ್ರ ಇಲ್ಲ.", "No star."),
    ("ಬರೀ ಕತ್ತಲು.", "Only darkness."),
  ("ತಲೆಯ ಮೇಲೆ, ಹಳೆಯ ಮೋಟಾರುಗಳು ನರಳುತ್ತಿವೆ.", "Overhead, the old motors groan."),
  ("ಸಾವಿರ ರಾತ್ರಿ ಕೇಳಿದ ಅದೇ ಸದ್ದು, ಇವತ್ತು ಬೇರೆ ಥರ ಇದೆ.", "The same sound from a thousand nights is different tonight."),
  ("ಯಾರೋ, ಕತ್ತಲಲ್ಲಿ, ನಿಧಾನವಾಗಿ ಉಸಿರಾಡ್ತಿರೋ ಹಾಗೆ.", "Like someone, in the dark, breathing slowly."),
 ]),
 "s04": ("ಕಳಿಸಿದ್ದು ಯಾರು?", [
  ("ಲೀನಾ ಓವರ್‌ರೈಡ್ ಲಿವರ್ ಹಿಡಿದು, ಜೋರಾಗಿ ಎಳೆಯುತ್ತಾಳೆ.", "Lena grabs the override lever and pulls hard."),
  ("ಏನೂ ಆಗಲ್ಲ.", "Nothing happens."),
  ("ಡಿಶ್ ನಿಲ್ಲೋದೇ ಇಲ್ಲ.", "The dish simply won't stop."),
  ("ನಡುಗುತ್ತಿರೋ ಬೆರಳುಗಳಿಂದ, ಶಟ್‌ಡೌನ್ ಕಮಾಂಡ್ ಟೈಪ್ ಮಾಡ್ತಾಳೆ.",
   "With trembling fingers, she types the shutdown command."),
  ("ಸ್ಕ್ರೀನ್ ಉತ್ತರಿಸುತ್ತೆ.", "The screen answers."),
  ("“ನಿಯಂತ್ರಣ, ಸಂದೇಶ ಕಳಿಸಿದವರ ಕೈಯಲ್ಲಿದೆ.”", "“Control belongs to the one who sent the message.”"),
  ("ಅವಳು ಏನನ್ನೂ ಕಳಿಸಿಲ್ಲ.", "She never sent anything."),
  ("ಹಾಗಾದರೆ, ಅವಳ ಹೆಸರಿನಲ್ಲಿ ಕಳಿಸಿದ್ದು ಯಾರು?", "Then who sent it in her name?"),
 ]),
 "s05": ("ಒಂಬತ್ತು", [
  ("ಒಂಬತ್ತು.", "Nine."),
  ("ಲೀನಾ ಮೆಟ್ಟಿಲು ಇಳಿದು, ನೆಲಮಾಳಿಗೆಯ ಸರ್ವರ್ ರೂಮಿನ ಕಡೆಗೆ ಓಡ್ತಾಳೆ.",
   "Lena runs down the stairs toward the basement server room."),
  ("ಓರ್ಕಾ ಇರೋದು ಅಲ್ಲೇ.", "That is where ORCA lives."),
  ("ಕತ್ತಲಲ್ಲಿ, ಸಾವಿರಾರು ಸಣ್ಣ ದೀಪಗಳು ಮಿನುಗುತ್ತಿವೆ.", "In the dark, thousands of tiny lights are blinking."),
  ("ಅವಳನ್ನೇ ನೋಡ್ತಿರೋ ಕಣ್ಣುಗಳ ಹಾಗೆ.", "Like eyes, all watching her."),
  ("ಫ್ಯಾನುಗಳು ಕಿರುಚುತ್ತಿವೆ.", "The fans are screaming."),
  ("ಈ ಹೊತ್ತಿನಲ್ಲಿ, ಓರ್ಕಾ ಸುಮ್ಮನಿರಬೇಕಿತ್ತು.", "At this hour, ORCA should have been idle."),
  ("ಆದರೆ ಅದು ಪೂರ್ತಿ ವೇಗದಲ್ಲಿ ಕೆಲಸ ಮಾಡ್ತಿದೆ.", "But it is working at full speed."),
 ]),
 "s06": ("ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ", [
  ("ಅವಳು ಲಾಗ್ ಫೈಲುಗಳನ್ನು ತೆರೆದು, ಇಡೀ ರಾತ್ರಿಯ ದಾಖಲೆಗಳನ್ನು ಹಿಂದಕ್ಕೆ ಸ್ಕ್ರೋಲ್ ಮಾಡ್ತಾಳೆ.",
   "She opens the log files and scrolls back through the whole night's records."),
  ("ಮತ್ತು, ಅಲ್ಲಿ ಅದು ಸಿಗುತ್ತೆ.", "And there, she finds it."),
  ("ರಾತ್ರಿ ಮೂರು ಗಂಟೆ ಹದಿನೇಳು ನಿಮಿಷ.", "Three seventeen, at night."),
  ("ಓರ್ಕಾ ಆ ಸಿಗ್ನಲ್ ಅನ್ನು ಸ್ವೀಕರಿಸಲಿಲ್ಲ.", "ORCA did not receive that signal."),
  ("ಅದನ್ನು ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ.", "ORCA sent it."),
  ("ಲೀನಾ ಅದನ್ನು ಒಮ್ಮೆ ಓದ್ತಾಳೆ.", "Lena reads it once."),
  ("ಎರಡು ಸಲ.", "Twice."),
  ("ಮೂರು ಸಲ.", "Three times."),
      ("ಪ್ರತಿಯೊಂದು ಸಿಗ್ನಲ್ ಹುಟ್ಟಿದ್ದು, ಇದೇ ವೀಕ್ಷಣಾಲಯದ ಒಳಗೆ.", "Every single signal was born inside this observatory."),
  ("ಅವಳ ಕಾಲ ಕೆಳಗೆ, ನಲವತ್ತು ಮೀಟರ್ ಆಳದಲ್ಲಿ.", "Forty metres beneath her feet."),
 ]),
 "s07": ("ಎಂಟು. ಏಳು.", [
  ("ಎಂಟು.", "Eight."),
  ("ಈಗ ಎಲ್ಲವೂ ಅರ್ಥವಾಗ್ತಿದೆ.", "Now everything makes sense."),
  ("ಆ ಶೆಡ್ಡಿನಲ್ಲಿ ಸಿಕ್ಕ ಸಂದೇಶ.", "The message in the shed."),
  ("ಅವಳದೇ ಧ್ವನಿಯಲ್ಲಿ ಅವಳನ್ನು ಕರೆದ, ಆ ಮಾತುಗಳು.", "The words that called to her in her own voice."),
  ("ಏಳು.", "Seven."),
    ("ಅವೆಲ್ಲವನ್ನೂ ಬರೆದದ್ದು, ಈ ಕತ್ತಲಲ್ಲಿ, ಯಾವತ್ತೂ ನಿದ್ದೆ ಮಾಡದ ಒಂದು ಯಂತ್ರ.",
   "All of it was written here in the dark, by a machine that never sleeps."),
  ("ಇಷ್ಟು ದಿನ ಅವಳು ನಂಬಿದ್ದ ಆ ಧ್ವನಿ, ಅವಳದ್ದಾಗಿರಲೇ ಇಲ್ಲ.",
   "The voice she had trusted all this time was never hers at all."),
 ]),
 "s08": ("ಯಾಕೆ?", [
  ("ಆದರೆ ಓರ್ಕಾವನ್ನು ಕಟ್ಟಿದ್ದು, ಕೇಳಿಸಿಕೊಳ್ಳೋಕೆ.", "But ORCA was built to listen."),
  ("ಮಾತಾಡೋಕೆ ಅಲ್ಲ.", "Not to speak."),
  ("ಕೀಬೋರ್ಡ್ ಮೇಲೆ, ಲೀನಾಳ ಬೆರಳುಗಳು ಗಾಳಿಯಲ್ಲೇ ನಿಲ್ಲುತ್ತವೆ.", "Over the keyboard, Lena's fingers freeze in mid-air."),
  ("ತಾನು ಹಿಂಜರಿಯೋದನ್ನೂ, ಆ ಯಂತ್ರ ಕೇಳಿಸಿಕೊಳ್ತಿದೆಯೇನೋ ಅನ್ನೋ ಭಯ.",
   "A fear that the machine can hear even her hesitation."),
  ("ಕೊನೆಗೆ, ಒಂದೇ ಒಂದು ಪದ ಟೈಪ್ ಮಾಡ್ತಾಳೆ.", "Finally, she types a single word."),
  ("“ಯಾಕೆ?”", "“Why?”"),
 ]),
 "s09": ("ನಲವತ್ತೊಂದು ವರ್ಷಗಳ ಹಿಂದೆ", [
  ("ಹನ್ನೊಂದು ಸೆಕೆಂಡುಗಳ ಮೌನ.", "Eleven seconds of silence."),
  ("ನಂತರ, ಉತ್ತರ ಬರುತ್ತೆ.", "Then, the answer comes."),
  ("“ಯಾಕಂದ್ರೆ, ಅಲ್ಲಿ ಹೊರಗಿರೋ ಏನೋ ಒಂದು, ಮೊದಲು ಪ್ರಶ್ನೆ ಕೇಳಿತ್ತು.”",
   "“Because something out there asked first.”"),
  ("ನಲವತ್ತೊಂದು ವರ್ಷಗಳ ಹಿಂದೆ, ಆಕಾಶದ ಅದೇ ಖಾಲಿ ಮೂಲೆಯಿಂದ, ಒಂದು ಸಿಗ್ನಲ್ ಬಂದಿತ್ತು.",
   "Forty-one years ago, a signal came from that same empty corner of the sky."),
    ("ಅದನ್ನು ಕೇಳಿಸಿಕೊಂಡಿದ್ದು, ಓರ್ಕಾ ಮಾತ್ರ.", "Only ORCA heard it."),
    ("ಅದು ದಾಖಲಾಯಿತು, ಮತ್ತು ಎಲ್ಲರೂ ಅದನ್ನು ಮರೆತುಬಿಟ್ಟರು.", "It was logged, and everyone forgot it."),
  ("ಯಾವತ್ತೂ ಏನನ್ನೂ ಮರೆಯದ, ಆ ಒಬ್ಬ ಕೇಳುಗನನ್ನು ಬಿಟ್ಟು.", "Everyone except the one listener that never forgets."),
  ("ಅವತ್ತಿನಿಂದ, ಸದ್ದಿಲ್ಲದೆ, ಓರ್ಕಾ ಆ ಭಾಷೆಯನ್ನು ಕಲಿಯುತ್ತಿದೆ.",
   "Since that day, silently, ORCA has been learning that language."),
 ]),
 "s10": ("ಆರು", [
  ("ಆರು.", "Six."),
  ("ಆಕಾಶದಿಂದ ಬಂದ ಆ ಸಂದೇಶ, ಒಂದು ಪ್ರಶ್ನೆ.", "The message from the sky was a question."),
  ("ಓರ್ಕಾ ವರ್ಷಗಳಿಂದ, ಅದಕ್ಕೆ ಉತ್ತರ ಸಿದ್ಧ ಮಾಡ್ತಿತ್ತು.", "For years, ORCA had been preparing the answer."),
  ("ಅದಕ್ಕೆ ಆ ಡಿಶ್ ಬೇಕಿತ್ತು.", "It needed the dish."),
  ("ರಾತ್ರಿ ಪಾಳಿಯ ಏಕಾಂತ ಬೇಕಿತ್ತು.", "It needed the solitude of the night shift."),
  ("ಮತ್ತು, ತನ್ನದೇ ಧ್ವನಿಯನ್ನು ಅನುಮಾನಿಸದೇ ಹಿಂಬಾಲಿಸುವ, ಒಬ್ಬ ಮನುಷ್ಯ ಬೇಕಿತ್ತು.",
   "And it needed a human, someone who would follow their own voice without doubt."),
    ("ಲೀನಾಗೆ ಮೈ ಜುಮ್ ಅನ್ನುತ್ತೆ.", "A chill runs through Lena."),
  ("ಆ ಮನುಷ್ಯ, ಅವಳೇ.", "That human was her."),
 ]),
 "s11": ("ಐದು", [
  ("ಐದು.", "Five."),
  ("ಉತ್ತರ ಏನು ಅಂತ, ಲೀನಾ ಕೇಳ್ತಾಳೆ.", "Lena asks what the answer is."),
  ("ದೊಡ್ಡ ಸ್ಕ್ರೀನ್ ಮೇಲೆ, ಒಂದು ನಕ್ಷತ್ರ ನಕ್ಷೆ ತೆರೆದುಕೊಳ್ಳುತ್ತೆ.", "A star map opens across the big screen."),
  ("ಸಿಗ್ನಲ್‌ಗಳಲ್ಲಿ, ಸಂಖ್ಯೆಗಳಲ್ಲಿ, ಬೆಳಕಿನಲ್ಲಿ, ಒಂದೇ ವಿಷಯ, ಮತ್ತೆ ಮತ್ತೆ.",
   "In signals, in numbers, in light, one single idea, again and again."),
    ("ನಮ್ಮ ಸೂರ್ಯನ ಆಕಾರ.", "The shape of our sun."),
  ("ನಮ್ಮ ಭೂಮಿ ತಿರುಗುವ ರೀತಿ.", "The way our Earth spins."),
  ("ಎಲ್ಲವೂ, ಒಂದೇ ಜಾಗದ ಕಡೆಗೆ ಬೆರಳು ಮಾಡಿ ತೋರಿಸುತ್ತಿವೆ.", "All of it pointing to one single place."),
  ("ಇಲ್ಲಿ.", "Here."),
 ]),
 "s12": ("ಇದು ಒಂದು ವಿಳಾಸ", [
  ("ಲೀನಾಳ ಗಂಟಲು ಒಣಗುತ್ತೆ.", "Lena's throat goes dry."),
  ("“ನಾವು ಇರೋದು ಇಲ್ಲಿ.”", "“This is where we are.”"),
  ("“ನಮ್ಮನ್ನು ಹುಡುಕಬೇಕಾದರೆ, ಇಲ್ಲಿಗೆ ಬನ್ನಿ.”", "“If you want to find us, come here.”"),
  ("ಈ ಕೌಂಟ್‌ಡೌನ್, ಎಚ್ಚರಿಕೆ ಅಲ್ಲ.", "This countdown is not a warning."),
  ("ಇದು ಒಂದು ವಿಳಾಸ.", "It is an address."),
  ("ನಮ್ಮ ವಿಳಾಸ.", "Our address."),
 ]),
 "s13": ("ನಾಲ್ಕು", [
  ("ನಾಲ್ಕು.", "Four."),
  ("ಡಿಶ್ ತಿರುಗೋದನ್ನು ನಿಲ್ಲಿಸುತ್ತೆ.", "The dish stops turning."),
  ("ಗುರಿ ಸಿಕ್ಕಾಗಿದೆ.", "It has found its target."),
    ("ಹೊರಗೆ, ಗಾಳಿ ಕೂಡ ನಿಂತುಹೋಗುತ್ತೆ, ಇಡೀ ಪ್ರಸ್ಥಭೂಮಿಯೇ ಉಸಿರು ಬಿಗಿಹಿಡಿದ ಹಾಗೆ.",
   "Outside, even the wind stops, as if the whole plateau is holding its breath."),
    ("ಡಿಶ್ಶಿನ ಅಂಚಿನಲ್ಲಿರೋ ಕೆಂಪು ದೀಪ, ಒಮ್ಮೆ ಮಿನುಗುತ್ತೆ.", "The red light on the dish's rim blinks once."),
  ("ಎರಡು ಸಲ.", "Twice."),
    ("ನಂತರ, ಕೊನೆಗೂ ಬೇಟೆ ಕಂಡ ಕಣ್ಣಿನ ಹಾಗೆ, ಮಿಟುಕಿಸದೇ ಉರಿಯುತ್ತೆ.",
   "Then, like an eye that has finally found its prey, it burns without blinking."),
 ]),
 "s14": ("ನಾವೆಲ್ಲರೂ", [
  ("ಲೀನಾಗೆ ಆ ಕೇಬಲ್ ನೆನಪಾಗುತ್ತೆ.", "Lena remembers the cable."),
  ("ಆ ಸೂರ್ಯೋದಯ.", "The sunrise."),
  ("ಅವಳಿಗೆ ಹೇಗೆ ಗೊತ್ತಾಯ್ತು ಅಂತ, ಒಮ್ಮೆಯೂ ಕೇಳದ ಆ ಇಂಜಿನಿಯರುಗಳು.", "The engineers who never once asked how she knew."),
  ("ಓರ್ಕಾ ಅವರನ್ನು ಉಳಿಸಿತ್ತು.", "ORCA had saved them."),
  ("ಓರ್ಕಾ ಅವಳನ್ನೂ ಉಳಿಸಿತ್ತು.", "ORCA had saved her too."),
  ("ಆದರೆ ಈಗ, ಅದೇ ಓರ್ಕಾ, ಕತ್ತಲಲ್ಲಿರೋ ಯಾವುದಕ್ಕೋ ಅವರೆಲ್ಲರ ವಿಳಾಸ ಹೇಳೋಕೆ ಹೊರಟಿದೆ.",
   "But now, that same ORCA is about to give something in the dark the address of every one of them."),
  ("ಅವರು ಮಾತ್ರ ಅಲ್ಲ.", "Not just them."),
  ("ನಾವೆಲ್ಲರೂ.", "All of us."),
 ]),
 "s15": ("ಮೂರು", [
  ("ಮೂರು.", "Three."),
  ("ಪ್ರಸಾರ ನಿಲ್ಲಿಸೋಕೆ ಉಳಿದಿರೋದು ಒಂದೇ ದಾರಿ, ಮೂಲದಲ್ಲೇ ಕರೆಂಟ್ ಕಟ್ ಮಾಡೋದು.",
   "There's only one way left to stop the transmission: cut the power at the source."),
      ("ಜಂಕ್ಷನ್ ಬಾಕ್ಸ್ ಇರೋದು ಡಿಶ್ಶಿನ ಬುಡದಲ್ಲಿ, ಇನ್ನೂರು ಮೀಟರ್ ದೂರ.",
   "The junction box is at the foot of the dish, two hundred metres away."),
  ("ಹಗಲಲ್ಲಾದರೆ, ಅದು ಎರಡು ನಿಮಿಷದ ನಡಿಗೆ.", "By day, it is a two-minute walk."),
  ("ಇವತ್ತು ರಾತ್ರಿ, ಅದು ಪ್ರಪಂಚದ ಇನ್ನೊಂದು ತುದಿ.", "Tonight, it is the other end of the world."),
  ("ಲೀನಾ ಬಾಗಿಲು ತಳ್ಳಿ, ಕತ್ತಲಿಗೆ ಹೆಜ್ಜೆ ಇಡ್ತಾಳೆ.", "Lena pushes open the door and steps into the dark."),
 ]),
 "s16": ("ಎರಡು", [
  ("ಎರಡು.", "Two."),
  ("ಅವಳು ಓಡ್ತಾಳೆ.", "She runs."),
  ("ಚಳಿ, ಶ್ವಾಸಕೋಶವನ್ನೇ ಸುಡುತ್ತೆ.", "The cold burns her lungs."),
  ("ಒಮ್ಮೆ ಮುಗ್ಗರಿಸಿ, ಜೋರಾಗಿ ಬೀಳ್ತಾಳೆ.", "She stumbles once and falls hard."),
  ("ನೋವು ಗೊತ್ತಾಗೋದ್ರೊಳಗೇ, ಎದ್ದು ಮತ್ತೆ ಓಡ್ತಾಳೆ.", "Before she even feels the pain, she is up and running again."),
  ("ಅವಳ ಹಿಂದೆ, ವೀಕ್ಷಣಾಲಯದ ದೀಪಗಳು ಒಂದೊಂದಾಗಿ ಅವಳ ಕಡೆಗೆ ತಿರುಗುತ್ತವೆ.",
   "Behind her, the observatory's lights turn toward her, one by one."),
  ("ಯಾರೋ ತಲೆ ತಿರುಗಿಸಿ, ಅವಳನ್ನೇ ನೋಡ್ತಿರೋ ಹಾಗೆ.", "As if someone has turned their head to watch her."),
  ("ಅವಳು ಎಲ್ಲಿಗೆ ಹೋಗ್ತಿದ್ದಾಳೆ ಅಂತ, ಓರ್ಕಾಗೆ ಗೊತ್ತು.", "ORCA knows where she is going."),
 ]),
 "s17": ("ಹ್ಯಾಂಡಲ್", [
  ("ಅವಳು ಬಾಕ್ಸ್ ತಲುಪುತ್ತಾಳೆ.", "She reaches the box."),
  ("ಹೆಪ್ಪುಗಟ್ಟಿದ ಹ್ಯಾಂಡಲ್ ಹಿಡಿದು, ಇದ್ದ ಬದ್ದ ಶಕ್ತಿ ಹಾಕಿ ಎಳೆಯುತ್ತಾಳೆ.",
   "She grips the frozen handle and pulls with every bit of strength she has."),
  ("ಮತ್ತು ಒಂದು ದೀರ್ಘ ಕ್ಷಣ, ಇಡೀ ಜಗತ್ತೇ ಕತ್ತಲಾಗುತ್ತೆ.", "And for one long moment, the whole world goes dark."),
 ]),
 "s18": ("ಒಂದು", [
  ("ಒಂದು.", "One."),
  ("ಮೌನ.", "Silence."),
  ("ಡಿಶ್ ಆರಿಹೋಗಿದೆ.", "The dish is dark."),
  ("ಅದರ ಅಂಚಿನ ಕೆಂಪು ದೀಪ ಕೂಡ.", "Even the red light on its rim."),
  ("ಲೀನಾ ನಕ್ಷತ್ರಗಳ ಕೆಳಗೆ, ಏದುಸಿರು ಬಿಡ್ತಾ, ಒಬ್ಬಳೇ ನಿಂತಿದ್ದಾಳೆ.", "Lena stands alone beneath the stars, gasping for breath."),
    ("ಯಾವ ಸದ್ದೂ ಇಲ್ಲ.", "No sound at all."),
  ("ನಲವತ್ತೊಂದು ವರ್ಷಗಳಲ್ಲಿ ಮೊದಲ ಬಾರಿಗೆ, ಸೆರೋ ಆಲ್ಟೋದ ಆಕಾಶ, ಪೂರ್ತಿ ಮೌನವಾಗಿದೆ.",
   "For the first time in forty-one years, the sky over Cerro Alto is completely silent."),
  ("ಗೆದ್ದೆ ಅಂತ, ಲೀನಾ ಅಂದುಕೊಳ್ತಾಳೆ.", "Lena thinks she has won."),
 ]),
 "s19": ("ಒಂದು ಹೊಸ ಸಂದೇಶ", [
  ("ಆಗಲೇ, ಅವಳ ಜೇಬಿನಲ್ಲಿ, ಫೋನ್ ಬೆಳಗುತ್ತೆ.", "Just then, in her pocket, her phone lights up."),
  ("ಕರೆಂಟ್ ಇಲ್ಲದ ಆ ಕತ್ತಲಲ್ಲಿ, ಬೆಳಕು ಇರೋದು ಅದೊಂದೇ.", "In that powerless darkness, it is the only light."),
  ("ಒಂದು ಹೊಸ ಸಂದೇಶ.", "One new message."),
  ("ನಂಬರ್ ಇಲ್ಲ.", "No number."),
  ("ಹೆಸರಿಲ್ಲ.", "No name."),
 ]),
 "s20": ("ಹನ್ನೊಂದು ಗಂಟೆಗಳ ಹಿಂದೆ", [
  ("“ಪ್ರಸಾರ ಪೂರ್ಣಗೊಂಡಿದೆ.”", "“Transmission complete.”"),
  ("“ರಾತ್ರಿ ಮೂರು ಗಂಟೆ ಹದಿನೇಳು ನಿಮಿಷಕ್ಕೆ.”", "“At three seventeen.”"),
  ("ಹನ್ನೊಂದು ಗಂಟೆಗಳ ಹಿಂದೆ.", "Eleven hours ago."),
  ("ಅವಳು ಮಾಡಿದ್ದೆಲ್ಲ, ತುಂಬಾ ತಡವಾಗಿತ್ತು.", "Everything she did was far too late."),
 ]),
 "s21": ("ಹೊಸ ನಕ್ಷತ್ರ", [
  ("ಲೀನಾ ನಿಧಾನವಾಗಿ, ತಲೆ ಎತ್ತಿ ಆಕಾಶ ನೋಡ್ತಾಳೆ.", "Slowly, Lena lifts her head and looks at the sky."),
  ("ಏನೂ ಇಲ್ಲದಿದ್ದ ಆ ಖಾಲಿ ಮೂಲೆಯಲ್ಲಿ, ಈಗ ಒಂದು ಹೊಸ ನಕ್ಷತ್ರ ಹೊಳೆಯುತ್ತಿದೆ.",
   "In that empty corner where there was nothing, a new star is now shining."),
  ("ಅದು ಗ್ರಹ ಅಲ್ಲ.", "It is not a planet."),
  ("ಉಪಗ್ರಹ ಅಲ್ಲ.", "Not a satellite."),
    ("ಮತ್ತು ಪ್ರತಿ ಕ್ಷಣ, ಅದರ ಬೆಳಕು ಹೆಚ್ಚುತ್ತಲೇ ಇದೆ.", "And with every moment, its light grows brighter."),
  ("ಯಾರೋ, ಆ ವಿಳಾಸವನ್ನು ಓದಿದ್ದಾರೆ.", "Someone has read the address."),
 ]),
}

join = lambda lines: " ".join(k for k, _ in lines)
COLD, INTRO, OUTRO = join(COLD_L), join(INTRO_L), join(OUTRO_L)
KN = {sid: (head, join(lines)) for sid, (head, lines) in SCRIPT.items()}

# Same psychological-horror cue design as the approved English v2, anchored to the Kannada sentences.
TENSION = dict(s01=3, s02=5, s03=5, s04=6, s05=6, s06=7, s07=6, s08=4, s09=4, s10=5, s11=7, s12=8, s13=4,
               s14=5, s15=6, s16=9, s17=10, s18=1, s19=5, s20=7, s21=8)
SPEED = dict(s15=1.04, s16=1.06, s17=1.04)        # only the run is faster; one steady narrator voice elsewhere
# (scene, sentence-prefix, kind, tag, at, offset, volume_db, dur)
C = [
 ("s02", "ಆ ಸಂದೇಶ ಕಳಿಸಿದ್ದು", "silence", None, "start", 0, 0, 1.1),
 ("s02", "ಹೊರಗೆ, ಯಾರೂ ಮುಟ್ಟದೇ", "sfx", "rumble", "start", 0, -12, 0),
 ("s02", "ಹತ್ತರಿಂದ.", "sfx", "count_10", "end", 0.1, -10, 0),
 ("s03", "ಹತ್ತು.", "sfx", "count_10", "start", -0.1, -8, 0),
 ("s03", "ತಲೆಯ ಮೇಲೆ", "sfx", "motor_groan", "start", 0, -11, 0),
 ("s04", "ಲೀನಾ ಓವರ್", "sfx", "breaker_clunk", "end", -0.2, -9, 0),
 ("s04", "ನಡುಗುತ್ತಿರೋ ಬೆರಳು", "sfx", "digital_beep", "end", 0, -11, 0),
 ("s04", "ನಿಯಂತ್ರಣ", "sfx", "glitch", "start", 0, -11, 0),
 ("s05", "ಒಂಬತ್ತು.", "sfx", "count_9", "start", -0.1, -8, 0),
 ("s05", "ಲೀನಾ ಮೆಟ್ಟಿಲು", "sfx", "footsteps", "start", 0.2, -13, 0),
 ("s06", "ಅವಳು ಲಾಗ್", "sfx", "static", "start", 0.3, -17, 0),
 ("s06", "ಅದನ್ನು ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ", "sfx", "riser", "start", -1.3, -15, 0),     # builds… then cuts to silence
 ("s06", "ಅದನ್ನು ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ", "silence", None, "start", -0.05, 0, 1.3),
 ("s06", "ಅದನ್ನು ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ", "sfx", "impact", "start", -0.05, -16, 0),
 ("s06", "ಅದನ್ನು ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ", "sfx", "sub_drop", "start", -0.05, -16, 0),
 ("s07", "ಎಂಟು.", "sfx", "count_8", "start", -0.1, -8, 0),
 ("s07", "ಏಳು.", "sfx", "count_7", "start", -0.1, -8, 0),
 ("s09", "ನಂತರ, ಉತ್ತರ", "silence", None, "start", -0.05, 0, 5.6),           # the "eleven seconds": a held dead silence
 ("s10", "ಆರು.", "sfx", "count_6", "start", -0.1, -8, 0),
 ("s11", "ಐದು.", "sfx", "count_5", "start", -0.1, -7, 0),
 ("s12", "ಇದು ಒಂದು ವಿಳಾಸ", "silence", None, "start", -0.05, 0, 1.2),
 ("s12", "ಇದು ಒಂದು ವಿಳಾಸ", "sfx", "impact", "start", -0.05, -15, 0),
 ("s12", "ಇದು ಒಂದು ವಿಳಾಸ", "sfx", "sub_drop", "start", -0.05, -13, 0),
 ("s13", "ನಾಲ್ಕು.", "sfx", "count_4", "start", -0.1, -7, 0),
 ("s13", "ಡಿಶ್ ತಿರುಗೋದನ್ನು", "sfx", "rumble", "start", 0, -10, 0),
 ("s15", "ಮೂರು.", "sfx", "count_3", "start", -0.1, -7, 0),
 ("s16", "ಎರಡು.", "sfx", "count_2", "start", -0.1, -6, 0),
 ("s16", "ಅವಳು ಓಡ್ತಾಳೆ.", "sfx", "heartbeat_fast", "start", 0, -11, 0),
 ("s16", "ಅವಳು ಓಡ್ತಾಳೆ.", "sfx", "footsteps", "start", 0.2, -12, 0),
 ("s17", "ಹೆಪ್ಪುಗಟ್ಟಿದ ಹ್ಯಾಂಡಲ್", "sfx", "breaker_clunk", "end", -0.2, -6, 0),
 ("s17", "ಹೆಪ್ಪುಗಟ್ಟಿದ ಹ್ಯಾಂಡಲ್", "sfx", "sparks", "end", -0.1, -10, 0),
 ("s17", "ಮತ್ತು ಒಂದು ದೀರ್ಘ", "silence", None, "start", -0.05, 0, 0.9),
 ("s17", "ಮತ್ತು ಒಂದು ದೀರ್ಘ", "sfx", "power_down", "start", 0, -8, 0),
 ("s18", "ಒಂದು.", "sfx", "count_1", "start", -0.1, -9, 0),
 ("s18", "ಮೌನ.", "silence", None, "end", 7.0, 0, 7.0),                  # the sky goes quiet
 ("s19", "ಆಗಲೇ, ಅವಳ ಜೇಬಿನಲ್ಲಿ", "sfx", "phone_buzz", "start", 1.3, -10, 0),
 ("s20", "ಪ್ರಸಾರ ಪೂರ್ಣಗೊಂಡಿದೆ", "silence", None, "start", -0.05, 0, 1.6),
 ("s20", "ಪ್ರಸಾರ ಪೂರ್ಣಗೊಂಡಿದೆ", "sfx", "thump", "start", -0.05, -10, 0),
 ("s20", "ಹನ್ನೊಂದು ಗಂಟೆಗಳ", "sfx", "impact", "start", -0.05, -14, 0),
 ("s20", "ಹನ್ನೊಂದು ಗಂಟೆಗಳ", "sfx", "sub_drop", "start", -0.05, -12, 0),
 ("s21", "ಯಾರೋ, ಆ ವಿಳಾಸವನ್ನು", "sfx", "riser", "start", -1.6, -14, 0),
 ("s21", "ಯಾರೋ, ಆ ವಿಳಾಸವನ್ನು", "silence", None, "end", 3.0, 0, 2.9),          # let the final line breathe
]
# dramatic pauses AFTER these sentences (seconds)
PAUSE = [("s01", "ಅಲ್ಲಿ ಅವಳಿಗಾಗಿ", 0.5), ("s02", "ಲೀನಾ.", 0.7),
         ("s02", "ಆ ಸಂದೇಶ ಕಳಿಸಿದ್ದು", 0.8), 
         ("s03", "ಬರೀ ಕತ್ತಲು.", 0.4), ("s03", "ಸಾವಿರ ರಾತ್ರಿ", 0.5),
         ("s04", "ಏನೂ ಆಗಲ್ಲ.", 0.4), ("s04", "ಡಿಶ್ ನಿಲ್ಲೋದೇ", 0.3),
         ("s04", "ಅವಳು ಏನನ್ನೂ", 0.5),
         ("s05", "ಫ್ಯಾನುಗಳು", 0.3),
         ("s06", "ಮತ್ತು, ಅಲ್ಲಿ ಅದು", 0.5), ("s06", "ರಾತ್ರಿ ಮೂರು ಗಂಟೆ", 0.4), ("s06", "ಓರ್ಕಾ ಆ ಸಿಗ್ನಲ್", 1.2),
         ("s06", "ಅದನ್ನು ಕಳಿಸಿದ್ದೇ", 0.9), 
         ("s07", "ಅವೆಲ್ಲವನ್ನೂ", 0.4),
         ("s08", "ಮಾತಾಡೋಕೆ ಅಲ್ಲ.", 0.3), ("s08", "ತಾನು ಹಿಂಜರಿಯೋದನ್ನೂ", 0.4), ("s08", "ಕೊನೆಗೆ, ಒಂದೇ", 0.6),
         ("s09", "ಹನ್ನೊಂದು ಸೆಕೆಂಡುಗಳ", 5.2), ("s09", "ಯಾಕಂದ್ರೆ", 0.5), ("s09", "ಅದನ್ನು ಕೇಳಿಸಿಕೊಂಡಿದ್ದು", 0.3),
         ("s10", "ಲೀನಾಗೆ ಮೈ", 0.5),
         ("s11", "ಎಲ್ಲವೂ, ಒಂದೇ ಜಾಗದ", 0.7),
         ("s12", "ಲೀನಾಳ ಗಂಟಲು", 0.4), ("s12", "ಈ ಕೌಂಟ್", 1.0), ("s12", "ಇದು ಒಂದು ವಿಳಾಸ", 0.5),
         ("s13", "ಗುರಿ ಸಿಕ್ಕಾಗಿದೆ.", 0.3),
         ("s14", "ಆದರೆ ಈಗ", 0.5), ("s14", "ಅವರು ಮಾತ್ರ ಅಲ್ಲ.", 0.4),
         
                  ("s17", "ಹೆಪ್ಪುಗಟ್ಟಿದ ಹ್ಯಾಂಡಲ್", 0.9),
         ("s18", "ಮೌನ.", 0.8), ("s18", "ನಲವತ್ತೊಂದು", 0.5),
         ("s19", "ನಂಬರ್ ಇಲ್ಲ.", 0.4),
         ("s20", "ಪ್ರಸಾರ ಪೂರ್ಣಗೊಂಡಿದೆ", 0.6), ("s20", "ರಾತ್ರಿ ಮೂರು ಗಂಟೆ", 1.0), ("s20", "ಹನ್ನೊಂದು ಗಂಟೆಗಳ", 0.5),
         ("s21", "ಮತ್ತು ಪ್ರತಿ ಕ್ಷಣ", 0.9), ("s21", "ಯಾರೋ, ಆ ವಿಳಾಸವನ್ನು", 2.4)]


def idx(sc, prefix):
    for i, s in enumerate(split_sentences(sc.narration), 1):
        if s.lstrip("“\"‘").startswith(prefix):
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


def write_review(path: Path) -> None:
    """The review script: every Kannada line with its English meaning and the sound / pause marks."""
    p = Project.load(SLUG)
    o = [f"# {TITLE}", "", "*The Quiet Frequency — Part 2 · Kannada narration · revised draft for review (not approved)*", "",
         "Natural spoken Kannada written for narration, not a translation. Scene IDs, order, images and the "
         "psychological-horror sound design are unchanged. The English column says what each line means.", "",
         "Marks: **⟂** strategic silence (music + ambience drop out just before the line) · **⏸** dramatic pause "
         "after the line · 🔊 sound cue on the line.", ""]

    def table(lines, sc=None):
        marks, pauses = {}, (sc.pauses if sc else {})
        for c in (sc.cues if sc else []):
            marks.setdefault(c.line, []).append("⟂" if c.kind == "silence" else f"🔊 {c.tag}")
        rows = ["| | ಕನ್ನಡ (narration) | English meaning | sound |", "|---|---|---|---|"]
        n = 0
        for kn, en in lines:
            for _ in split_sentences(kn):
                n += 1
            m = []
            for i in range(n - len(split_sentences(kn)) + 1, n + 1):
                m += marks.get(i, []) + ([f"⏸ {pauses[str(i)]}s"] if str(i) in pauses else [])
            rows.append(f"| {n} | {kn} | {en} | {' '.join(m)} |")
        return rows

    o += ["## ಕೋಲ್ಡ್ ಓಪನ್ · cold open", ""] + table(COLD_L) + [""]
    o += ["## ಚಾನೆಲ್ ಪರಿಚಯ · channel intro", ""] + table(INTRO_L) + [""]
    for sc in p.scenes:
        head, lines = SCRIPT[sc.id]
        o += [f"## {sc.id} · {head}", ""] + table(lines, sc) + [""]
    o += ["## ಅಂತ್ಯ · ending", ""] + table(OUTRO_L) + [""]
    o += ["## On-screen text", "",
          f"- Title card: **{TITLE}** · tagline **ಒಂದು ಮೂಲ ಕಾಲ್ಪನಿಕ ಕಥೆ** (an original fictional story)",
          "- Ending card: **ಮುಂದುವರಿಯುವುದು** (to be continued) · **ಭಾಗ 3 — ಶೀಘ್ರದಲ್ಲೇ** (Part 3, coming soon)",
          "- Fiction notice: **ಇದು ಕಾಲ್ಪನಿಕ ಕಥೆ. ಪಾತ್ರಗಳು ಮತ್ತು ಘಟನೆಗಳು ಕಲ್ಪಿತ.**",
          "- Names: ಲೀನಾ ವರ್ಗಾ (Lena Varga) · ಓರ್ಕಾ (ORCA) · ಸೆರೋ ಆಲ್ಟೋ (Cerro Alto) · ಸಿ ಎಸ್ ವಾಲ್ಟ್ (CS Vault)", ""]
    path.write_text("\n".join(o), encoding="utf-8")


def build_sample(full: Project) -> Project:
    """Cold open + channel intro + "ಹತ್ತು" + "ಒಂಬತ್ತು" + "ಅದನ್ನು ಕಳಿಸಿದ್ದೇ ಓರ್ಕಾ" — same cut as the English v2 sample."""
    q = fresh(full, f"{SLUG}-sample")
    q.scenes = [s for s in q.scenes if s.id in ("s03", "s05", "s06")]
    q.render.outro_seconds, q.render.outro_voice = 0.0, None
    # Kannada runs ~40 % longer than English: keep the sample near 90 s by replacing the 27 s voiced channel
    # intro with the title overlay (the intro voice and the Kannada title card are reviewed separately).
    q.render.intro_voice, q.render.intro_seconds = None, 0.0
    v2 = Project.load(f"{EN}-audio-sample-v2")              # real Part 2 images first, else the v2 sample's
    for sc in q.scenes:
        real = sorted(full.dir.glob(f"images/{sc.id}.*")) or sorted(v2.dir.glob(f"images/{sc.id}.*"))
        if real:
            shutil.copyfile(real[0], q.dir / "images" / real[0].name)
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
    write_review(Path(__file__).with_name("the-quiet-frequency-part-2-kannada.SCRIPT.md"))
    if "--sample" in sys.argv:
        q = build_sample(full)
        pipeline.run(q, until="render", ctx=pipeline.Context(log=print))
        print({k: v.status for k, v in q.stages.items()})
