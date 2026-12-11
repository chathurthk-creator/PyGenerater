"""P17 v3: pixel composite of the exact approved REF_MEERA_PHOTO into the pinned print of P17 v2.

No generation. Only the picture area inside the print's white border changes; the border, the pin, her thumb
and fingers, the calendar and the rest of the frame are untouched. Run from the part-2 folder:
  python3 -I _build/p17_composite.py
"""
import cv2, numpy as np

SRC, PHOTO, DST = "stage4/candidates/P17_chatgpt_v2.webp", "stage4/references/REF_MEERA_PHOTO_v2_thread_patch.webp", "stage4/candidates/P17_v3.webp"
v = cv2.imread(SRC); h, w = v.shape[:2]
ph = cv2.imread(PHOTO)

# Picture area inside the print's white border (measured on v2, full-resolution pixels): TL, TR, BR, BL.
quad = np.float32([(1169.3, 421.7), (1451.0, 420.7), (1452.7, 618.3), (1170.0, 619.3)])
# Crop of the approved photo to the print's aspect, keeping the lamp, Meera, the baby and the bed.
ar = (np.linalg.norm(quad[1] - quad[0]) + np.linalg.norm(quad[2] - quad[3])) / (np.linalg.norm(quad[3] - quad[0]) + np.linalg.norm(quad[2] - quad[1]))
cw = int(round(ph.shape[0] * ar)); crop = ph[:, 0:cw]
src = np.float32([(0, 0), (cw - 1, 0), (cw - 1, ph.shape[0] - 1), (0, ph.shape[0] - 1)])
M = cv2.getPerspectiveTransform(src, quad)
warped = cv2.warpPerspective(cv2.GaussianBlur(crop, (0, 0), 1.2), M, (w, h), flags=cv2.INTER_AREA)
area = np.zeros((h, w), np.uint8); cv2.fillConvexPoly(area, quad.round().astype(np.int32), 255)

# Occluders over the picture: her thumb (warm skin connected to the part of the hand above the print) and the
# silver pin head (circle found on v2: centre 1272.5,411.5, radius 19; drawn 22 to keep its rim and shadow).
lab0 = cv2.cvtColor(v, cv2.COLOR_BGR2LAB).astype(np.int32)
y0, y1, x0, x1 = 395, 490, 1150, 1300
z = lab0[y0:y1, x0:x1]
cand = (((z[..., 1] >= 140) & (z[..., 0] > 18)) | (z[..., 0] > 150)).astype(np.uint8)
_, lbl = cv2.connectedComponents(cand, connectivity=8)
top = [l for l in np.unique(lbl[0]) if l > 0]
thumb = np.isin(lbl, top).astype(np.uint8) * 255
thumb = cv2.morphologyEx(thumb, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
thumb = ((cv2.GaussianBlur(thumb, (0, 0), 2.5) > 110) * 255).astype(np.uint8)  # smooth the edge of the thumb
occ = np.zeros((h, w), np.uint8); occ[y0:y1, x0:x1] = thumb
cv2.circle(occ, (1272, 411), 22, 255, -1)
occ = cv2.dilate(occ, np.ones((3, 3), np.uint8))

# Match the print's light: colour statistics (LAB) of the generated picture, at partial strength.
m = (area > 0) & (occ == 0)
lab_v = cv2.cvtColor(v, cv2.COLOR_BGR2LAB).astype(np.float32); lab_p = cv2.cvtColor(warped, cv2.COLOR_BGR2LAB).astype(np.float32)
out = lab_p.copy()
for c in range(3):
    ms, ss = lab_p[..., c][m].mean(), lab_p[..., c][m].std() + 1e-6
    mt, st = lab_v[..., c][m].mean(), lab_v[..., c][m].std()
    matched = (lab_p[..., c] - ms) / ss * st + mt
    k = 0.85
    out[..., c] = lab_p[..., c] * (1 - k) + matched * k
pic = cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)
# Grain like the frame's.
rng = np.random.default_rng(17)
pic += rng.normal(0, 2.0, pic.shape).astype(np.float32)

occ_soft = cv2.GaussianBlur(occ.astype(np.float32) / 255, (0, 0), 1.0)
alpha = cv2.GaussianBlur(area.astype(np.float32) / 255, (0, 0), 0.7) * (1 - occ_soft)
alpha = alpha[..., None]
res = v.astype(np.float32) * (1 - alpha) + pic * alpha
res = np.clip(res, 0, 255).astype(np.uint8)
cv2.imwrite(DST, res, [cv2.IMWRITE_WEBP_QUALITY, 101])
changed = np.abs(res.astype(int) - v.astype(int)).max(2) > 2
ys, xs = np.nonzero(changed)
print("written", DST, res.shape, "| changed px:", int(changed.sum()), "| bbox:", xs.min(), ys.min(), xs.max(), ys.max())
