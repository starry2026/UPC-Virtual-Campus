"""Door-local metric transforms shared by walking, rendering and route guidance.
s is the horizontal offset to the right when entering, t is positive indoors.
Both sides use the same crossing plane and the same normal, eye height and FOV.
"""
from math import sin,cos,hypot,pi,atan2,exp,tau
from types import SimpleNamespace
SILL=-.20
EYE=1.637
LIFTS=(123,124,125)
def sat(t):return max(0.,min(1.,t))
def smooth(t):
 t=sat(t);return t*t*(3.-2.*t)
def turn(a):return (a+pi)%tau-pi
def basis(t):return cos(t),sin(t)
def gate(e):
 x,y,z,t=e['world']
 if e['id']in LIFTS:z=e['out'][2]+.034
 return (x,y,z,t)
def uv(e,x,y):
 u,v,_,t=e['world'];c,s=basis(t)
 return (x-u)*c+(y-v)*s,(y-v)*c-(x-u)*s
def point(e,u,v):
 x,y,z,t=gate(e);c,s=basis(t)
 return x+u*c-v*s,y+u*s+v*c
def width(e):return max(.315,min(.794,e['opening'][0]*.447-.191,.606 if e['style']==2 else .81))
def local(e,x,y):
 X,Y,n,m=e['jamb'];return (x-X)*(-m)+(y-Y)*n,(X-x)*n+(Y-y)*m
def xy(e,u,v):
 X,Y,n,m=e['jamb'];return X-m*u-n*v,Y+n*u-m*v
def doorframe(e,h,progress=1.,level=0):
 X,Y,w,t=gate(e);x,y,n,m=e['jamb'];r=t+atan2(-n,-m)
 if e['id']in LIFTS:w+=smooth((progress-.18)/.64)*(e['world'][2]-w+level*h)-level*h
 c,s=basis(r)
 return X-c*x+s*y,Y-s*x-c*y,w-h*e['floor'],r
def nearoutside(a,x,y,z):
 option=None;best=52.
 for e in a.doors:
  X,Y,H,_=gate(e)
  d=(x-X)**2+(y-Y)**2
  if d>=best or abs(z-H)>2.27:continue
  u,v=uv(e,x,y)
  if -6.31<v<.42 and abs(u)<2.073:
   option=e;best=d
 return option
def pathground(world,e,x,y):
 base=world.surface(x,y)
 if e is None:return base
 u,v=uv(e,x,y);lim=width(e)
 if v< -2.1:return base
 if abs(u)>lim:
  if v>-.515 and abs(u)<lim+.26:return 99.
  return base
 if v>.331:return 99.
 if v>=-.395:return gate(e)[2]
 d=max(1.14,min(2.08,hypot(e['out'][0]-e['world'][0],e['out'][1]-e['world'][1])+.373))
 if v< -d:return base
 target=base if base<86 and abs(base-e['out'][2])<.92 else e['out'][2]
 p=smooth((-v-.395)/(d-.395))
 return gate(e)[2]*(1-p)+p*target
