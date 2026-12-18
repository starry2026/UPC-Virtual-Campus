from PIL import Image,ImageDraw,ImageFilter
import numpy as np
a=np.load('world-source.npz');v=a['v'];f=a['f']
im=Image.new('L',(2500,2100));d=ImageDraw.Draw(im)
z=v[f,2];h=z.max(1);low=z.min(1);m=v[f[:,0],9]
# Horizontal roof triangles, both large and small. No treetop collision.
valid=(h>3.2)&(m!=4)&(m!=34)&(m!=35)&(abs(v[f[:,0],5])>.33)
for k in np.flatnonzero(valid)[np.argsort(h[valid])]:
 xy=v[f[k],:2]
 if max(xy[:,0])< -1248 or min(xy[:,0])>1248:continue
 d.polygon([(int(x)+1250,int(y)+750)for x,y in xy],min(250,int(h[k]+.85)))
im.filter(ImageFilter.MaxFilter(5)).save('data/roofs.png')
