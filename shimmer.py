from game import *
import numpy as np
from PIL import Image
import time
g=Game(True);g.switch('play');g.hidden=True;r=g.renderer;r.target=g.viewport()
def sweep(label,x,y,z,yaw,pitch,section,distance):
 # Subpixel dolly along the sight line. No rapid pan or moving foliage.
 p=SimpleNamespace(x=x,y=y,eye=z,yaw=radians(yaw),pitch=radians(pitch))
 seq=[];start=time.time()
 for i in range(33):
  p.y=y+i*.003
  r.draw(p,0)
  pixels=r.ctx.screen.read(components=3,alignment=1)
  a=np.frombuffer(pixels,dtype='uint8').reshape(720,1280,3)[::-1]
  if i==0:
   Image.fromarray(a).save(sys.argv[1]+label+'.jpg',quality=95)
   continue
  l,b,u,t=section
  seq.append(a[b:t,l:u].astype('f4').mean(2))
  pg.display.flip()
 seq=np.array(seq);delta=np.abs(np.diff(seq,axis=0));d=delta.mean(0)
 print(label,'mean delta',round(float(d.mean()),4),'changes>12',round(float((delta>12).mean()*100),4),'%','frames',len(seq),'sec',round(time.time()-start,3))
 Image.fromarray(np.minimum(255,10*d).astype('uint8')).save(sys.argv[1]+label+'diff.png')
sweep('dorm',369,-480,31,0,-2,(460,272,830,408),440)
sweep('library',-18,-271,40,0,-1,(400,230,890,395),655)
sweep('campus',85,-901,199,0,-10,(170,250,1030,478),1100)
pg.quit()

