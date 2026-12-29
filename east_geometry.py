"""Curving envelopes and stepped public volumes of the East Library.
The local frame has its origin 52 m east of the model's west entrance.
Registration follows the existing exterior, design plans 009-011 and photos.
"""
from campus_spaces import *
from shapely.geometry import Polygon,LineString,box as rect,Point
from shapely.affinity import rotate
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
from types import SimpleNamespace
from functools import lru_cache
from math import dist

# The linked north auditorium has a different axis than the entrance gallery.
theta=.517;C=cos(theta);S=sin(theta);X0=-38.088;Y0=76.811
tx=X0+32.56*C+75.*S;ty=Y0+32.56*S-75.*C
def world(x,y):return tx+C*x-S*y,ty+S*x+C*y
def rect_world(l,d,r,t):return [world(u,v)for u,v in [(l,t),(r,t),(r,d),(l,d)]]
hallVoid=Polygon(rect_world(-49.746,54.321,-15.36,95.84))

def softened(points,it=2):
 a=np.array(points,dtype='f8')
 for j in range(it):
  b=np.roll(a,-1,axis=0)
  a=np.stack([.773*a+.227*b,.227*a+.773*b],1).reshape(-1,2)
 return Polygon(a)
def envelope(f):
 j=f.j;p=f.p;H=f.H
 # Opening at X=-52 is kept as a straight tangential portal.
 if j==0:
  wing=[(-78.,-35),(-85,-11),(-71,24),(-48,36),(-34.,58),(-10,58),(-14,18),(-6,8),(17,13),(46,29),(62,-9),(55,-35),(21,-55),(-33,-55),(-60,-50)]
 elif j==1:
  wing=[(-82,-31),(-63,-57),(-25,-64),(22,-57),(57,-40),(68,-9),(44,26),(2,43),(-11,53),(-13,66),(-47,61),(-55,34),(-79,25),(-82,17),(-51,12),(-51,-15),(-75,-24)]
 else:
  wing=[(-44,15),(-43,-17),(-28,-27),(1,-41),(30,-24),(45,10),(34,33),(12,55),(-17,54),(-29,68),(-49,57),(-44,32)]
 body=softened(wing)
 if j==0:
  body=body.difference(rect(-106.,-10.57,-52.,10.57))
  body=body.union(rect(-52.,-10.,-38.,10.))
 if j==2:
  # Leave an observation gallery around the roof light, not a third
  # identical reading plate covering the lower terraces.
  body=body.union(softened([(-43.7,-23.5),(-43.7,5.2),(-16.,6.3),(-12.1,-25.9)]))
 neck=softened([(-49.,31.),(-52.,55.),(-46.,73.),(-10.,68.),(-11.,53.),(-13.4,27.),(-21.,18.)])
 north=Polygon(rect_world(-51.74,52.1,-13.39,97.4)).buffer(1.96,quad_segs=3)
 outline=orient(unary_union((body,neck,north)).buffer(0).simplify(.135),-1)
 assert outline.is_valid and outline.geom_type=='Polygon'
 f.envelope=outline
 f.p['bounds']=list(outline.bounds)
 f.p['footprintArea']=round(outline.area,1)
 f.p['L']=2*max(abs(outline.bounds[0]),abs(outline.bounds[2]))+1.819
 f.p['D']=2*max(abs(outline.bounds[1]),abs(outline.bounds[3]))+1.819
 points=list(outline.exterior.coords)[:-1]
 f.perimeter(points,1)
 # Narrow collision segments follow the window line. A long rotated
 # glass wall would otherwise block an entire triangular piece of floor.
 for (x,y),(u,v)in zip(points,points[1:]+points[:1]):
  n=max(1,ceil(hypot(u-x,v-y)/.318))
  for i in range(n):
   a=x+(u-x)*(i+.5)/n;b=y+(v-y)*(i+.5)/n
   if j==0 and abs(a+52)<.024 and abs(b)<1.198:continue
   f.shell.stop(a,b,.138+abs(u-x)/n,.138+abs(v-y)/n)
 # Continuous white spandrel, timber cap and a perimeter lighting track.
 for (x,y),(u,v)in zip(points,points[1:]+points[:1]):
  w=hypot(u-x,v-y);a=atan2(v-y,u-x)
  X=(x+u)/2;Y=(y+v)/2
  f.shell.b(X,Y,H-.468,w+.05,.246,.427,'f2f1ea',PLASTER,a)
  f.shell.b(X-.24*sin(a),Y+.24*cos(a),H-.319,w+.011,.041,.044,'eff4df',LIGHT,a)
 if j==0:assert outline.boundary.distance(Point(-52,0))<.001
 def fits(x,y,w=1,d=1,a=0):
  footprint=rect(x-w/2,y-d/2,x+w/2,y+d/2)
  if a:footprint=rotate(footprint,a,origin=(x,y),use_radians=True)
  return outline.contains(footprint)
 return fits

