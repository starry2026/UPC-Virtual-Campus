"""Indoor navigation in the local metre grid of the active wing."""
from pathlib import Path
from types import SimpleNamespace
from math import floor, ceil, cos, sin, atan2, hypot, pi, tau, exp
import json
ROOT=Path(__file__).resolve().parent/'data'/'inside'
RADIUS=.199
def clamp(t):return max(0,min(1,t))
from passage import Passage,LIFTS,xy
class Inside(Passage):
 def __init__(self):
  self.data=json.loads((ROOT/'manifest.json').read_text('utf8'))
  self.bld=self.data['buildings'];self.doors=self.data['doors'];self.plans=self.data['plans']
  self.setup_doors()
  self.hot={v:d for d in self.doors for v in d.get('hot',[])}
  self.active=False;self.b=None;self.floor=0;self.flight=None
  self.nearest=None;self.grace=0.;self.hold=0.;self._grid={}
  self.x=self.y=self.pitch=self.yaw=self.z=self.bob=0.;self.vx=self.vy=0.
  for idx,p in enumerate(self.plans):
   cells={}
   for l,d,r,t in p['blocks']:
    a=(l-RADIUS,d-RADIUS,r+RADIUS,t+RADIUS)
    for x in range(floor((a[0]-.09)/2),floor((a[2]+.09)/2)+1):
     for y in range(floor((a[1]-.09)/2),floor((a[3]+.09)/2)+1):
      cells.setdefault((x,y),[]).append(a)
   self._grid[idx]=cells
 def near(self,p,view=-1):
  self.nearest=None;self.automatic=False
  if self.active or p.flying:return None
  target=self.hot.get(view)
  best=1e8
  for e in self.doors:
   x,y,z,a=e['world'];u,v,h,r=e['out'];t,w,b,_=e['approach']
   dx=x-p.x;dy=y-p.y
   d2=dx*dx+dy*dy
   nearhot=target is e and p.viewName and hypot(p.x-p.viewName[1],p.y-p.viewName[2])<2.2
   if not nearhot and d2>14**2:continue
   d=hypot(dx,dy);dz=min(abs(p.z-z),abs(p.z-h),abs(p.z-b))
   if not nearhot and dz>1.7:continue
   along=dx*sin(r)+dy*cos(r);side=abs(dx*cos(r)-dy*sin(r))
   facing=cos(p.yaw-r)
   close=hypot(p.x-u,p.y-v)
   at=hypot(p.x-t,p.y-w)
   if not nearhot and not (d<4.56 and along>-.81 and side<2.81 or close<2.75 or at<1.83):continue
   score=-1. if nearhot else min(d,close+.648,at+1.445)+dz*.7+side*.37-.65*facing
   if score<best:
    best=score;self.nearest=e
    self.automatic=facing>.62 and ((-.129<along<1.374 and side<1.085)or close<.713)
  return self.nearest
 def outdoors(self,p,idx,show=False):
  self.ride=1.;self.riding=0;self.guide=None;p.threshold=None
  e=self.doors[idx];self.active=False;self.flight=None;self.hold=0.;self.grace=.83
  p.x,p.y,p.z,p.yaw=e['approach']
  p.flying=False;p.on=True;p.eye=p.z+1.65;p.pitch=atan2((e['world'][2] if idx not in (123,124,125) else e['out'][2])-p.z+.062,max(1.6,hypot(e['world'][0]-p.x,e['world'][1]-p.y))) if show else .012
  if not show:p.yaw=(p.yaw+pi)%tau
  p.viewName=(e['title'],p.x,p.y)
  p.vx=p.vy=p.vz=p.dist=0.;p.vertical.clear();p.velocity[:]=0
  self.nearest=e
 def enter(self,idx):
  self.guide=None
  self.entry=e=self.doors[idx];self.b=self.bld[e['b']];self.active=True;self.hold=0.
  self.setfloor(e['floor']);self.x,self.y,self.yaw=e['inside']
  if idx in LIFTS:self.x,self.y=xy(e,0,2.21)
  self.pitch=-.042;self.nearest=None;self.grace=.0
 def setfloor(self,f):
  self.ride=1.;self.riding=0
  self.floor=f;self.z=f*self.b['h'];self.plan=self.plans[self.b['levels'][f]]
  self.flight=None;self.vx=self.vy=self.bob=0.
 def lift(self,df):
  if not self.active:return
  f=max(0,min(self.b['floors']-1,self.floor+df))
  if f==self.floor:return
  self.setfloor(f)
  self.y=0.;self.x=self.plan['stair'][0] if self.plan['stair'] else 0.
  self.yaw=pi*.5 if self.x<=0 else -pi*.5;self.pitch=-.063
 def jump_room(self,step=1,dorm_only=False):
  p=self.plan;rooms=[r for r in p['rooms'] if not dorm_only or r[4]=='dorm']
  if not rooms:return
  now=self.current()
  start=rooms.index(now) if now in rooms else (-1 if step>0 else 0)
  self.focus(rooms[(start+step)%len(rooms)])
 def focus(self,row):
  self.setfloor(self.floor)
  n,x,y,s,what,ki=row
  if self.plan.get('open'):
   self.x,self.y,self.yaw,self.pitch=self.plan['areas'][n-1][4:8]
   self.z+=self.step_z()
  else:
   self.x=x;self.y=y+s*.46;self.yaw=0 if s>0 else pi;self.pitch=-.082
 def sector(self):
  for i,cell in self.plan.get('sectors',{}).items():
   x,y,c,s,l,d,steps=cell;dx=self.x-x;dy=self.y-y
   u=dx*c+dy*s;v=dy*c-dx*s
   if abs(u)<=l and abs(v)<=d:return self.plan['rooms'][int(i)-1],u,steps
  return None,0,()
 def step_z(self):
  x,y=self.x,self.y
  if self.plan.get('featureStair'):
   sx,bot,top,w=self.plan['featureStair']
   if abs(x-sx)<w*.5 and top-.33<=y<=bot+.33:
    return self.b['h']*(clamp((bot-y)/(bot-top))-self.floor)
  if self.plan.get('sectors'):
   _,u,spans=self.sector()
   for l,r,h in spans:
    if l<=u<=r:return h
  if self.plan.get('rotSteps'):
   X,Y,C,S,tiers=self.plan['rotSteps'];u=(x-X)*C+(y-Y)*S;v=(y-Y)*C-(x-X)*S
   for l,d,r,t,h in tiers:
    if l<=u<=r and d<=v<=t:return h
  for l,d,r,t,h in self.plan.get('risers',()):
   if l<=x<=r and d<=y<=t:return h
  return 0.
 def title(self,r):
  return self.plan.get('titles',{}).get(str(r[0])) or self.data['labels'][r[4]]
 def display(self,r):
  if self.plan.get('open') and not self.plan.get('court'):return self.title(r)
  return str((self.floor+1+self.b.get('offset',0))*100+r[0])+'   '+self.title(r)
 def current(self):
  if not self.active or self.flight!=None:return None
  p=self.plan
  if p.get('sectors'):return self.sector()[0]
  if p.get('open'):
   best=None;size=1.e8
   for row,(l,d,r,t,*_) in zip(p['rooms'],p['areas']):
    if l<=self.x<=r and d<=self.y<=t and (r-l)*(t-d)<size:
     best=row;size=(r-l)*(t-d)
   return best
  if not p['rooms'] or abs(self.y)<p['hall']+.053:return None
  for r in p['rooms']:
   if self.y*r[3]>0 and abs(self.x-r[1])<p['W']*.5:return r
  return None
 def at_balcony(self,row):
  p=self.plan
  if not p.get('balcony') or row[4]!='dorm':return False
  if p.get('court'):
   u,v,r,_=p['frames'][str(row[0])]
   return (self.y-v)*cos(r)-(self.x-u)*sin(r)>p['roomDepth']
  return abs(self.y)>p['hall']+p.get('roomDepth',7.32)
 def info(self):
  if not self.active:return '',''
  f=self.floor+1+self.b.get('offset',0)
  label=self.b['name']+'    /    '+(self.b['floorNames'][self.floor] if 'floorNames' in self.b else str(f)+' F')
  p=self.plan;r=self.current()
  if self.on_atrium():desc='中庭大楼梯'
  elif r:desc=(str(100*f+r[0])+'   阳台') if self.at_balcony(r) else self.display(r)
  elif self.riding:desc='升降厅  ↑' if self.riding>0 else '升降厅  ↓'
  elif self.flight!=None:desc='楼梯间'
  elif p.get('story'):desc=p['story']
  elif p['hall']>0:desc='门厅' if abs(self.y)>p['hall'] else '走廊'
  else:desc=self.data['labels'].get(self.b['kind'],'服务厅')
  return label,desc
 def on_atrium(self):
  step=self.plan.get('featureStair')
  if not step:return False
  sx,bot,top,w=step
  return abs(self.x-sx)<w*.5 and top-.33<=self.y<=bot+.33
 def blocked(self,x,y):
  if self.elevator_block(x,y):return True
  limit=self.aperture(x,y)
  if limit!=None:return limit
  p=self.plan
  if p.get('featureStair'):
   sx,bot,top,w=p['featureStair']
   if abs(x-sx)<w*.5-.238 and top-.342<y<bot+.342:
    if self.floor==1 and y>bot-.7:return True
    if self.floor==0 and y<top+.7:return True
    return False
  if abs(x)>p['L']*.5-.297 or abs(y)>p['D']*.5-.297:return True
  j=self.floor
  if self.flight!=None:
   t=p['stair']
   if t:j=self.flight+int((x-t[0])*t[1]>0)
  idx=self.b['levels'][j]
  for l,d,r,t in self._grid[idx].get((floor(x/2),floor(y/2)),()):
   if l<x<r and d<y<t:return True
  return False
 def stair(self):
  p=self.plan
  if self.on_atrium():
   _,bot,top,_=p['featureStair']
   j=int(self.y<.5*(bot+top))
   if j!=self.floor:self.floor=j;self.plan=self.plans[self.b['levels'][j]]
   self.z=self.floor*self.b['h']+self.step_z()
   return
  if not p['stair']:return
  x,s,run,start,w,d=p['stair'];u=(self.x-x)*s;t=self.y*s-p['hall']
  if self.flight==None and abs(u)<w*.5-.045 and .025<t<d:
   j=self.floor-int(u>0)
   if 0<=j<self.b['floors']-1:self.flight=j
  if self.flight!=None:
   if t<=.021:
    self.setfloor(self.flight+int(u>0))
   else:
    f=clamp((t-start)/run)*.5
    k=self.flight+(1-f if u>0 else f)
    self.z=k*self.b['h']
    j=self.flight+int(k>=self.flight+.5 and u>0)
    if j!=self.floor:self.floor=j;self.plan=self.plans[self.b['levels'][j]]
 def exit_near(self,reach=1.86):
  if self.flight!=None:return None
  for i,x,y,nx,ny in self.plan['exits']:
   if hypot(x-self.x,y-self.y)<reach:return i
  return None
 def advance(self,dx,dy):
  steps=max(1,ceil(hypot(dx,dy)/.056))
  for _ in range(steps):
   if self.riding:return None
   x0,y0=self.x,self.y
   nx=self.x+dx/steps;ny=self.y+dy/steps
   if self.plan.get('open') and not self.blocked(nx,ny):self.x,self.y=nx,ny
   else:
    if not self.blocked(nx,self.y):self.x=nx
    if not self.blocked(self.x,ny):self.y=ny
   self.stair()
   if self.flight==None and (self.plan.get('risers') or self.plan.get('sectors')):self.z=self.floor*self.b['h']+self.step_z()
   ix=self.after_step(x0,y0)
   if ix!=None:return ix
  return None
 def move(self,dt,f,r,run,dx,dy,sens):
  self.yaw=(self.yaw+dx*sens)%tau;self.pitch=max(-1.537,min(1.528,self.pitch-dy*sens))
  if self.lift_tick(dt):return None
  self.bob*=exp(-dt*10.)
  self.grace=max(0.,self.grace-dt);speed=(4.147 if run else 2.366)/max(hypot(f,r),1.)
  c,s=cos(self.yaw),sin(self.yaw);a=1-exp(-dt*19)
  self.vx+=((f*s+r*c)*speed-self.vx)*a
  self.vy+=((f*c-r*s)*speed-self.vy)*a
  return self.advance(self.vx*dt,self.vy*dt)

