import cv2, numpy as np, sys
P='/home/user/PyGenerater/docs/cs-vault/mystery-stories/nobody-answered-for-41-days-part-2/stage4/'
S='/tmp/claude-0/s/422331066858/scratchpad/patch/'
wall=cv2.imread(P+'candidates/REF_WALL_chatgpt_v1.webp')
ph=cv2.imread(P+'references/REF_MEERA_PHOTO_v2_thread_patch.png')   # identical pixels to the .webp
quad=np.float32([[1507,400.6],[1651,390],[1649,518],[1503,529.4]])  # TL TR BR BL inner photo area
cx0,cx1=175,1395; crop=ph[:,cx0:cx1]
h,w=crop.shape[:2]
src=np.float32([[0,0],[w,0],[w,h],[0,h]])
# warp at 4x then downsample for clean antialiasing
K=4
Hm=cv2.getPerspectiveTransform(src,quad*K)
big=cv2.warpPerspective(crop,Hm,(wall.shape[1]*K,wall.shape[0]*K),flags=cv2.INTER_AREA)
mbig=cv2.warpPerspective(np.full((h,w),255,np.uint8),Hm,(wall.shape[1]*K,wall.shape[0]*K),flags=cv2.INTER_LINEAR)
warp=cv2.resize(big,(wall.shape[1],wall.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)
m=cv2.resize(mbig,(wall.shape[1],wall.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255
# colour/tonal match to ChatGPT's print interior (Reinhard in LAB, 80%)
inner=cv2.erode((m>0.99).astype(np.uint8),np.ones((5,5)))>0
lab_w=cv2.cvtColor(np.clip(warp,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32)
lab_t=cv2.cvtColor(wall,cv2.COLOR_BGR2LAB).astype(np.float32)
mu_s,sd_s=lab_w[inner].mean(0),lab_w[inner].std(0); mu_t,sd_t=lab_t[inner].mean(0),lab_t[inner].std(0)
f=0.6
mu=mu_s+(mu_t-mu_s)*f; sd=sd_s+(sd_t-sd_s)*f
lab_o=(lab_w-mu_s)/np.maximum(sd_s,1)*sd+mu
warp=cv2.cvtColor(np.clip(lab_o,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR).astype(np.float32)
print('src mean/sd',mu_s.round(1),sd_s.round(1),'target',mu_t.round(1),sd_t.round(1))
# softness + grain like the surrounding render
warp=cv2.GaussianBlur(warp,(0,0),0.6)
hp=wall.astype(np.float32)-cv2.GaussianBlur(wall.astype(np.float32),(0,0),1.2)
gs=hp[405:440,1512:1540].std()
hpw=warp-cv2.GaussianBlur(warp,(0,0),1.2); ws=hpw[405:440,1512:1540].std()
rng=np.random.default_rng(7); noise=rng.normal(0,1,warp.shape[:2]).astype(np.float32)
noise=cv2.GaussianBlur(noise,(0,0),0.6); noise*= max(gs*gs-ws*ws,0)**0.5/max(noise.std(),1e-6)
warp+=noise[...,None]
print('grain target',round(float(gs),2),'photo',round(float(ws),2))
# keep the magnet pin (and its shadow) on top
keep=np.zeros(m.shape,np.float32); cv2.ellipse(keep,(1587,391),(16,17),0,0,360,1,-1); keep=cv2.GaussianBlur(keep,(0,0),1.0)
a=(m*(1-keep))[...,None]
out=(a*warp+(1-a)*wall.astype(np.float32)).round().clip(0,255).astype(np.uint8)
cv2.imwrite(S+'wall_composite.png',out)
d=np.abs(out.astype(int)-wall.astype(int)).sum(2)>0; ys,xs=np.nonzero(d)
print('changed px',int(d.sum()),'bbox',xs.min(),xs.max(),ys.min(),ys.max())
z=lambda im: cv2.resize(im[360:560,1480:1670],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
cv2.imwrite(S+'wall_ba.png',np.hstack([z(wall),np.full((800,12,3),30,np.uint8),z(out)]))
