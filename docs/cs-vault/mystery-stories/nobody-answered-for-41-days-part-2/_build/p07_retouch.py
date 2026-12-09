"""P07 v2: retouch of the user's ChatGPT P07 (no generation).
1. Remove the visible sun: replace its disc and glow with a patch of the same image's own empty starry sky.
2. Turn the station's warm window/door/mast-platform lights into faint cold blue-white.
Everything else is left pixel-identical."""
import cv2, numpy as np, sys
src, dst = sys.argv[1], sys.argv[2]
im = cv2.imread(src).astype(np.float32); out = im.copy(); H, W = im.shape[:2]
# ---- 1. sun
cy, cx = 98, 130; dy, dx = 182, 170           # sky patch taken from (cx+dx, cy+dy): empty sky, verified
yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot(yy - cy, xx - cx)
a = np.clip((175 - r) / 45, 0, 1)             # full replacement inside r=130, feathered to r=175
sy = np.clip(yy + dy, 0, H - 1); sx = np.clip(xx + dx, 0, W - 1)
patch = im[sy, sx]
out = a[..., None] * patch + (1 - a[..., None]) * out
# ---- 2. warm lights
hsv = cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2HSV)
core = ((hsv[..., 0] >= 8) & (hsv[..., 0] <= 35) & (hsv[..., 1] > 70) & (hsv[..., 2] > 120)).astype(np.uint8)
core[:300] = 0; core[:, 760:] = 0; core[760:] = 0
core[635:665, 512:532] = 0                     # rust-paint highlight on the module's end ring: paint, not a light
near = cv2.dilate(core, np.ones((15, 15), np.uint8))
spill = (near > 0) & (hsv[..., 0] >= 5) & (hsv[..., 0] <= 38) & (hsv[..., 1] > 45) & (hsv[..., 2] > 60)
m = np.maximum(core.astype(np.float32), spill.astype(np.float32) * 0.8)
m = cv2.GaussianBlur(m, (0, 0), 1.2)
Y = (0.114 * im[..., 0] + 0.587 * im[..., 1] + 0.299 * im[..., 2])
cold = np.stack([Y * 0.40 * 1.12, Y * 0.40 * 1.0, Y * 0.40 * 0.86], -1)   # BGR: faint cold blue-white
out = m[..., None] * cold + (1 - m[..., None]) * out
cv2.imwrite(dst, np.clip(out, 0, 255).round().astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 101])
d = np.abs(np.clip(out, 0, 255).round() - im).sum(2) > 0
print("size", (W, H), "changed px", int(d.sum()), "sun area", int((a > 0).sum()), "light px", int((m > 0.02).sum()))
