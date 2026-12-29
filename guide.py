"""Guided walks share the exact same collision and threshold rules as the keyboard."""
import heapq
from math import hypot,atan2,cos,sin,ceil
from passage import gate,xy,uv,point,local,smooth,turn,LIFTS,SILL,width,pathground
def direct(a,start,end):
 x,y=start;u,v=end;dx=u-x;dy=v-y
 count=ceil(hypot(dx,dy)/.066)
 for i in range(1,count+1):
  if a.blocked(x+dx*i/count,y+dy*i/count):return False
 return True

def detour(a,start,end):
 # Most routes are straight. Only search a grid when inside a furnished room,
 # beside a swimming pool, or behind a piece of furniture.
 if direct(a,start,end):return [end]
 step=.136 if a.plan['hall'] else .206
 def coords(k):return (start[0]+k[0]*step,start[1]+k[1]*step)
 dist={(0,0):0.};prev={};todo=[(0.,0.,(0,0))]
 while todo and len(dist)<30500:
  cost,g,k=heapq.heappop(todo)
  if g!=dist[k]:continue
  u,v=coords(k)
  if hypot(end[0]-u,end[1]-v)<step*4.7 and direct(a,(u,v),end):
   path=[end]
   while k in prev:path.append(coords(k));k=prev[k]
   route=[];here=start
   while path:
    i=next((j for j,p in enumerate(path)if direct(a,here,p)),len(path)-1)
    here=path[i];route.append(here);path=path[:i]
   return route
  for dx,dy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)):
   nk=k[0]+dx,k[1]+dy;nd=g+(1.41421356 if dx and dy else 1.)
   if nd>=dist.get(nk,1.e6):continue
   x,y=coords(nk)
   if a.blocked(x,y):continue
   if dx and dy and (a.blocked(x,v)or a.blocked(u,y)):continue
   # A normal route may pass the stair doors but must not cross a flight.
   if a.plan['stair'] and a.flight==None:
    X,s,_,_,W,_=a.plan['stair']
    if abs(x-X)<W/2-.038 and y*s>a.plan['hall']+.022:continue
   prev[nk]=k;dist[nk]=nd
   heapq.heappush(todo,(nd+1.037*hypot(end[0]-x,end[1]-y)/step,nd,nk))
 return []

def route(a,e):
 p=a.plan;hall=p['hall'];floor=a.floor;x0=a.x;y0=a.y
 path=[];X,Y,n,m=e['jamb']
 if p.get('open'):
  from wayfinding import open_route
  return open_route(a,e)
 if not hall:
  # The cabin may already be on its way up or down.
  if e['id']in LIFTS and local(e,a.x,a.y)[1]<1.79:
   if a.riding==1 or (a.ride==1 and local(e,a.x,a.y)[1]<=1.14):path.append(xy(e,0,1.369))
  else:
   stage=xy(e,0.,2.17 if e['id']in LIFTS else .676)
   if local(e,x0,y0)[1]>.87 or abs(local(e,x0,y0)[0])>width(e):path=detour(a,(x0,y0),stage)
  return path+[xy(e,0.,-.46)]
 if floor==e['floor'] and a.flight==None:
  u,d=local(e,x0,y0)
  if abs(u)<width(e) and d<=(abs(Y)+.01 if m else 3.) and direct(a,(x0,y0),xy(e,.0,.339)):
   return [xy(e,0.,-.46)]
 Xs,s,run,t,w,_=p['stair']
 v=w*.241*s;land=(hall+run+t+.718)*s
 if a.flight!=None:
  side=1 if (x0-Xs)*s>0 else -1
  target=1 if e['floor']>a.flight else -1
  if side!=target:
   if y0*s<abs(land)-.26:path.append((Xs+side*v,land))
   path.append((Xs+target*v,land))
  elif y0*s>hall+.53:path.append((Xs+target*v,y0))
  path.append((Xs+target*v,0.));floor=a.flight+int(target>0)
 elif abs(y0)>hall-.281:
  cx=round((x0+p['L']*.5)/p['W']-.5)*p['W']-p['L']*.5+p['W']*.5
  cx=max((p['W']-p['L'])*.5,min((p['L']-p['W'])*.5,cx))
  if abs(y0)<=hall:cx=x0
  path+=detour(a,(x0,y0),(cx,0.))
 while floor!=e['floor']:
  direction=1 if floor<e['floor'] else -1
  path.extend([(Xs-direction*v,0.),(Xs-direction*v,land),(Xs+direction*v,land),(Xs+direction*v,0.)])
  floor+=direction
 if m:path.append((X,0.))
 elif abs((path[-1][1] if path else y0))>.11:path.append((X-2.22*n,0.))
 return path+[xy(e,0.,-.46)]

