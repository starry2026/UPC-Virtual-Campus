"""GPU precipitation, world-space shelter, and reflected camera for wet paving."""
from pathlib import Path
from PIL import Image
import numpy as np, moderngl as gl
from livegraphics import Glass
from orbits import WEATHER
D=Path(__file__).resolve().parent/'data'/'orbit'
class Floor(Glass):
 def select(self,eye,front):
  if eye[2]<.285 or eye[2]>80. or front[2]>.46:return None
  return np.array((0.,0.,1.,-.13))
class Weather:
 def __init__(self,engine,program,refl,model,tree,buffer,mat):
  self.engine=engine;self.ctx=ctx=engine.ctx;self.mat=mat
  self.prog=program(ctx,'weather.vert','weather.frag')
  self.va=ctx.vertex_array(self.prog,[])
  self.floor=Floor(ctx,engine.scene,refl,model,tree,buffer,mat,tuple(int(i*.84)for i in engine.size))
  self.main=engine.scene
  self.progs=(self.main,engine.sky,refl,self.prog)
  self.main['mirrorImage']=15;self.main['renderSize']=engine.size
  self.main['floorImage']=17;self.main['viewportPx']=engine.size
  self.prog['viewportPx']=engine.size
  self.roof=self.texture(16,'cover.png','RGBA','roofField')
  self.storm=self.texture(18,'storm.jpg','RGB','storm')
  self.phase=np.zeros(2,'f4')
  self.target=0;self.lastMoment=None
  self.set(0,True)
 def texture(self,unit,name,format0,uniform):
  with Image.open(D/name) as im:
   tex=self.ctx.texture(im.size,len(format0),im.convert(format0).tobytes(),alignment=1)
  tex.repeat_y=False;tex.repeat_x=name=='storm.jpg'
  if not tex.repeat_x:tex.filter=(gl.NEAREST,gl.NEAREST)
  tex.use(unit)
  for prog in self.progs:
   if uniform in prog:prog[uniform]=unit
  return tex
 def set(self,mode,immediate=False):
  self.target=mode%len(WEATHER)
  if immediate:
   self.phase[:]=(float(self.target==1),float(self.target==2))
  return self.target
 def start(self,t,view,eye,dir):
  step=.052 if self.lastMoment is None else min(.125,max(0.,t-self.lastMoment))
  self.lastMoment=t
  goal=np.array([self.target==1,self.target==2],'f4')
  self.phase+=np.clip(goal-self.phase,-step*1.47,step*1.47)
  self.phase[self.phase<.001]=0.
  for sh in self.progs:
   if 'climate' in sh:sh['climate']=tuple(self.phase)
   if 'time' in sh:sh['time']=t
  e=self.engine
  if self.phase[0]>.001:
   self.floor.update(view,eye,dir,e.batches,e.trees,e.lighting.quality)
   self.main['floorAmount']=float(self.floor.last is not None)
  else:self.main['floorAmount']=0.
  self.floor.surface.use(17)
 def draw(self,vp,eye):
  if not self.phase.any():return
  p=self.prog;ctx=self.ctx
  self.mat(p,'vp',vp)
  p['eye']=tuple(eye)
  p['fillLight']=self.engine.scene['fillLight'].value
  p['sun']=self.engine.scene['sun'].value
  ctx.enable(gl.DEPTH_TEST|gl.BLEND)
  fbo=self.engine.fbo
  fbo.depth_mask=False
  try:self.va.render(vertices=6,instances=46000 if self.phase[0]>self.phase[1] else 23500)
  finally:fbo.depth_mask=True

