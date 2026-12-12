#!/usr/bin/env python3
"""Adds the approved CS VAULT logo (shield, wings and wordmark, keyed from CS_Vault_logo_frame.png) to the left side
of the thumbnail supplied by the owner (thumbnail_C_user_supplied_original.webp, otherwise unchanged).
Writes a 1280x720 JPG for YouTube and a full-resolution PNG."""
import os
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); P2 = os.path.dirname(os.path.dirname(HERE)); TH = os.path.join(P2, "stage5", "thumbnail")
base = Image.open(os.path.join(TH, "thumbnail_C_user_supplied_original.webp")).convert("RGB")
logo = Image.open(os.path.join(P2, "stage5", "assets", "branding", "CS_Vault_logo_frame.png")).convert("RGB").crop((360, 0, 1560, 860))
a = np.asarray(logo, np.float32); al = np.clip((a.max(axis=2) - 38) / 70, 0, 1) ** 1.2
hh, ww = al.shape; yy, xx = np.mgrid[0:hh, 0:ww]; al *= np.clip(np.minimum.reduce([xx, ww - 1 - xx, yy, hh - 1 - yy]) / 40.0, 0, 1)
L = Image.fromarray(np.dstack([a, al * 255]).astype(np.uint8), "RGBA")
W, H = base.size; lw = int(W * 0.21); lh = int(lw * hh / ww); L = L.resize((lw, lh), Image.LANCZOS)
x, y = int(W * 0.018), H - lh - int(H * 0.025)
img = base.convert("RGBA")
sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); blk = Image.new("RGBA", L.size, (0, 0, 0, 230)); blk.putalpha(L.getchannel("A"))
sh.paste(blk, (x + 4, y + 6), blk); img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(14)))
img.alpha_composite(L, (x, y)); img = img.convert("RGB")
img.save(os.path.join(TH, "thumbnail_C_with_CS_VAULT_logo_full.png"))
img.resize((1280, 720), Image.LANCZOS).save(os.path.join(TH, "thumbnail_C_with_CS_VAULT_logo.jpg"), quality=92, optimize=True)
print(W, H, (x, y, lw, lh))
