"""P24 v5: P24 v1 everywhere, except her right wrist, which is taken from the ChatGPT edit v4 (bracelet removed,
sharp generated skin). v4 is aligned to v1 to within a pixel there (phase correlation), so no warp is needed; its colour
is matched to v1 around the wrist (smooth local offset) and blended with a soft edge. No generation. Run from the part-2 folder:
  python3 -I _build/p24_wrist_from_v4.py
"""
import cv2, numpy as np

V1, V4, DST = "stage4/candidates/P24_chatgpt_v1.webp", "stage4/candidates/P24_chatgpt_v4.webp", "stage4/candidates/P24_v5.webp"
a = cv2.imread(V1); h, w = a.shape[:2]
b = cv2.resize(cv2.imread(V4), (w, h), interpolation=cv2.INTER_AREA)  # v4 is 1670 wide, v1 1671
# Region: the bracelet's path on v1, widened to take in the whole wrist band.
pts = np.array([(22, 32), (28, 24), (40, 21), (50, 22), (60, 25), (70, 30), (78, 36), (84, 44), (88, 52),
                (90, 62), (90, 72), (88, 80), (86, 84)], np.int32) + np.array([740, 790])
reg = np.zeros((h, w), np.uint8); cv2.polylines(reg, [pts], False, 255, thickness=34)
ring = cv2.dilate(reg, np.ones((15, 15), np.uint8)) & ~reg  # just outside the region: used to match colour
# Colour match v4 to v1 with a smooth per-pixel offset (v4's local colour shift measured around the wrist), so dark and
# lit areas each keep v1's tone (a single global match tinted the dark background blue).
la, lb = (cv2.cvtColor(x, cv2.COLOR_BGR2LAB).astype(np.float32) for x in (a, b))
diff = la - lb
wgt = (ring > 0).astype(np.float32)
off = cv2.GaussianBlur(diff * wgt[..., None], (0, 0), 12) / (cv2.GaussianBlur(wgt, (0, 0), 12)[..., None] + 1e-6)
pb = cv2.cvtColor(np.clip(lb + off, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)
alpha = cv2.GaussianBlur(reg.astype(np.float32) / 255, (0, 0), 5)[..., None]
res = np.clip(a * (1 - alpha) + pb * alpha, 0, 255).astype(np.uint8)
cv2.imwrite(DST, res, [cv2.IMWRITE_WEBP_QUALITY, 101])
ch = np.abs(res.astype(int) - a.astype(int)).max(2) > 2
ys, xs = np.nonzero(ch)
print("written", DST, res.shape, "| changed px:", int(ch.sum()), "| bbox:", xs.min(), ys.min(), xs.max(), ys.max())
