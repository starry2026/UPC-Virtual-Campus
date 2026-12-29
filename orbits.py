"""Offline environment textures. The same rays drive sky and material responses."""
import numpy as np, json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
D=Path(__file__).resolve().parent/'data'/'orbit'
PROFILES=json.loads((D/'sets.json').read_text('utf8'))
NAMES=[e[0]for e in PROFILES]
# Exposure-compensated ambient and beam, linear light, plus aerial perspective color.
VALUES=[
 ((.306,.366,.456),(1.166,1.024,.815),(.788,.857,.927)),
 ((.083,.129,.217),(.44,.64,.957),(.217,.327,.47)),
 ((.232,.143,.124),(1.316,.642,.273),(.875,.526,.375)),
 ((.126,.129,.173),(1.18,.817,.511),(.401,.311,.274)),
 ((.113,.127,.203),(.582,.758,1.12),(.212,.263,.376)),
 ((.086,.181,.217),(.398,.821,.927),(.134,.312,.364)),
 ((.258,.108,.108),(1.242,.413,.18),(.524,.245,.177)),
 ((.163,.137,.254),(.918,.643,1.074),(.364,.252,.481)),
 ((.144,.129,.202),(1.035,.625,.362),(.269,.233,.334)),
 ((.039,.07,.124),(.168,.248,.389),(.152,.213,.302)),
 ((.047,.087,.107),(.219,.396,.472),(.129,.226,.261))]
WEATHER=('晴天','下雨','下雪')
DEFAULT=0
def pane_data(n):
 v=np.zeros((n,4),'u1')
 if n>100000:
  with np.load(D/'glazing.npz') as f:v[f['first'][:,None]+np.arange(4)]=f['values']
 return v
class Skies:
 def __init__(self,ctx,shaders,compact):
  self.ctx=ctx;self.shaders=shaders
  self.width=min(ctx.info['GL_MAX_TEXTURE_SIZE'],4096 if compact else 8192)
  self.probes=np.load(D/'probe.npy')
  self.mode=-1
  self.atlas=ctx.texture((self.width,self.width//2),3,alignment=1)
  self.atlas.repeat_x=True;self.atlas.repeat_y=False
  self.pool=ThreadPoolExecutor(2)
  self.images={k:self.pool.submit(self.read,k) for k in ((DEFAULT+j)%len(NAMES) for j in (0,1,-1)) if k}
 def read(self,k):
  with Image.open(D/(str(k)+'.jpg')) as im:
   im.draft('RGB',self.atlas.size)
   if im.size!=self.atlas.size:im=im.resize(self.atlas.size)
   return im.tobytes()
 def select(self,k):
  if k==self.mode:return
  if k:
   if k not in self.images:self.images[k]=self.pool.submit(self.read,k)
   self.atlas.write(self.images[k].result(),alignment=1)
   self.atlas.build_mipmaps()
  self.atlas.use(4)
  amb,beam,haze=VALUES[k]
  for sh in self.shaders:
   for key,value in [('orbit',k),('dome',4),('fillLight',amb),('beam',beam),('haze',haze),('sun',tuple(PROFILES[k][1]))]:
    if key in sh:sh[key]=value
   if 'probeSH' in sh:sh['probeSH'].write(self.probes[k].tobytes())
  self.mode=k
  # Limit pinned decoded images to the current sky and its two neighbours.
  live={j%len(NAMES) for j in (k-1,k,k+1)}-{0}
  for j in list(self.images):
   if j not in live:self.images.pop(j).cancel()
  for j in live:
   if j not in self.images:self.images[j]=self.pool.submit(self.read,j)

