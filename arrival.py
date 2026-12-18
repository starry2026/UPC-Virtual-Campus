"""One opaque pass for the descending ship and one instanced pass for lamp radiance."""
from pathlib import Path
import gzip
import numpy as np
import moderngl as gl
D=Path(__file__).resolve().parent/'data/orbit'
class Arrival:
 def __init__(self,campus,program,mat):
  self.ctx=ctx=campus.ctx;self.mat=mat;self.r=campus;self.start=None
  def load(file):
   with gzip.open(D/(file+'.gz'),'rb')as source:return source.read()
  self.m=program(ctx,'craft.vert','craft.frag')
  self.l=program(ctx,'lamp.vert','lamp.frag')
  mesh=load('craft');lights=load('glow')
  order=(np.arange(len(mesh)//144,dtype='u4')[:,None]*4+np.array([0,1,2,0,2,3],'u4')).ravel()
  self.hull=ctx.vertex_array(self.m,[(ctx.buffer(mesh),'3f 3f 3f','hull','axis','params')],ctx.buffer(order))
  self.lamps=ctx.vertex_array(self.l,[(ctx.buffer(lights),'4f /i','anchor')])
  self.count=len(lights)//16
 def params(self,sh,vp,eye):
  self.mat(sh,'vp',vp);sh['eye']=tuple(eye);sh['climate']=tuple(self.r.weather.phase)
 def draw(self,vp,eye,t,rays):
  if self.r.skies.mode!=10:
   self.start=None
   return
  if self.start is None or t<self.start:self.start=t
  sh=self.m;post=self.r.final
  self.params(sh,vp,eye)
  sh['time']=t;sh['sun']=self.r.scene['sun'].value;sh['haze']=self.r.scene['haze'].value
  sh['arrival']=t-self.start;post['arrival']=t-self.start
  post['eye']=tuple(eye);self.mat(post,'rays',rays)
  self.hull.render()
 def glow(self,vp,eye):
  if self.r.skies.mode<9:return
  self.params(self.l,vp,eye)
  fbo=self.r.fbo;ctx=self.ctx
  ctx.enable(gl.DEPTH_TEST|gl.BLEND);ctx.blend_func=(gl.SRC_ALPHA,gl.ONE);fbo.depth_mask=False
  try:self.lamps.render(vertices=6,instances=self.count)
  finally:
   fbo.depth_mask=True;ctx.blend_func=(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA)
