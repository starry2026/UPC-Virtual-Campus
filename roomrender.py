"""Shared instanced interior geometry, composited before the original HDR / SSAO pass."""
import ctypes,gzip,json
import numpy as np
from PIL import Image
from math import sin,cos
import moderngl as gl
from indoor import Inside,ROOT
from passage import gate,doorframe,SILL,LIFTS
from orbits import VALUES,PROFILES
from livegraphics import shader
def layout(scene):
 data=scene.data
 raw=np.frombuffer(gzip.open(ROOT/'geometry.gz','rb').read(),'<f4').reshape(-1,12).copy()
 raw[:,11]+=2*np.arange(len(raw),dtype='f4')
 return raw
def transform(a,x,y,z,r):
 q=a.copy();u=a[:,0];v=a[:,1];c=cos(r);s=sin(r)
 q[:,0]=x+c*u-s*v;q[:,1]=y+s*u+c*v;q[:,2]+=z;q[:,6]+=r
 return q
def unit(raw,table,index):
 rec=table[index];i=rec['at'];return raw[i:i+rec['n']]
def level_geometry(scene,raw):
 b=scene.b;f=scene.floor;x,y,z,r=scene.effective();c,s=cos(r),sin(r)
 geo=[]
 for j in range(max(f-1,0),min(f+2,b['floors'])):
  q=scene.plans[b['levels'][j]];active=(f==j)
  if not active and not q['stair']:continue
  for n,(ki,u,v,w,t,door) in enumerate(q['pieces']):
   if not active and n!=q['stairIndex']:
    if scene.plan.get('paired')==j:continue
    if scene.flight==None or j not in (scene.flight,scene.flight+1):continue
    if door>0 and abs(u-q['stair'][0])>q['W']*1.49:continue
   geom=unit(raw,scene.data['kits'],ki)
   geo.append(transform(geom,x+c*u-s*v,y+s*u+c*v,z+j*b['h']+w,r+t))
 return np.concatenate(geo)
def preview_geometry(a,raw,e):
 b=a.bld[e['b']];p=a.plans[b['levels'][e['floor']]]
 _,ox,oy,nx,ny=next(exit for exit in p['exits'] if exit[0]==e['id'])
 X,Y,Z,t=gate(e);r=doorframe(e,b['h'],0.)[3];c=cos(r);s=sin(r);geo=[]
 for ki,u,v,w,g,n in p['pieces']:
  if n>0 and abs(u-ox)>20.:continue
  u-=ox;v-=oy
  geo.append(transform(unit(raw,a.data['kits'],ki),X+c*u-s*v,Y+s*u+c*v,Z+w,r+g))
 q=np.concatenate(geo);q[:,11]=-q[:,11]-2
 return q
def portal_for(a,eye):
 if a.active:return a.nearest_frame()
 X,Y,Z=eye;best=160.;candidate=None
 for e in a.doors:
  u,v,z,t=gate(e);x=X-u;y=Y-v
  dist=x*x+y*y
  if dist>=best or not .25<Z-z<3.17:continue
  if y*cos(t)-x*sin(t)>SILL+.0001 or abs(x*cos(t)+y*sin(t))>5.26:continue
  best=dist;candidate=e
 return candidate
