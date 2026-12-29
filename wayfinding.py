"""Routing inside a furnished open plan. Walking remains fully collision-tested.
Flight geometry connects two specific storeys. It is never a corridor shortcut.
"""
import heapq
from math import hypot,floor,ceil
from passage import xy

def crossings(a,j,A,B):
 index=a.b['levels'][j];p=a.plans[index]
 boxes=a._grid[index]
 X,Y=p['L']/2-.297,p['D']/2-.297
 core,s,_,_,w,depth=p['stair'] or (1.e7,1,0,0,0,0);hall=p['hall']
 def free(x,y):
  if abs(x)>X or abs(y)>Y:return False
  if abs(x-core)<w/2-.017 and hall+.018<y*s<hall+depth:return False
  for l,t,r,b in boxes.get((floor(x*.5),floor(y*.5)),()):
   if l-.059<x<r+.059 and t-.059<y<b+.059:
    if l<x<r and t<y<b or abs(A[0]-x)+abs(A[1]-y)>.55:return False
  return True
 def line(start,end):
  x,y=start;dx=end[0]-x;dy=end[1]-y
  count=ceil(hypot(dx,dy)/.054)
  for i in range(1,count+1):
   if not free(x+dx*i/count,y+dy*i/count):return False
  return True
 if line(A,B):return [B]
 # Fast paths along the central arcade, or the back of a bank of tables.
 for via in ((A[0],B[1]),(B[0],A[1]),(A[0],0.),(B[0],0.)):
  if line(A,via) and line(via,B):return [via,B]
 if not free(*B):return []
 for step,limit in ((.331,231000),(.166,510000)):
  x0,y0=A;x1,y1=B
  def coord(t):return (x0+t[0]*step,y0+t[1]*step)
  score={(0,0):0.};prev={};queue=[(0.,0.,(0,0))];clear={}
  def allowed(x,y):
   k=x,y
   if k not in clear:clear[k]=free(*coord(k))
   return clear[k]
  while queue and len(score)<limit:
   _,cost,key=heapq.heappop(queue)
   if score[key]!=cost:continue
   x,y=coord(key)
   if hypot(x1-x,y1-y)<step*3.8 and line((x,y),B):
    chain=[B]
    while key in prev:chain.append(coord(key));key=prev[key]
    # Farthest continuously visible vertex along the traced path.
    out=[];start=A;idx=len(chain)-1
    while idx>=0:
     v=idx
     while v>0 and line(start,chain[v-1]):v-=1
     start=chain[v];out.append(start);idx=v-1
    return out
   i,h=key
   for dx,dy in ((1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1),(1,1),(-1,-1)):
    nx,ny=i+dx,h+dy;nk=nx,ny
    u=cost+(1.41421356 if dy and dx else 1.)
    if score.get(nk,1.e8)<=u or not allowed(nx,ny):continue
    if dx and dy and (not allowed(i,ny)or not allowed(nx,h)):continue
    prev[nk]=key;score[nk]=u
    heuristic=hypot(x1-x0-nx*step,y1-y0-ny*step)/step
    heapq.heappush(queue,(u+1.18*heuristic,u,nk))
 return []

def open_route(a,e):
 floor=a.floor;curr=(a.x,a.y);out=[]
 if a.on_atrium():
  x,bot,top,w=a.plan['featureStair']
  floor=0 if e['floor']==0 else 1
  curr=(x,bot+.773 if floor==0 else top-.773)
  out=[(x,a.y),curr]
 def stair(i):
  p=a.plans[a.b['levels'][i]]
  X,s,run,t,width,_=p['stair']
  return X,width*.241*s,(p['hall']+run+t+.718)*s
 if a.flight is not None:
  X,v,land=stair(a.flight)
  side=1 if (a.x-X)*v>0 else -1
  direction=1 if e['floor']>a.flight else -1
  if side!=direction:
   if abs(a.y)<abs(land)-.26:out.append((X+side*v,land))
   out.append((X+direction*v,land))
  else:out.append((X+direction*v,a.y))
  curr=(X+direction*v,0.);out.append(curr)
  floor=a.flight+int(direction>0)
 while floor!=e['floor']:
  X,v,land=stair(floor)
  direction=1 if floor<e['floor'] else -1
  enter=(X-direction*v,0.);leave=(X+direction*v,0.)
  approach=crossings(a,floor,curr,enter)
  if not approach:return []
  out+=approach+[(enter[0],land),(leave[0],land),leave]
  floor+=direction;curr=leave
 dest=xy(e,0.,1.203)
 leg=crossings(a,floor,curr,dest)
 if not leg:return []
 return out+leg+[xy(e,0.,-.46)]

