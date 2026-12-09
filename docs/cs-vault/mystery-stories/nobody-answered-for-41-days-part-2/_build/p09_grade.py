"""P09 v2: pixel colour grade of P09 v1 (no generation, no crop, no resize).

Cools and neutralises the warm brown background shadows to P08's palette.
Protected: Ira (feathered silhouette mask: hair, skin, vest, sleeve) and every
pixel bright enough to be screen glow, ring or ring halo (luminance fade).
Lightness (L) is never changed; only the a/b colour channels move.
Run from the part-2 folder: python3 -I _build/p09_grade.py
"""
import cv2, numpy as np

SRC, DST = 'stage4/candidates/P09_chatgpt_v1.webp', 'stage4/candidates/P09_v2.webp'
im = cv2.imread(SRC); h, w = im.shape[:2]
lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
L, a, b = lab[..., 0], lab[..., 1] - 128, lab[..., 2] - 128

# Ira silhouette (traced at 0.75 scale, converted to full size), feathered.
poly = np.array([(430,0),(960,0),(975,150),(965,300),(1040,380),(1120,450),(1180,560),
                 (1205,640),(1254,706),(240,706),(270,620),(330,530),(420,490),(530,440),
                 (560,380),(500,300),(440,200),(425,80)], np.float32) / 0.75
ira = np.zeros((h, w), np.float32); cv2.fillPoly(ira, [poly.astype(np.int32)], 1.0)
ira = cv2.GaussianBlur(ira, (0, 0), 18)

# Luminance weight: full in the shadows (L<=40), none from L>=75 (glow, ring, halo).
lw = np.clip((75 - L) / 35, 0, 1)
wgt = lw * (1 - ira)

# Neutralise to about P08's shadow chroma, with a slight cool shift.
K, DA, DB = 0.38, -0.5, -2.0
na = a * K + DA * (1 - L / 255)
nb = b * K + DB * (1 - L / 255)
lab[..., 1] = 128 + a + (na - a) * wgt
lab[..., 2] = 128 + b + (nb - b) * wgt
out = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
cv2.imwrite(DST, out, [cv2.IMWRITE_WEBP_QUALITY, 101])  # 101 = lossless
cv2.imwrite('/tmp/claude-0/s/422331066858/scratchpad/p09_weight.png', (wgt * 255).astype(np.uint8))
print('written', DST, out.shape)