def slabs(f):
 # Sweep wall-to-wall runs rather than covering the plaza and the hillside
 # with a rectangular floor. All level openings are clipped before the sweep.
 for upper in (0,1):
  holes=[rect(*p)for p in ([f.sbox]+(f.ceils if upper else f.voids))]
  if (upper and f.j==1)or (not upper and f.j==2):holes.append(hallVoid)
  cut=f.envelope.buffer(.036).difference(unary_union(holes))
  # Fill the interior with broad, contiguous slabs. Only the curved
  # perimeter needs narrow strips. This avoids grazing-angle banding and
  # wasted lightmap borders on columns of 40 cm pieces.
  def add(l,b,r,t):
   if r-l<.005 or t-b<.005:return
   if upper:f.shell.b((l+r)/2,(b+t)/2,f.H-.135,r-l,t-b,.117,'eeeae4',PLASTER,tag=812)
   else:f.shell.b((l+r)/2,(b+t)/2,-.127,r-l,t-b,.127,'d2d1ca',STONE,tag=812)
  ys=[cut.bounds[1],cut.bounds[3]]
  for hole in holes:ys.extend([hole.bounds[1],hole.bounds[3]])
  ys=sorted(set(ys))
  for y,t in zip(ys,ys[1:]):
   bands=max(1,ceil((t-y)/9.61));dh=(t-y)/bands
   for n0 in range(bands):
    base=y+n0*dh;top=base+dh
    n=max(1,ceil(dh/.406));strip=dh/n
    rows=[];overlap=None
    for i in range(n):
     m=base+strip*(i+.5)
     row=cut.intersection(LineString([(-122,m),(123,m)]))
     iv=[(p.bounds[0],p.bounds[2]) for p in getattr(row,'geoms',[row]) if not p.is_empty and p.length>.003]
     rows.append(iv)
     if overlap is None:overlap=iv
     else:overlap=[(max(l,a),min(r,b)) for l,r in overlap for a,b in iv if min(r,b)>max(l,a)+.017]
    for l,r in overlap:add(l,base,r,top)
    for i,iv in enumerate(rows):
     for l,r in iv:
      u=l
      for a,b in sorted(overlap):
       if a>=r or b<=l:continue
       add(u,base+i*strip,a,base+(i+1)*strip);u=b
      add(u,base+i*strip,r,base+(i+1)*strip)