class Passage:
 def setup_doors(self):
  self.guide=None;self.bridge=None;self.ride=1.;self.riding=0;self.arrived=False
  for e in self.doors:
   b=self.bld[e['b']];q=self.plans[b['levels'][e['floor']]]
   e['jamb']=next(row[1:]for row in q['exits']if row[0]==e['id'])
 def nearest_frame(self):
  if not self.active or self.flight!=None:return
  best=1.e5;result=None;p=self.plan
  for i,X,Y,n,m in p['exits']:
   e=self.doors[i];u,v=local(e,self.x,self.y);cost=abs(u)*1.77+abs(v)
   if p.get('open'):
    if abs(u)>3.71 or v>5.84:continue
   elif p['hall']:
    if n and (abs(self.y)>p['hall']+.07 or v>8.92):continue
    if m and (abs(u)>p['W']*.5-.055 or v>p['D']*.5+1.003):continue
   elif len(p['exits'])>1 and (abs(u)>5.89 or v>6.38):continue
   if -.625<v and cost<best:best=cost;result=e
  return result
 def effective(self):
  e=self.nearest_frame()
  return doorframe(e,self.b['h'],self.ride,self.floor) if e else self.b['base']
 def pose(self):
  X,Y,Z,t=self.effective();c,s=basis(t)
  return SimpleNamespace(x=X+self.x*c-self.y*s,y=Y+self.x*s+self.y*c,eye=Z+self.z+EYE+self.bob,
                         yaw=self.yaw-t,pitch=self.pitch)
 def zoom(self,p):
  if self.active:
   e=self.nearest_frame()
   if not e:return 1.093
   u,v=local(e,self.x,self.y)
   return 1.093-.143*(1.-smooth((v-SILL)/3.25))*(1.-smooth((abs(u)-.82)/.724))
  e=getattr(p,'threshold',None)
  if not e or p.flying:return .8391
  u,v=uv(e,p.x,p.y)
  return .8391+.1109*(1.-smooth((SILL-v)/2.9))*(1.-smooth((abs(u)-.82)/.724))
 def prepare_step(self,p):
  p.threshold=nearoutside(self,p.x,p.y,p.z)if not p.flying and not self.active else None
  self.bridge=p.threshold
  if p.threshold:self.was=uv(p.threshold,p.x,p.y)
 def crossed(self,p):
  e=getattr(p,'threshold',None)
  if not e or p.flying or self.active:return False
  u,t=uv(e,p.x,p.y)
  if self.was[1]>SILL+1e-6 or t<SILL or abs(u)>width(e)+.001 or abs(p.z-gate(e)[2])>.25:return False
  # Preserve the small residual step, lateral offset, world orientation and velocity.
  self.enter(e['id']);self.x,self.y=xy(e,u,t)
  self.ride=0. if e['id']in LIFTS else 1.;self.riding=0;self.arrived=False
  r=doorframe(e,self.b['h'],self.ride,self.floor)[3];c,s=basis(r)
  self.yaw=p.yaw+r;self.pitch=p.pitch;self.grace=0.
  self.vx=c*p.vx+s*p.vy;self.vy=c*p.vy-s*p.vx
  self.bob=max(-.22,min(.22,p.eye-gate(e)[2]-EYE))
  p.threshold=None;self.bridge=None
  return True
 def walk_out(self,p,idx):
  e=self.doors[idx];X,Y,Z,t=doorframe(e,self.b['h'],self.ride,self.floor);c,s=basis(t)
  p.x=X+c*self.x-s*self.y;p.y=Y+s*self.x+c*self.y
  p.z=Z+self.z;p.eye=p.z+EYE+self.bob;p.yaw=self.yaw-t;p.pitch=self.pitch
  p.vx=self.vx*c-self.vy*s;p.vy=self.vy*c+self.vx*s
  p.flying=False;p.on=True;p.vz=0.;p.threshold=e
  p.velocity[:]=0;p.vertical.clear();p.viewName=(e['title'],p.x,p.y)
  self.active=False;self.bridge=e;self.nearest=e
  self.flight=None;self.hold=0.;self.grace=.0;self.riding=0
 def aperture(self,x,y):
  if self.flight!=None:return None
  for idx,u,v,n,m in self.plan['exits']:
   e=self.doors[idx];a,d=local(e,x,y)
   if not -.61<=d<.622:continue
   if abs(a)<=width(e):return False
   if d<=.284 and abs(a)<max(1.31,e['opening'][0]*.58):return True
  return None
 def elevator_block(self,x,y):
  if self.b['id']not in (34,35,65) :return False
  e=self.doors[self.b['doors'][0]];u,t=local(e,x,y)
  if -.276<t<1.883 and .75<abs(u)<1.187:return True
  if abs(u)<1.131:
   if t<.123 and self.ride>0.:return True
   if 1.421<t<2.022 and (self.ride<1. or abs(u)>.569):return True
  return False
 def lift_tick(self,dt):
  if not self.riding:return False
  self.ride=sat(self.ride+self.riding*dt/(3.14+1.22*self.floor))
  self.vx=self.vy=0.
  if self.ride in (0.,1.):self.riding=0
  return True
 def after_step(self,x0,y0):
  if self.flight!=None:return
  for i,x,y,n,m in self.plan['exits']:
   e=self.doors[i];u,d=local(e,self.x,self.y);_,old=local(e,x0,y0)
   if abs(u)>width(e)+.00001:continue
   if i in LIFTS:
    if self.ride==0 and old<.704<=d:self.riding=1
    elif self.ride==1 and old>1.132>=d:self.riding=-1
    if self.riding:return
   if d<SILL and old>=SILL-1.e-6:return i

