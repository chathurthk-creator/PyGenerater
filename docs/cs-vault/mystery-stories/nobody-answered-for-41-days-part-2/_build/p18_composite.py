"""P18 v3: pixel composite of the exact approved REF_MEERA_PHOTO into the small pinned print of P18 v2,
so the print matches approved P17 (same photo, same crop: lamp at the left). No generation. Only the picture
area inside the print's white border changes; the border, the pin and the rest of the frame are untouched.
Run from the part-2 folder:  python3 -I _build/p18_composite.py
"""
import cv2, numpy as np

SRC, PHOTO, DST = "stage4/candidates/P18_chatgpt_v2.webp", "stage4/references/REF_MEERA_PHOTO_v2_thread_patch.webp", "stage4/candidates/P18_v3.webp"
v = cv2.imread(SRC); h, w = v.shape[:2]
ph = cv2.imread(PHOTO)

# Picture area inside the print's white border (measured on v2 at 8x zoom): TL, TR, BR, BL.
quad = np.float32([(1134.1, 276.6), (1228.1, 275.8), (1227.8, 335.6), (1135.0, 336.3)])
ar = (np.linalg.norm(quad[1] - quad[0]) + np.linalg.norm(quad[2] - quad[3])) / (np.linalg.norm(quad[3] - quad[0]) + np.linalg.norm(quad[2] - quad[1]))
cw = int(round(ph.shape[0] * ar)); crop = ph[:, 0:cw]
# Downscale in one area-averaged step to 3x the print size first, then warp (avoids aliasing on a ~16x reduction).
tw = int(np.linalg.norm(quad[1] - quad[0]) * 3); th = int(tw / ar)
small = cv2.resize(crop, (tw, th), interpolation=cv2.INTER_AREA)
src = np.float32([(0, 0), (tw - 1, 0), (tw - 1, th - 1), (0, th - 1)])
warped = cv2.warpPerspective(small, cv2.getPerspectiveTransform(src, quad), (w, h), flags=cv2.INTER_AREA)
area = np.zeros((h, w), np.uint8); cv2.fillConvexPoly(area, quad.round().astype(np.int32), 255)

# Occluder: the silver pin head at the top edge of the print (centre about 1180.6,271.9, radius about 5.6).
occ = np.zeros((h, w), np.uint8); cv2.circle(occ, (1181, 272), 7, 255, -1)

# Match the print's warm light (LAB statistics of the generated picture), as for P17.
m = (area > 0) & (occ == 0)
lab_v = cv2.cvtColor(v, cv2.COLOR_BGR2LAB).astype(np.float32); lab_p = cv2.cvtColor(warped, cv2.COLOR_BGR2LAB).astype(np.float32)
out = lab_p.copy(); k = 0.85
for c in range(3):
    ms, ss = lab_p[..., c][m].mean(), lab_p[..., c][m].std() + 1e-6
    mt, st = lab_v[..., c][m].mean(), lab_v[..., c][m].std()
    out[..., c] = lab_p[..., c] * (1 - k) + ((lab_p[..., c] - ms) / ss * st + mt) * k
pic = cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)
pic += np.random.default_rng(18).normal(0, 1.5, pic.shape).astype(np.float32)

occ_soft = cv2.GaussianBlur(occ.astype(np.float32) / 255, (0, 0), 0.8)
alpha = (cv2.GaussianBlur(area.astype(np.float32) / 255, (0, 0), 0.6) * (1 - occ_soft))[..., None]
res = np.clip(v.astype(np.float32) * (1 - alpha) + pic * alpha, 0, 255).astype(np.uint8)
cv2.imwrite(DST, res, [cv2.IMWRITE_WEBP_QUALITY, 101])
changed = np.abs(res.astype(int) - v.astype(int)).max(2) > 2
ys, xs = np.nonzero(changed)
print("written", DST, res.shape, "| changed px:", int(changed.sum()), "| bbox:", xs.min(), ys.min(), xs.max(), ys.max())
