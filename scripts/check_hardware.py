"""Run on the laptop that will produce videos:  python scripts/check_hardware.py [--bench]

Standard library only — works before anything else is installed. Saves the
report to data/hardware_report.json so it can be shared."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.audio.cli import main  # noqa: E402

args = ["hardware", "--json", str(Path(__file__).resolve().parent.parent / "data" / "hardware_report.json")]
if "--bench" in sys.argv:
    args.append("--bench")
sys.exit(main(args))