def face(o,dx,dy,dt):
 diff=turn(atan2(dx,dy)-o.yaw)
 delta=dt*min(3.043,10.7*abs(diff))
 o.yaw+=max(-delta,min(delta,diff))
 o.pitch+=max(-dt*1.07,min(dt*1.07,(-.073-o.pitch)*dt*5.4))
 return 1.-smooth((abs(diff)-.27)/1.42)

def closest_open_exit(a):
 # A gallery link may land on a different floor than the primary doorway.
 # Compare actual unobstructed walking lengths for doors on the closest level.
 group=[a.doors[i] for i in a.b['doors']]
 best=None
 for k in sorted(set(abs(e['floor']-a.floor)for e in group)):
  for e in group:
   if abs(e['floor']-a.floor)!=k:continue
   path=route(a,e)
   if not path:continue
   points=[(a.x,a.y),*path]
   cost=sum(hypot(u-x,v-y)for (x,y),(u,v) in zip(points,points[1:]))
   if best is None or cost<best[0]:best=(cost,e,path)
  if best is not None:return best[1:]
 return a.entry,route(a,a.entry)
def begin(a,p,e,leaving):
 if leaving:
  if e is None and a.plan.get('open'):e,targets=closest_open_exit(a)
  else:
   e=e or a.entry
   targets=route(a,e)
 else:
  s,t=uv(e,p.x,p.y);targets=[]
  if abs(s)>.58 and t> -2.32:targets.append(point(e,0.,-1.65))
  elif abs(s)>.189 and t< -2.32:targets.append(point(e,0.,-1.25))
  targets.append(point(e,0.,.094))
 a.guide={'e':e,'out':leaving,'targets':targets,'speed':0.,'blocked':0.}
 a.vx=a.vy=p.vx=p.vy=0.

def progress(a,p,dt):
 g=a.guide;e=g['e'];out=g['out'];path=g['targets'];inside=a.active
 o=a if inside else p
 dt=max(.00001,min(.05,dt))
 if inside:
  a.bob*=max(0.,1.-dt*9.)
  if a.lift_tick(dt):return
 while path and hypot(path[0][0]-o.x,path[0][1]-o.y)<.007:path.pop(0)
 if not path:
  a.vx=a.vy=p.vx=p.vy=0.;a.guide=None;return
 X,Y=path[0];x=o.x;y=o.y
 dx=X-x;dy=Y-y;d=hypot(dx,dy)
 speed=(3.41 if inside else 3.35) if not (inside!=out) else 2.68
 if inside and a.flight!=None:speed=2.27
 if len(path)==1 and inside!=out:speed=min(speed,.39+3.1*d)
 v=face(o,dx,dy,dt)*speed
 g['speed']=max(g['speed']-dt*16.,min(v,g['speed']+dt*8.7))
 length=min(d,dt*g['speed'])
 if length<.000002:return
 vx=dx/d*length/dt;vy=dy/d*length/dt
 if inside:
  a.vx=vx;a.vy=vy
  ix=a.advance(vx*dt,vy*dt)
  p.dist+=hypot(a.x-x,a.y-y);p.vx=vx;p.vy=vy
  if ix is not None:
   a.walk_out(p,ix);g['targets']=[point(a.doors[ix],0.,-1.462)];g['blocked']=0.
   return
 else:
  a.prepare_step(p);p.vx=vx;p.vy=vy
  c=cos(p.yaw);s=sin(p.yaw)
  p.step(dt,(vx*s+vy*c)/3.35,(vx*c-vy*s)/3.35,False,False)
  if a.crossed(p):
   e=a.entry;g['targets']=[xy(e,0.,2.21 if e['id']in LIFTS else .754 if e['id']==120 else 1.203)]
   a.guide=g;g['blocked']=0.
   return
  a.near(p)
 moved=hypot(o.x-x,o.y-y)
 g['blocked']=g['blocked']+dt if moved<length*.098 else 0.
 if g['blocked']>.21:
  # Preserve the exact position on unexpected obstacles. No fallback warp.
  a.guide=None;p.vx=p.vy=a.vx=a.vy=0.

