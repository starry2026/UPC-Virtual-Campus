from climate import Weather
from orbits import DEFAULT,Skies,PROFILES,pane_data
from livegraphics import Lighting,shader,Glass
from pathlib import Path
from math import sin,cos,tan,radians
import numpy as np,moderngl as gl
from PIL import Image
DATA=Path(__file__).resolve().parent/'data'
def norm(v):return v/np.linalg.norm(v)
def view(p,d):
 r=norm(np.cross(d,(0,0,1)))
 m=np.eye(4);m[:3,:3]=[r,np.cross(r,d),-d];m[:3,3]=-m[:3,:3]@p
 return m
def mat(shader,k,v):shader[k].write(np.ascontiguousarray(v.T,dtype='f4').tobytes())
def program(ctx,v,f):
 return ctx.program(vertex_shader=shader(v),fragment_shader=shader(f))
class Campus:
 def __init__(self,size):
  ctx=self.ctx=gl.create_context(require=330)
  self.size=size
  import os
  compact=os.environ.get("UPC_COMPACT")=="1"
  self.early=None
  if ctx.info['GL_MAX_TEXTURE_IMAGE_UNITS']>=20 and os.environ.get('UPC_EARLY','1')!='0':
   # A depth-only pass keeps deeply occluded fragments out of the expensive
   # material/lighting shader. A five-tap conservative rejection preserves MSAA edges.
   frag=shader('scene.frag').replace('void main(){','''uniform sampler2D frontDepth;
void main(){
 vec2 px=gl_FragCoord.xy/viewportPx;
 float z=gl_FragCoord.z-(.000009+.004*(1.-gl_FragCoord.z));
 if(z>textureLod(frontDepth,px,0.).r){
  float farthest=max(max(textureLodOffset(frontDepth,px,0.,ivec2(-1,1)).r,textureLodOffset(frontDepth,px,0.,ivec2(1,1)).r),
                     max(textureLodOffset(frontDepth,px,0.,ivec2(-1,-1)).r,textureLodOffset(frontDepth,px,0.,ivec2(1,-1)).r));
  if(z>farthest&&!(interiorOn==0&&openingA.x>.1&&sightline(P)))discard;
 }
''')
   self.scene=p=ctx.program(vertex_shader=shader('scene.vert'),fragment_shader=frag)
   self.front=ctx.depth_texture(size);self.front.compare_func=''
   self.front.filter=(gl.NEAREST,gl.NEAREST)
   self.front.repeat_x=self.front.repeat_y=False
   self.early=ctx.framebuffer(depth_attachment=self.front)
   p['frontDepth']=19
  else:self.scene=p=program(ctx,'scene.vert','scene.frag')
  refl=program(ctx,'scene.vert','mirror.frag')
  self.sky=sky=program(ctx,'pass.vert','sky.frag')
  self.final=post=program(ctx,'pass.vert','post.frag')
  overlay=program(ctx,'pass.vert','overlay.frag')
  depth=program(ctx,'scene.vert','depth.frag')
  self.sv,self.pv,self.ov=[ctx.vertex_array(k,[]) for k in (sky,post,overlay)]
  from district_runtime import load_world,shadow_coordinates
  a=load_world(DATA/'world.npz')
  self.batches=a['batches'][:-1]
  self.last=a['batches'][-1]
  self.trees=tr=np.ascontiguousarray(a['trees'])
  self.treesV=ctx.buffer(tr,dynamic=True)
  import gzip
  mask=shadow_coordinates(DATA)
  assert len(mask)==len(a['vertices'])*4
  def mesh(vertices,indices,instance):
   vb=ctx.buffer(vertices);ib=ctx.buffer(indices);coords=ctx.buffer(pane_data(len(vertices)))
   shade=ctx.buffer(mask if len(vertices)*4==len(mask)else bytes([4,0,4,0])*len(vertices))
   return [ctx.vertex_array(sh,[(shade,'4f1','shadeCode'),(vb,'3f 3f 3f 1f','pos','nor','col','mat'),(coords,'4f1','paneCoord'),(instance,'4f 4f /i','shift','tint')],ib,skip_errors=True) for sh in (p,depth,refl)]
  self.model,ds,mirror=mesh(a['vertices'],a['indices'],ctx.buffer(np.array([0,0,0,1,1,1,1,0],'f4')))
  leaf=a['leaf'];lf=a['branches']

  self.tree,dt,refTree=mesh(leaf,lf,self.treesV)
  mats=leaf[lf[:,0],9]
  # Preserve both halves of every selected leaf card at all distances.
  cards=lf[mats==24].reshape(-1,2,3)
  simple=np.r_[lf[mats==36][:68],cards[::7].reshape(-1,3)]
  medium=np.r_[lf[mats==36][:118],cards[::3].reshape(-1,3)]
  self.middleV=ctx.buffer(tr,dynamic=True)
  self.middle,_,refMiddle=mesh(leaf,medium,self.middleV)
  self.farV=ctx.buffer(tr,dynamic=True)
  self.low,_,_=mesh(leaf,simple,self.farV)
  self.tex=[]
  def texture(n,name,t):
   t.build_mipmaps()
   t.repeat_y=name=='noiseT';t.repeat_x=name in ('noiseT','clouds')
   t.anisotropy=4.0
   self.tex.append(t);t.use(n)
   for sh in [p,sky,depth,refl]:
    if name in sh:sh[name]=n
  for n,(tag,file) in enumerate([('hero','hero.jpg'),('stoneTex','109.jpg'),('lib','21.jpg'),('clouds','orbit/0.jpg'),('gateTex','gate.jpg'),('arts','west3.jpg'),('lab','lab.png'),('leaf','tree.png'),('signboard','signs.png')],1):
   im=Image.open(DATA/file)
   if compact and tag not in ('lab','leaf'):
    im.draft('RGB',(1280,1024))
    im.thumbnail((2048,3072))
   im=im.convert('RGBA' if tag in ('leaf','lab') else 'RGB')
   texture(n,tag,ctx.texture(im.size,len(im.getbands()),im.tobytes(),alignment=1))
  texture(13,'noiseT',ctx.texture((512,512),1,np.random.default_rng(1990).integers(0,256,(512,512),'u1')))
  sun=norm(np.array([-.48,-.87,.88]))
  p['sun']=tuple(sun);sky['sun']=tuple(sun)
  light=np.diag([1/877,1/768,-1/1024,1])@view([122,226,0],-sun)
  st=self.shadow=ctx.depth_texture((min(3072 if compact else 8192,ctx.info['GL_MAX_TEXTURE_SIZE']),)*2)
  st.repeat_x=st.repeat_y=False
  sf=ctx.framebuffer(depth_attachment=st)
  self.globalDepth=sf;self.skyDepth=(depth,ds,dt,refl)
  mat(depth,'vp',light);mat(p,'light',light);p['shadow']=0

  refl['sun']=tuple(sun);refl['shadow']=0;mat(refl,'light',light)
  self.glass=Glass(ctx,p,refl,mirror,refMiddle,self.middleV,mat,size)
  self.lighting=Lighting(ctx,p,compact,depth,ds,dt,tr,sun,view,mat)
  self.surface=ctx.texture(size,4,dtype='f2')
  self.surface.repeat_x=self.surface.repeat_y=False
  self.dep=ctx.depth_texture(size);self.dep.compare_func=''
  self.dep.repeat_x=self.dep.repeat_y=False
  self.resolved=ctx.framebuffer([self.surface],self.dep)
  self.fbo=self.resolved
  if not compact and ctx.max_samples>=4:
   try:self.fbo=ctx.framebuffer([ctx.renderbuffer(size,4,samples=4,dtype='f2')],ctx.depth_renderbuffer(size,samples=4))
   except gl.Error:pass
  self.fine=self.fbo
  post['res']=size;post['src']=10;post['dep']=11
  self.panel=ctx.texture((1280,720),4);overlay['panel']=12
  self.panel.repeat_x=self.panel.repeat_y=False
  self.ctx.blend_func=(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA)
  self.fx=tan(radians(40))
  self.skies=Skies(ctx,(p,sky,refl,post),compact)
  self.weather=Weather(self,program,refl,mirror,refMiddle,self.middleV,mat)
  from arrival import Arrival
  self.arrival=Arrival(self,program,mat)
  self.rooms=None
  self.set_sky(DEFAULT)
 def set_sky(self,k):
  if k==self.skies.mode:return
  self.skies.select(k)
  sun=np.array(PROFILES[k][1])
  depth,ds,dt,refl=self.skyDepth
  self.lighting.sun=sun;self.lighting.origin=None
  light=np.diag([1/924,1/840,-1/1500,1])@view([122,226,0],-sun)
  for prog in (self.scene,refl):mat(prog,'light',light)
  mat(depth,'vp',light)
  self.globalDepth.use();self.globalDepth.clear(depth=1)
  self.ctx.enable_only(gl.DEPTH_TEST)
  self.treesV.write(self.trees)
  ds.render();dt.render(instances=len(self.trees))
  self.ctx.screen.use();self.shadow.use(0)
  (self.skies.atlas if k else self.tex[3]).use(4)
 def draw(self,player,t):
  ctx=self.ctx;p=self.scene
  inside=self.rooms is not None and self.rooms.session.active
  p['interiorOn']=int(inside)
  p['cutaway']=self.rooms.session.b['mask']if inside else (0,0,0,0)
  p['cutBase']=min(self.rooms.session.b['base'][2]-.152,.074)if inside else 0.
  w,h=self.size
  eye=np.array([player.x,player.y,player.eye])
  if self.rooms is not None:self.rooms.prepare(eye)
  yaw=player.yaw;pitch=player.pitch
  direction=np.array([sin(yaw)*cos(pitch),cos(yaw)*cos(pitch),sin(pitch)])
  basis=view(eye,direction)
  fx=self.fx;fy=fx*h/w;near=.046 if inside or (self.rooms and self.rooms.portal) else max(.115,min(2.1,eye[2]*.0038));far=14000.
  proj=np.array([[1/fx,0,0,0],[0,1/fy,0,0],[0,0,-(far+near)/(far-near),-2*near*far/(far-near)],[0,0,-1,0]])
  vp=proj@basis
  rays=basis[:3,:3].T@np.diag([fx,fy,-1]);mat(p,'vp',vp);mat(self.sky,'rays',rays)
  p['eye']=tuple(eye);p['time']=t;p['tick']=t
  self.lighting.update(eye,self.batches,self.trees,self.treesV)
  self.shadow.use(0)
  self.weather.start(t,vp,eye,direction)
  self.glass.update(vp,eye,direction,self.batches,self.trees,self.lighting.quality)
  self.fbo=self.fine if self.lighting.quality==2 else self.resolved
  self.fbo.use();ctx.viewport=(0,0,w,h);self.fbo.clear()
  ctx.disable(gl.DEPTH_TEST|gl.BLEND)
  self.sv.render(vertices=3)
  ctx.enable(gl.DEPTH_TEST)
  self.arrival.draw(vp,eye,t,rays)
  self.shadow.use(0)
  planes=np.r_[vp[3:]+vp[:3],vp[3:]-vp[:3]]
  planes/=np.linalg.norm(planes[:,:3],axis=1)[:,None]
  b=self.batches
  active=np.min(b[:,2:5]@planes[:,:3].T+planes[:,3]+b[:,5:]@abs(planes[:,:3]).T,axis=1)>-.5
  if self.early is not None:
   depth,ds=self.skyDepth[:2]
   mat(depth,'vp',vp);self.early.use();self.early.clear(depth=1)
   if inside:self.rooms.prepass(vp)
   else:
    for i,n in b[active,:2]:ds.render(first=int(i),vertices=int(n))
   self.fbo.use();self.front.use(19)
  for i,n in b[active,:2]:
   self.model.render(first=int(i),vertices=int(n))
  tr=self.trees
  mask=np.min(tr[:,:3]@planes[:,:3].T+planes[:,3],axis=1)>-tr[:,3]*1.36
  dist=(tr[:,0]-eye[0])**2+(tr[:,1]-eye[1])**2
  d2=dist+(tr[:,2]+tr[:,3]*.55-eye[2])**2
  for obj,buf,idx in [(self.low,self.farV,mask&(d2>=154**2)&(dist<(1880 if eye[2]>70 else 620)**2)),(self.middle,self.middleV,mask&(d2>=54**2)&(d2<154**2)),(self.tree,self.treesV,mask&(d2<54**2))]:
   trees=tr[idx]
   if len(trees):
    buf.write(trees);obj.render(instances=len(trees))
  ctx.enable(gl.BLEND)
  self.model.render(first=int(self.last[0]),vertices=int(self.last[1]))
  self.arrival.glow(vp,eye)
  self.weather.draw(vp,eye)
  if self.rooms is not None:self.rooms.render(vp,eye,t)
  if self.fbo!=self.resolved:ctx.copy_framebuffer(self.resolved,self.fbo)
  ctx.screen.use();ctx.viewport=getattr(self,"target",(0,0,w,h));ctx.disable(gl.DEPTH_TEST|gl.BLEND)
  self.surface.use(10);self.dep.use(11)
  self.pv.render(vertices=3)
 def ui(self,pixels=None):
  if pixels is not None:self.panel.write(pixels)
  self.ctx.enable(gl.BLEND);self.panel.use(12);self.ov.render(vertices=3);self.ctx.disable(gl.BLEND)
 def capture(self,path):
  import ctypes
  w,h=self.size
  buf=ctypes.create_string_buffer(w*h*4)
  ctypes.windll.opengl32.glReadPixels(0,0,w,h,0x1908,0x1401,buf)
  im=Image.frombytes('RGBA',self.size,buf.raw).convert('RGB')
  im.transpose(Image.Transpose.FLIP_TOP_BOTTOM).save(path,quality=96,subsampling=0)

