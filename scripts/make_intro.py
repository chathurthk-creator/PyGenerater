"""Build the 1080p CS Vault intro (≈8 s) from the original logo animation.

    python scripts/make_intro.py            → generated/brand/cs_vault_intro_1080p.mp4
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.branding import build_intro            # noqa: E402
from src.config import config                    # noqa: E402
from src.documentary import Narrator             # noqa: E402

out_dir = config.GENERATED_DIR / "brand"
out_dir.mkdir(parents=True, exist_ok=True)
narrator = Narrator(engine=sys.argv[1] if len(sys.argv) > 1 else "auto", voice="jenny")
narrator.length_scale = 0.97
print(build_intro(out_dir / "cs_vault_intro_1080p.mp4", narrator, out_dir / "work"))
