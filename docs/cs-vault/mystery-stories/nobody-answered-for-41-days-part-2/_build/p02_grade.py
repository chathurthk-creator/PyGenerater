import sys
from PIL import Image
import numpy as np
EV=float(sys.argv[1])
src=Image.open('scenes/P01.webp').convert('RGB')
a=np.asarray(src).astype(np.float32)/255
lin=np.where(a<=0.04045,a/12.92,((a+0.055)/1.055)**2.4)*2**EV
lin[...,2]*=0.65; lin[...,1]*=0.85
x=np.linspace(0,1,lin.shape[1])[None,:,None]; lin*=np.clip(0.35+(x-0.35)/0.35,0.35,1.0)
out=np.where(lin<=0.0031308,lin*12.92,1.055*lin**(1/2.4)-0.055)
o=Image.fromarray((np.clip(out,0,1)*255).round().astype(np.uint8)); o.save('scenes/P02.webp',lossless=True,method=6)
L=np.asarray(o.convert('L')); print('EV',EV,'size',o.size,'mean luma %.1f'%L.mean(),'left half max',L[:, :836].max(),'brightest',L.max())
cmp=Image.new('RGB',(1672,941*2+20)); cmp.paste(src,(0,0)); cmp.paste(o,(0,961)); cmp.save('review/P01_P02_compare.png')
