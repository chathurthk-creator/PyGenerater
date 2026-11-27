"""Rasterise SVG to PNG with headless Chromium (via Node Playwright).

Design-time tool only (not part of the video pipeline). Chromium gives
accurate SVG rendering (clip paths, gradients) for concept sheets.
"""

from __future__ import annotations

import json
import os
import subprocess
import tempfile
from pathlib import Path

_JS = r"""
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: jobs.scale });
  for (const j of jobs.items) {
    const svg = fs.readFileSync(j.svg, 'utf8');
    await page.setContent("<html><body style='margin:0;background:transparent'>" + svg + "</body></html>");
    await page.locator('svg').first().screenshot({ path: j.png, omitBackground: true });
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def svgs_to_png(items: list[tuple[str, Path]], scale: float = 1.0) -> None:
    """items: (svg_markup, out_png_path). One browser for the whole batch."""
    with tempfile.TemporaryDirectory() as td:
        tdp = Path(td)
        jobs = []
        for i, (svg, out) in enumerate(items):
            out = Path(out)
            out.parent.mkdir(parents=True, exist_ok=True)
            sp = tdp / f"{i}.svg"
            sp.write_text(svg, encoding="utf-8")
            jobs.append({"svg": str(sp), "png": str(out.resolve())})
        (tdp / "jobs.json").write_text(json.dumps({"scale": scale, "items": jobs}))
        (tdp / "r.js").write_text(_JS)
        subprocess.run(["node", str(tdp / "r.js"), str(tdp / "jobs.json")], check=True,
                       env={**os.environ, "NODE_PATH": _node_path()})


def _node_path() -> str:
    out = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True)
    return out.stdout.strip()
