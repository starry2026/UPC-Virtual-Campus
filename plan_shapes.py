"""Shared envelope, ceiling and partition helpers for non-rectangular wings."""
from campus_spaces import *
from shapely.geometry import box as rectangle,Polygon,LineString
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

def build_skin(f,shape,style=0):
 # All entrances are registered on their own segment, including returns
 # opening on a courtyard, with a small collision band at the diagonal edges.
 pts=list(orient(shape,-1).exterior.coords)[:-1]
 f.perimeter(pts,style);f.p['bounds']=list(shape.bounds)
 f.p['footprintArea']=round(shape.area,2)
 for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]):
  span=hypot(u-x,v-y);c=(u-x)/span;s=(v-y)/span
  if abs(c*s)<.0001:
   spans=[(0,span)]
   for idx,a,b,_,_ in f.p['exits']:
    along=(a-x)*c+(b-y)*s
    if abs((a-x)*s-(b-y)*c)>.017 or not 0<along<span:continue
    spans=[(z,t)for l,r in spans for z,t in ((l,min(r,along-1.22)),(max(l,along+1.22),r)) if t-z>.013]
   for l,r in spans:
    f.shell.stop(x+c*(l+r)/2,y+s*(l+r)/2,.137+abs(c)*(r-l),.137+abs(s)*(r-l))
   continue
  n=ceil(span/.32)
  for i in range(n):
   f.shell.stop(x+c*span*(i+.5)/n,y+s*span*(i+.5)/n,.109+abs(u-x)/n,.109+abs(v-y)/n)
 # Slabs at returns are clipped before filling. Avoid stacked coplanar
 # strips underneath the void where the stair turns.
 if shape.equals(shape.envelope) and not shape.interiors:
  f.slabs([shape.bounds]);return
 ys=sorted(set(y for x,y in pts))
 for hole in shape.interiors:ys=sorted(set(ys+[y for x,y in hole.coords]))
 for y,t in zip(ys,ys[1:]):
  if t-y<.01:continue
  row=shape.intersection(LineString([(-240.,(y+t)/2),(240.,(y+t)/2)]))
  diag=any(min(b,d)<t-.0001 and max(b,d)>y+.0001 and abs(l-r)>.001 and abs(b-d)>.001 for loop in (shape.exterior,*shape.interiors) for (l,b),(r,d)in zip(loop.coords,list(loop.coords)[1:]))
  if not diag:
   f.slabs([(p.bounds[0],y,p.bounds[2],t) for p in getattr(row,'geoms',[row]) if p.length>.017]);continue
  n=max(1,ceil((t-y)/.296));delta=(t-y)/n
  lo=shape.intersection(LineString([(-240.,y+.001),(240.,y+.001)]))
  hi=shape.intersection(LineString([(-240.,t-.001),(240.,t-.001)]))
  rings=[]
  for p in getattr(lo,'geoms',[lo]):
   for q in getattr(hi,'geoms',[hi]):
    if p.is_empty or q.is_empty:continue
    left=max(p.bounds[0],q.bounds[0]);right=min(p.bounds[2],q.bounds[2])
    if right-left>.083:rings.append((left,right))
  f.slabs([(l,y,r,t)for l,r in rings])
  for i in range(n):
   z0=y+delta*i;z1=z0+delta
   ray=shape.intersection(LineString([(-240.,.5*(z0+z1)),(240.,.5*(z0+z1))]))
   for p in getattr(ray,'geoms',[ray]):
    if p.is_empty or p.length<.008:continue
    l,r=p.bounds[0],p.bounds[2]
    regions=[(l,r)]
    for a,b in rings:
     regions=[(u,v) for L,R in regions for u,v in ((L,min(R,a)),(max(L,b),R)) if v-u>.007]
    for a,b in regions:f.slabs([(a,z0,b,z1)])
 for loop in shape.interiors:
  for (x,y),(u,v) in zip(loop.coords,list(loop.coords)[1:]):
   outerwall(f.shell,(x,y),(u,v),f.H,(),1)
   count=1 if abs((u-x)*(v-y))<.001 else ceil(hypot(u-x,v-y)/.29)
   for m in range(count):
    f.shell.stop(x+(u-x)*(m+.5)/count,y+(v-y)*(m+.5)/count,abs(x-u)/count+.15,abs(y-v)/count+.15)
 if shape.interiors:f.p['courtyards']=[list(hole.coords) for hole in shape.interiors]
def partition(k,x,y,u,v,H,gaps=(),coat='626e71',glass=True):
 assert abs(x-u)<.001 or abs(y-v)<.001
 L=hypot(u-x,v-y);r=atan2(v-y,u-x);a=Kit();last=0
 for end,after in sorted(gaps)+[(L,L)]:
  if end>last+.01:
   w=end-last;mid=last+w*.5
   a.b(mid,0,0,w,.163,1.047 if glass else H-.117,'e5e3da',WALL)
   a.b(mid,0,.037,w,.185,.157,coat,STONE)
   if glass:
    a.b(mid,0,1.033,w,.175,.084,coat,METAL)
    a.b(mid,0,1.108,w,.059,H-1.331,'98c4cd',GLAZE)
    a.b(mid,0,H-.346,w,.179,.229,'e8e3d7',PLASTER)
    for i in range(ceil(w/1.61)+1):
     a.b(last+w*i/ceil(w/1.61),0,1.04,.052,.124,H-1.241,coat,METAL)
   a.stop(mid,0,w,.195)
  if after>end+.032:
   a.b(.5*(end+after),0,2.448,after-end,.179,H-2.547,'e8e1d4',PLASTER)
   for q in (end,after):a.b(q,0,0,.082,.204,2.509,coat,METAL)
  last=after
 k.add(a,x,y,0,r)

