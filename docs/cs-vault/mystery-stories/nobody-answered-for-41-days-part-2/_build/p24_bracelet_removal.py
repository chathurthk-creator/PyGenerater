"""P24 v3: remove the bracelet from her RIGHT wrist in P24 v1 by a local pixel edit (decision 12 Dec 2026:
her left wrist is not visible in this shot, so no bracelet in shot is correct, as for P49).
No generation. Only a 12 px band along the bracelet on the right wrist changes; the rest of v1 is untouched.
Inside the band each pixel is refilled as skin or as the dark background behind the wrist, whichever surrounds it,
from the nearby pixels of that kind; skin gets back its fine texture from the forearm just below the bracelet.
Run from the part-2 folder:  python3 -I _build/p24_bracelet_removal.py
"""
import cv2, numpy as np

SRC, DST = "stage4/candidates/P24_chatgpt_v1.webp", "stage4/candidates/P24_v3.webp"
v = cv2.imread(SRC); h, w = v.shape[:2]; vf = v.astype(np.float32)
# Centre line of the bracelet on v1 (measured at 6x zoom), full-resolution pixels.
pts = np.array([(22, 32), (28, 24), (40, 21), (50, 22), (60, 25), (70, 30), (78, 36), (84, 44), (88, 52),
                (90, 62), (90, 72), (88, 80), (86, 84)], np.int32) + np.array([740, 790])
band = np.zeros((h, w), np.uint8); cv2.polylines(band, [pts], False, 255, thickness=12)
L = cv2.cvtColor(v, cv2.COLOR_BGR2LAB)[..., 0]
out = band == 0
skin = (out & (L > 70)).astype(np.float32); dark = (out & (L < 55)).astype(np.float32)

def fill(ind, sig):
    return cv2.GaussianBlur(vf * ind[..., None], (0, 0), sig) / (cv2.GaussianBlur(ind, (0, 0), sig)[..., None] + 1e-6)

skin_fill = fill(skin, 6); dark_fill = fill(dark, 6)
# Which class surrounds each band pixel (smooth, so the wrist outline continues across the band; biased to skin 2.5:1).
ps = cv2.GaussianBlur(skin, (0, 0), 4); pd = cv2.GaussianBlur(dark, (0, 0), 4)
inside = cv2.GaussianBlur(((ps * 2.5 > pd) * 1.0).astype(np.float32), (0, 0), 1.0)[..., None]
# Fine skin texture from the forearm just below-left of the bracelet.
sh = cv2.warpAffine(vf, np.float32([[1, 0, 12], [0, 1, -14]]), (w, h), borderMode=cv2.BORDER_REFLECT)
hf = sh - cv2.GaussianBlur(sh, (0, 0), 3)
rng = np.random.default_rng(24)
patch = inside * (skin_fill + 0.8 * hf) + (1 - inside) * dark_fill + rng.normal(0, 1.5, v.shape)
a = cv2.GaussianBlur(band.astype(np.float32) / 255, (0, 0), 1.3)[..., None]
res = np.clip(vf * (1 - a) + patch * a, 0, 255).astype(np.uint8)
cv2.imwrite(DST, res, [cv2.IMWRITE_WEBP_QUALITY, 101])
ch = np.abs(res.astype(int) - v.astype(int)).max(2) > 2
ys, xs = np.nonzero(ch)
print("written", DST, res.shape, "| changed px:", int(ch.sum()), "| bbox:", xs.min(), ys.min(), xs.max(), ys.max())
