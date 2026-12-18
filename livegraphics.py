"""Offline maps and spatial radiance data for all roaming and flight views."""
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np,moderngl as gl
from PIL import Image
D=Path(__file__).resolve().parent/'data'
def shader(name):
 s=(D/name).read_text('utf-8-sig')
 for key in ('ggx','neutral','lighting','physical','aces','celestial','precipitation','shelter','threshold','facade','roomlight','arrival'):
  token='// @'+key
  if token in s:s=s.replace(token,(D/'pbr'/(key+'.glsl')).read_text('utf-8-sig'))
 return s
def readset(pair):
 name,sz=pair
 def img(t,m):
  with Image.open(D/'pbr'/(name+'_'+t+'.jpg'))as im:
   im.draft(m,(sz,sz))
   return np.asarray(im.convert(m).resize((sz,sz)))
 rgba=np.empty((sz,sz,4),np.uint8)
 rgba[:,:,:3]=img('c','RGB');rgba[:,:,3]=img('r','L')
 return rgba,np.ascontiguousarray(img('n','RGB')[:,:,:2])
class Lighting:
 def __init__(self,ctx,p,compact,depth,ds,dt,trees,sun,view,mat):
  materials=json.loads((D/'pbr/assets.json').read_text())
  sz=512 if compact else 1024
  with ThreadPoolExecutor(max_workers=6) as pool:
   futures=[pool.submit(readset,(m['id'],sz))for m in materials]
   self.volume=field=None
   if not compact and ctx.info['GL_MAX_3D_TEXTURE_SIZE']>=1024:
    with np.load(D/'campuslight.npz')as cache:
     size=tuple(map(int,cache['size']))
     data=np.zeros((np.prod(size),4),'u1')
     data[cache['index']]=cache['color']
     field=ctx.texture3d(size,4,data)
     del data
   self.volume=field if field is not None else ctx.texture3d((1,1,1),4,bytes(4))
   self.volume.repeat_x=self.volume.repeat_y=self.volume.repeat_z=False
   self.volume.build_mipmaps()
   self.quality=0 if field is None else 2
   arrays=[]
   for k,components in enumerate((4,2)):
    arr=np.stack([f.result()[k]for f in futures])
    if k==0:
     spill=np.load(D/'orbit/courts.npy')[::1024//sz,::1024//sz]
     import gzip
     extra=np.frombuffer(gzip.open(D/'inside/finish.gz','rb').read(),np.uint8).reshape(-1,1024,1024,4)
     sample=1024//sz
     arr=np.concatenate((arr,spill[None],extra[:,::sample,::sample]))
    tex=ctx.texture_array((sz,sz,len(arr)),components,arr)
    tex.build_mipmaps();tex.anisotropy=min(ctx.max_anisotropy,12 if not compact else 4);arrays.append(tex)
   self.color,self.normals=arrays
  import gzip
  layout=json.loads((D/'pbr/exposure.json').read_text())
  self.walls=ctx.texture((layout['width'],layout['height']),2,gzip.open(D/'pbr/exposure.gz').read(),alignment=1)
  self.walls.filter=(gl.LINEAR,gl.LINEAR)
  self.walls.repeat_x=self.walls.repeat_y=False
  p['facadeMap']=16
  self.near=ctx.depth_texture((1024 if compact else 4096,)*2)
  self.near.repeat_x=self.near.repeat_y=False
  self.target=ctx.framebuffer(depth_attachment=self.near)
  self.ds=ds;self.dt=dt;self.depth=depth;self.sun=sun
  self.mat=mat;self.view=view;self.ctx=ctx;self.p=p;self.origin=None
  for name,unit in [('paintMap',10),('reliefMap',11),('radianceGrid',12),('nearSun',14)]:p[name]=unit
  p['average'].write(np.asarray([m['mean']for m in materials],dtype='f4').tobytes())
 def update(self,eye,batches,trees,treeBuffer):
  ctx=self.ctx;p=self.p
  p['quality']=self.quality
  if self.origin is None or (self.quality>0 and eye[2]<132 and np.linalg.norm(self.origin-eye)>35):
   # Snap the centre to the light texel grid to keep the shadow stationary.
   V=self.view(eye,-self.sun)
   V[:2,3]=np.round(V[:2,3]*self.near.width/204)*204/self.near.width
   clip=np.diag([1/102,1/102,-1/512,1])@V
   self.origin=eye.copy()
   self.mat(self.depth,'vp',clip);self.mat(p,'localLight',clip)
   self.target.use();self.target.clear(depth=1);ctx.enable_only(gl.DEPTH_TEST)
   proj=clip[:2,:3]
   active=np.all(np.abs(batches[:,2:5]@proj.T+clip[:2,3])<1.01+batches[:,5:]@abs(proj.T),axis=1)
   for i,n in batches[active,:2]:self.ds.render(first=int(i),vertices=int(n))
   nearby=trees[np.all(abs(trees[:,:3]@proj.T+clip[:2,3])<1.24,axis=1)]
   if len(nearby):
    treeBuffer.write(nearby);self.dt.render(instances=len(nearby))
  self.walls.use(16);self.color.use(10);self.normals.use(11);self.volume.use(12);self.near.use(14)


class Glass:
 # A second, mirrored view rendered on the GPU. The surrounding field covers
 # other facades and reflections outside the active plane.
 def __init__(self,ctx,main,program,model,trees,buf,mat,size):
  self.ctx=ctx;self.main=main;self.m=program;self.va=model;self.tree=trees;self.buf=buf;self.mat=mat
  self.parts=np.load(D/'windowpanels.npy')
  self.pos=self.parts[:,:3].copy();self.norm=self.parts[:,3:5].copy();self.area=self.parts[:,5].copy()
  self.last=None
  dims=tuple(max(128,int(i*.54))for i in size)
  self.surface=ctx.texture(dims,4)
  self.surface.repeat_x=self.surface.repeat_y=False
  self.fbo=ctx.framebuffer([self.surface],ctx.depth_renderbuffer(dims))
  main['mirrorImage']=15;main['renderSize']=size
 def select(self,eye,front):
  p=self.pos
  x=p[:,0]-eye[0];y=p[:,1]-eye[1];z=p[:,2]-eye[2]
  d=x*x+y*y+z*z
  forward=x*front[0]+y*front[1]+z*front[2]
  idx=np.flatnonzero((d<88**2)&(forward>0)&(forward*forward>.57*d))
  if not len(idx):return None
  n=self.norm[idx];sd=-x[idx]*n[:,0]-y[idx]*n[:,1]
  align=forward[idx]**2/np.maximum(.01,d[idx])
  score=np.minimum(1.,abs(sd)/np.sqrt(d[idx]+.1))*self.area[idx]*(.2+align**5)/(d[idx]+16)
  score[abs(sd)<1.1]=0
  if self.last is not None:
   parallel=abs(n[:,0]*self.last[0]+n[:,1]*self.last[1])>.997
   offset=abs(p[idx,0]*self.last[0]+p[idx,1]*self.last[1]+self.last[3])
   score*=np.where(parallel&(offset<.76),1.64,1.)
  j=np.argmax(score)
  if score[j]<.005:return None
  a,b=n[j]*np.sign(sd[j]);q=p[idx[j]]
  return np.array([a,b,0.,-a*q[0]-b*q[1]])
 def update(self,vp,eye,front,batches,trees,quality):
  plane=self.select(eye,front) if quality==2 and eye[2]<115 else None
  self.last=plane
  if plane is None:
   self.main['mirrorPlane']=(0.,0.,0.,0.);return
  n=plane[:3];reflection=np.eye(4)-2*np.outer(np.r_[n,0.],plane)
  cam=vp@reflection
  self.mat(self.m,'vp',cam);self.m['plane']=self.main['mirrorPlane']=tuple(plane)
  self.m['eye']=tuple(eye)
  self.fbo.use();self.fbo.clear(0,0,0,0);self.ctx.enable_only(gl.DEPTH_TEST)
  cuts=np.r_[cam[3:]+cam[:3],cam[3:]-cam[:3],plane[None,:]]
  cuts/=np.maximum(.000001,np.linalg.norm(cuts[:,:3],axis=1)[:,None])
  active=np.min(batches[:,2:5]@cuts[:,:3].T+cuts[:,3]+batches[:,5:]@abs(cuts[:,:3]).T,axis=1)>-.2
  active&=np.abs(batches[:,2]-eye[0])<batches[:,5]+325
  active&=np.abs(batches[:,3]-eye[1])<batches[:,6]+325
  for i,c in batches[active,:2]:self.va.render(first=int(i),vertices=int(c))
  select=np.min(trees[:,:3]@cuts[:,:3].T+cuts[:,3],axis=1)>-trees[:,3]*1.42
  select&=(trees[:,0]-eye[0])**2+(trees[:,1]-eye[1])**2<195**2
  local=trees[select]
  if len(local):self.buf.write(local);self.tree.render(instances=len(local))
  self.surface.use(15)