class RoomRenderer:
 def __init__(self,owner,mat):
  self.session=a=Inside();self.ctx=ctx=owner.ctx;self.owner=owner;self.mat=mat
  color=shader('interior.frag')
  self.depthProgram=None
  if owner.early is not None:
   color=color.replace('void main(){','''uniform sampler2D roomDepth;
void main(){
 if(floorNum>0){
  ivec2 px=ivec2(gl_FragCoord.xy),lim=textureSize(roomDepth,0)-ivec2(1);
  float z=gl_FragCoord.z-(.000005+.0032*(1.-gl_FragCoord.z));
  if(z>texelFetch(roomDepth,px,0).r){
   float f=max(max(texelFetch(roomDepth,clamp(px+ivec2(-1,1),ivec2(0),lim),0).r,texelFetch(roomDepth,clamp(px+ivec2(1,-1),ivec2(0),lim),0).r),
    max(texelFetch(roomDepth,clamp(px+ivec2(-1,-1),ivec2(0),lim),0).r,texelFetch(roomDepth,clamp(px+ivec2(1,1),ivec2(0),lim),0).r));
   if(z>f)discard;
  }
 }
''')
   # Reuse the campus depth buffer. Regular hardware depth makes the solid furniture
   # an inexpensive occluder before the exterior and interior shading passes.
   vs=shader('interior.vert')
   vs=vs[:vs.index(' int ax=')]+'''
 gl_Position=vp*vec4(worldP,1.);
}'''
   fs='''#version 330
flat in int matId,word;
uniform vec4 openingA;
void main(){if(matId==7||matId==12||matId==13||matId==14||word==int(openingA.w+.1)+4095)discard;}'''
   self.depthProgram=ctx.program(vertex_shader=vs,fragment_shader=fs)
  self.program=p=ctx.program(vertex_shader=shader('interior.vert'),fragment_shader=color)
  if self.depthProgram:p['roomDepth']=19
  self.raw=raw=layout(a)
  self.outer=np.concatenate([transform(unit(raw,a.data['kits'],e['kit']),*e['world'])for e in a.doors])
  if 'streets' in a.data:self.outer=np.concatenate((self.outer,unit(raw,a.data['kits'],a.data['streets'])))
  self.install=np.frombuffer(gzip.open(ROOT/'facades.gz').read(),'<f4').reshape(-1,5)
  self.windows=np.frombuffer(gzip.open(ROOT/'windowtrim.gz').read(),'<f4').reshape(-1,5)
  self.tile=None;self.trim=self.outer;self.drawkey=None
  self.groups=[]
  split,mesh=a.data['shapes'];vs=np.asarray(mesh,'f4').reshape((-1,6));self.v=[]
  for shape in (vs[:split],vs[split:]):
   self.v.append(ctx.buffer(np.ascontiguousarray(shape)))
  for shape,lim in ((0,78000),(1,42000),(0,14000)):
   buf=ctx.buffer(reserve=lim*48,dynamic=True)
   obj=ctx.vertex_array(p,[(self.v[shape],'3f 3f','pos','nor'),(buf,'4f 4f 4f /i','boxA','boxB','boxC')])
   self.groups.append([buf,obj,0])
  self.zpass=[]
  if self.depthProgram:
   for shape,(buf,_,_) in enumerate(self.groups[:2]):
    self.zpass.append(ctx.vertex_array(self.depthProgram,[(self.v[shape],'3f 12x','pos'),(buf,'4f 4f 4f /i','boxA','boxB','boxC')]))
  masks=Image.open(ROOT/'titles.png').convert('L')
  self.signs=ctx.texture(masks.size,1,masks.tobytes(),alignment=1)
  self.signs.build_mipmaps();self.signs.anisotropy=4
  self.signs.repeat_x=self.signs.repeat_y=False
  light=Image.open(ROOT/'irradiance.png').convert('RGB')
  self.irr=ctx.texture(light.size,3,light.tobytes(),alignment=1)
  light.close()
  self.irr.repeat_x=self.irr.repeat_y=False;self.irr.filter=(gl.LINEAR,gl.LINEAR)
  bounce=Image.open(ROOT/'bounce.png').convert('RGB')
  self.bounce=ctx.texture(bounce.size,3,bounce.tobytes(),alignment=1)
  bounce.close()
  self.bounce.repeat_x=self.bounce.repeat_y=False;self.bounce.filter=(gl.LINEAR,gl.LINEAR)
  buf=gzip.open(ROOT/'fixtures.gz','rb').read()
  self.fixtures=ctx.texture((1024,len(buf)//16384),4,buf,dtype='f4')
  self.fixtures.filter=(gl.NEAREST,gl.NEAREST)
  p['bounced']=14;p['fixtures']=15;p['finishMap']=16
  coords=np.frombuffer(gzip.open(ROOT/'faceUV.gz','rb').read(),'<u2').reshape(-1,4)
  self.rect=ctx.texture((1024,(len(coords)+1023)//1024),4,np.pad(coords,((0,-len(coords)%1024),(0,0))).astype('f4').tobytes(),dtype='f4')
  self.rect.filter=(gl.NEAREST,gl.NEAREST)
  p['letters']=12;p['grainMap']=13;p['irradiance']=10;p['atlasRect']=11;p['tagGrid']=a.data['atlas']
 def prepare(self,eye):
  self.portal=e=portal_for(self.session,eye)
  if not self.session.active:
   if e:
    building=self.session.bld[e['b']]
    self.owner.scene['cutaway']=tuple(building['mask'])
    self.owner.scene['cutBase']=min(building['base'][2]-.152,.074)
   key=(round(eye[0]/19.),round(eye[1]/19.),round(eye[2]/19.))
   if key!=self.tile:
    self.tile=key
    loc=self.install[:,1:4];dist=loc-np.array(key)*19.
    mask=np.einsum('ij,ij->i',dist,dist)<84.**2
    self.trim=np.concatenate([self.outer]+[transform(unit(self.raw,self.session.data['kits'],int(k)),x,y,z,t)for k,x,y,z,t in self.install[mask]])
    d1=self.windows[:,1:4]-np.array(key)*19.
    selected=np.einsum('ij,ij->i',d1,d1)<53.**2
    self.trim=np.concatenate([self.trim]+[transform(unit(self.raw,self.session.data['kits'],int(k)),x,y,z,t)for k,x,y,z,t in self.windows[selected]])
    self.drawkey=None
  for p in (self.program,self.owner.scene,self.depthProgram):
   if p is None:continue
   if p is not self.owner.scene:
    p['eye']=tuple(eye)
    p['elevator']=self.session.ride if self.session.active and e and e['id'] in LIFTS else 0.
   p['portalA']=gate(e)if e else (0.,0.,0.,0.)
   p['openingA']=(*e['opening'],1+e['floor'],e['id']+1) if e else (0.,0.,0.,0.)
 def sync(self):
  a=self.session;p=self.program
  e=getattr(self,'portal',None)
  key=(a.b['id'],a.floor,a.flight,e and e['id'],a.ride)if a.active else (-1,e and e['id'])
  if self.drawkey!=key:
   self.drawkey=key
   raw=level_geometry(a,self.raw) if a.active else self.trim
   if e:
    parts=[raw]
    if a.active and not (e['id'] in LIFTS and a.ride>.18):parts.append(transform(unit(self.raw,a.data['kits'],e['kit']),*e['world']))
    if not a.active and e['id'] not in LIFTS:parts.append(preview_geometry(a,self.raw,e))
    if e['id'] in LIFTS:
     X,Y,Z,t=gate(e)
     if a.active:Z=a.effective()[2]+a.z
     parts.append(transform(unit(self.raw,a.data['kits'],a.data['cab']),X,Y,Z,t))
    raw=np.concatenate(parts)
   glaz=raw[:,9]==14
   cyl=(raw[:,11].astype('i4')&1)>0
   for group,mask in zip(self.groups,((~glaz)&(~cyl),cyl,glaz)):
    buf=group[0];q=raw[mask]
    if q.nbytes>buf.size:buf.orphan(q.nbytes)
    if len(q):buf.write(q)
    group[2]=len(q)
 def prepass(self,vp):
  self.sync();self.mat(self.depthProgram,'vp',vp)
  self.ctx.enable(gl.CULL_FACE)
  for vao,(_,_,n)in zip(self.zpass,self.groups):
   if n:vao.render(instances=n)
  self.ctx.disable(gl.CULL_FACE)
 def render(self,vp,eye,t):
  ctx=self.ctx;a=self.session;p=self.program;own=self.owner
  if not a.active and eye[2]>130:return
  self.sync();self.mat(p,'vp',vp);p['eye']=tuple(eye)
  p['floorNum']=a.floor+1+a.b.get('offset',0)if a.active else 0
  p['climate']=tuple(own.weather.phase);p['phase']=t
  env=own.skies.mode
  p['sun']=tuple(PROFILES[env][1]);p['fillLight']=VALUES[env][0];p['beam']=VALUES[env][1]
  ctx.enable(gl.DEPTH_TEST|gl.CULL_FACE);ctx.disable(gl.BLEND)
  self.bounce.use(14);self.fixtures.use(15);own.lighting.color.use(16)
  self.irr.use(10);self.rect.use(11);self.signs.use(12);own.tex[-1].use(13)
  if a.active:
   # Opaque original mesh has solid floors. Keep the real view outside the windows.
   ctypes.windll.opengl32.glClear(0x100)
  for i,(buf,obj,n)in enumerate(self.groups):
   if i==2:
    ctx.enable(gl.BLEND);own.fbo.depth_mask=False
   if n:obj.render(instances=n)
  own.fbo.depth_mask=True;ctx.disable(gl.BLEND|gl.CULL_FACE)