def auditorium_kit(H):
 from reading_halls import concert
 hall=Kit('大厅 · 报告厅声学装修与座席')
 stairs=[];zone=[]
 proxy=SimpleNamespace(shell=hall,H=H,step=lambda *v:stairs.append(list(v)),zone=lambda *v:zone.append(v))
 concert(proxy)
 # A continuous acoustic lining behind the suspended ceiling and wall fins.
 # The model streams one floor at a time, so the full liner is shared by
 # both the stalls and the upper gallery to avoid a view through the shell.
 cx=-32.56
 hall.b(cx,75.01,12.482,34.986,42.139,.213,'494039',CLOTH)
 hall.b(cx,95.61,0.,34.859,.323,12.592,'754c35',WOOD)
 hall.b(cx,54.439,2.824,34.771,.362,9.789,'926039',WOOD)
 hall.stop(cx,95.61,34.859,.36)
 for s in (-1,1):
  x=cx+s*17.287
  hall.b(x,75.01,0,.317,42.2,12.583,'8a5c40',WOOD)
  hall.stop(x,75.01,.315,42.2)
  # Rear entry, side aisles and double doors at the two ends.
  for u,w in ((7.469,12.19),(16.664,1.344)):
   hall.b(cx+s*u,54.439,0,w,.372,2.855,'7a4f38',WOOD)
   hall.stop(cx+s*u,54.439,w,.37)
  for u in (13.528,16.073,1.314):
   hall.b(cx+s*u,54.44,0,.107,.411,2.843,'dba965',WOOD)
  for u in (14.782,):
   hall.tag(cx+s*u,54.221,3.135,1.069,.295,'入 场','624435','ffe0a1')
   hall.tag(cx+s*u,54.658,3.135,1.194,.295,'出口  EXIT','1c634e','fffadb',pi)
  for i in range(18):
   u=cx+s*(.444+i*.884)
   v=54.81+.99*(1-((u-cx)/16.22)**2)
   hall.b(u,v,5.152,.864,.443,2.039,'ad774a' if i%2 else '93613f',WOOD)
   hall.b(u,v+.237,5.139,.881,.147,.083,'f9d799',LIGHT)
   hall.b(u,v+.095,7.203,.889,.363,.111,'d8a769',WOOD)
   hall.b(u,54.746,7.691,.681,.273,3.321,'734e37',WOOD)
   hall.b(u,54.774,7.45,.88,.263,.077,'ffdeb1',LIGHT)
 hall.b(cx,54.771,7.649,8.641,.225,2.169,'333d3e',CLOTH)
 for i in (-2,0,2):
  hall.b(cx+i*1.291,54.919,7.703,2.38,.064,1.84,'283339',GLASS)
  hall.b(cx+i*1.291,54.933,8.841,1.942,.057,.039,'e8d8ae',LIGHT)
 hall.b(cx,54.849,7.571,8.679,.371,.157,'d89f6c',WOOD)
 for i in range(6):
  yy=61.229+5.376*i
  hall.b(cx,yy,11.737,33.925,.149,.335,'423e36',METAL)
  for m in range(-4,5):
   hall.post(cx+3.679*m,yy,11.562,.159,.212,'353336',METAL)
   hall.post(cx+3.679*m,yy,11.539,.094,.047,'ffebbb',LIGHT)
 # Shallow curved GRG side reflectors. Position, camber and skin colour
 # change with height. They stay above the egress aisles.
 for s in (-1,1):
  for h in range(5):
   def loc(i):
    y=56.81+i*1.316
    return -32.53+s*(16.056-.48*sin(.161*y+h*.36)-.23*cos(.351*y)),y,4.61+1.147*h+.342*cos(.221*y+.627*h)
   for i in range(29):
    u,y,z=loc(i);a,v,t=loc(i+1)
    r=atan2(v-y,a-u);w=dist((u,y),(a,v))
    hall.b((a+u)/2,(y+v)/2,.5*(z+t),w+.077,.552,.651,'f0dfbe' if h%2 else 'f4ebdc',PLASTER,r)
    hall.b((a+u)/2-s*.261,(y+v)/2,.5*(z+t)-.034,w+.074,.14,.072,'f4cd8e',LIGHT,r)
  # Three suspended line arrays aimed at the raked seating.
  for i in range(8):
   u=-32.56+s*11.04;y=82.561-.477*cos(i*.115)
   hall.b(u,y,5.81-i*.338,.722,.583,.315,'212629',METAL,pitch=.111-i*.046)
   hall.b(u,y-.291,5.837-i*.338,.632,.037,.235,'14191c',CLOTH,pitch=.111-i*.046)
  for i in range(11):
   hall.b(-32.56+s*(10.922-.213*i),84.37+i*.654,.768,.234,.689,6.081,'a7754b',WOOD,s*.327)
 # Ribs bowed upwards towards the centre over the stage.
 for i in range(26):
  x=(i-12.5)*.814;z=7.731+.842*(1.-(x/10.69)**2)
  hall.b(-32.56+x,88.517,z,.867,7.288,.241,'ead3a8',WOOD)
  hall.b(-32.56+x,84.922,z-.052,.869,.116,.098,'ffdd91',LIGHT)
 # Split the blocking rectangles before rotating them. Thin radial aisles
 # stay passable at both ends even though the room engine uses AABBs.
 blocks=hall.blocks;hall.blocks=[]
 for l,d,r,t in blocks:
  if min(t-d,r-l)>2.1:
   # The middle of the stage is filled by strips as well.
   ni,nj=ceil((r-l)/.552),ceil((t-d)/.552)
  else:ni,nj=max(1,ceil((r-l)/.271)),max(1,ceil((t-d)/.271))
  w=(r-l)/ni;h=(t-d)/nj
  for i in range(ni):
   for m in range(nj):
    u,v=world(l+(i+.5)*w,d+(m+.5)*h)
    hall.stop(u,v,w*C+h*S,w*S+h*C)
 return hall,stairs,zone[0]
def auditorium(f):
 # Cache keys scoped to the owning compiler; reuse the same geometry for
 # the balcony glimpse from the meeting level.
 api=f.api
 if not hasattr(api,'theatre'):
  t,steps,region=auditorium_kit(f.H);blocks=t.blocks;t.blocks=[]
  api.theatre=api.push(t),steps,region,blocks
 ki,steps,zone,blocks=api.theatre
 api.draw(f.p,ki,tx,ty,0. if f.j==1 else -f.H,theta)
 if f.j==1:
  f.p['blocks'].extend(blocks)
  f.p['rotSteps']=[tx,ty,C,S,steps]
  title,kind,box0,view=zone
  cx,cy,ang,pitch=view
  points=rect_world(*box0)
  bounds=Polygon(points).bounds
  f.zone(title,kind,bounds,(*world(cx,cy),ang-theta,pitch),ki)
  f.p['zoneShapes']={str(len(f.p['rooms'])):points}
  u,v=world(-32.56,51.28)
  way(f.shell,u,v,f.H,'报告厅    AUDITORIUM','874932',theta,4.019)
 else:
  # Complete upper rail around the two-storey auditorium.
  points=list(hallVoid.exterior.coords)
  for (x,y),(u,v)in zip(points,points[1:]):
   w=hypot(u-x,v-y);a=atan2(v-y,u-x)
   f.shell.b((x+u)/2,(y+v)/2,0.,w+.12,.116,1.269,'7ca1a6',GLAZE,a)
   f.shell.b((x+u)/2,(y+v)/2,1.255,w+.134,.168,.095,'865432',WOOD,a)
  for yy in np.arange(hallVoid.bounds[1],hallVoid.bounds[3],.241):
   line=hallVoid.intersection(LineString([(-125,yy),(125,yy)]))
   if line.length>.01:
    l,_,r,_=line.bounds;f.shell.stop((l+r)/2,yy,r-l+.316,.384)
  f.shell.b(*world(-32.5,75.),-f.H-.134,34.528,41.909,.135,'bc8951',WOODFLOOR,theta)

