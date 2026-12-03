"""Build the 1080p CS Vault intro from the original logo animation.

    python scripts/make_intro.py            → generated/brand/cs_vault_intro_1080p.mp4      (≈8 s sting)
    python scripts/make_intro.py --long     → generated/brand/cs_vault_intro_15s_1080p.mp4  (documentary, 15 s)

The 15 s version's audio here is only a guide: documentaries replace it with one continuous
score that carries from the logo into the opening hook (see src/doc_audio.py).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.branding import build_intro            # noqa: E402
from src.config import config                    # noqa: E402
from src.documentary import Narrator             # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
long = "--long" in sys.argv
out_dir = config.GENERATED_DIR / "brand"
out_dir.mkdir(parents=True, exist_ok=True)
narrator = Narrator(engine=args[0] if args else "auto", voice="jenny")
narrator.length_scale = 0.97
name = "cs_vault_intro_15s_1080p.mp4" if long else "cs_vault_intro_1080p.mp4"
print(build_intro(out_dir / name, narrator, out_dir / "work", duration=15.0 if long else 8.0))
