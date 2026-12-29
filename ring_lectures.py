"""Arc of ten 160-seat rooms with a 300-seat room at each end.
An interpretation of the early campus proposal, fitted to the game's three
existing thresholds. The proposed counts cannot establish current capacity.
"""
from campus_spaces import *
from teaching_wings import classroom,floorsteps
from shapely.geometry import Polygon,LineString

def rotated_blocks(p,kit,x,y,r):
 # Split long oblique walls and fixed desks to keep aisles open in the shared
 # rectangular broadphase. No axis-aligned bounding box across an entire room.
 c,s=cos(r),sin(r)
 for l,b,u,t in kit.blocks:
  W,D=u-l,t-b
  nx=max(1,ceil(W/.26)) if W>D else 1
  ny=max(1,ceil(D/.26)) if W<=D else 1
  w,d=W/nx,D/ny
  ex=(abs(c*w)+abs(s*d))/2;ey=(abs(s*w)+abs(c*d))/2
  for i in range(nx):
   for j in range(ny):
    a=l+(i+.5)*w;v=b+(j+.5)*d
    xx=x+c*a-s*v;yy=y+s*a+c*v
    p['blocks'].append([xx-ex,yy-ey,xx+ex,yy+ey])

def lineblock(p,x,y,u,v,gates):
 w=hypot(u-x,v-y);n=max(1,ceil(w/.258))
 for j in range(n):
  a=(j+.5)/n
  if any(abs(g-w*a)<1.105 for g in gates):continue
  xx=x+a*(u-x);yy=y+a*(v-y)
  ex=.073+abs(u-x)*.5/n;ey=.073+abs(v-y)*.5/n
  p['blocks'].append([xx-ex,yy-ey,xx+ex,yy+ey])
def arc_slabs(f,outline):
 # Parallel strips meet edge to edge. At the perimeter they run under the
 # sill to meet the glazing, keeping the central open courts clear.
 poly=Polygon(outline);assert poly.is_valid
 X=f.x
 cuts=sorted(set([-X+.421*i for i in range(ceil(2*X/.421))]+[X,-31.8,31.8,-76.,76.,-11.,11.]))
 for l,r in zip(cuts,cuts[1:]):
  if r-l<.001:continue
  x=(l+r)*.5
  lines=poly.intersection(LineString([(x,-70),(x,70)]))
  for z in getattr(lines,'geoms',[lines]):
   if z.is_empty or z.length<.002:continue
   _,y,_,t=z.bounds
   for a,b,c,d in rsplit((l,y,r,t),[f.sbox]+f.voids):
    box(f.shell,a,b,c,d,-.13,.13,'d2cec2',TILE)
    box(f.shell,a,b,c,d,f.H-.14,.131,'f5f2eb',PLASTER)

def arc_class(L,D,H,seats):
 k=classroom(L,D,H,'tiered')
 assert k.count['seats']==seats,(L,D,k.count)
 for i in range(5):
  panel(k,(i-2)*L/5,D,H,L/5,sill=.884)
 k.stop(0,D,L,.174);k.name='环廊阶梯教室 · '+str(seats)+'座'
 return k

def ring(api,j):
 b=api.b;H=b['h'];X=112.;Y=60.08
 f=Floor(api,j,X*2,Y*2,4.188,0.);p=f.p;k=f.shell
 O=-53.92
 def radial(r,a):return (r*cos(a),O+r*sin(a))
 alpha=asin(17.78/76.);beta=acos(31.8/76.)
 inner=[radial(76.,alpha+(beta-alpha)*i/13) for i in range(14)]
 inner[0]=(76.,-36.14);inner[-1]=(31.8,inner[-1][1])
 outer=[radial(112.,pi-i*(pi/2-.098)/24)for i in range(25)]
 outer[-1]=(-11.,Y)
 outline=[(-112.,O)]+outer[1:]+[(-x,y)for x,y in outer[::-1]]
 outline.extend([(76.,O)]+inner+[(31.8,-58.9),(-31.8,-58.9)]+[(-x,y) for x,y in inner[::-1]]+[(-76.,O)])
 p['outline']=outline;p['story']='东环 · 西环   /   内外环廊'
 for e,n,m,x,y in f.gates:
  if e['id']==109:f.exit(e,2.22152,Y,0,1)
  elif e['id']==1:f.exit(e,76.,-40.808,-1,0)
  else:f.exit(e,-76.,-43.169,1,0)
 for (x,y),(u,v) in zip(outline,outline[1:]+outline[:1]):
  L=hypot(u-x,v-y)
  if L<.01:continue
  gates=[hypot(a-x,b0-y) for _,a,b0,n,m in p['exits'] if abs(hypot(a-x,b0-y)+hypot(a-u,b0-v)-L)<.0005]
  outerwall(k,(x,y),(u,v),H,gates,0)
  lineblock(p,x,y,u,v,gates)
 # Two planted courts in the block south of the ring hall.
 from teaching_wings import court
 for s in (-1,1):
  x=s*15.437;y=-22.39
  f.voids.append((x-11.723,y-17.711,x+11.723,y+17.711))
  court(k,x,y,23.446,35.422,H,j)
  for yy in (-49.,-2.,6.,13.):
   bench(k,s*19.5,yy,4);plant(k,s*21.5,yy,1.43)
  for yy in range(-52,19,5):
   light(k,s*29.172,yy,H-.169,1.922,.29)
  way(k,s*8.437,16.36,H,'西环    WEST' if s<0 else '东环    EAST',BLUE)
  water(k,s*3.628,9.516,-s*pi/2)
 for yy in range(-54,3,5):light(k,0,yy,H-.172,1.868,.273)
 for xx in range(-28,31,5):
  for yy in (-54.,-45.,-.541,17.953):light(k,xx,yy,H-.173,2.68,.287)
 # Daylight, quiet waiting area and lounge tables at the southern windows.
 for x in range(-24,25,8):
  table(k,x,-52.54,3.346,1.215,.765,'be9364')
  for s in (-1,1):
   for v in (-1.03,0.,1.03):chair(k,x+v,-52.54+s*1.011,0 if s>0 else pi,'537888')
  k.inc('lounge',6)
 arc_slabs(f,outline)
 p['sectors']={}
 delta=(pi-.676)/10
 angles=[.17]+[.338+(i+.5)*delta for i in range(10)]+[pi-.17]
 for i,a in enumerate(angles):
  big=i in (0,11);L,D,qty=(24.08,17.936,300) if big else (18.95,13.676,160)
  R=81.35+L/2
  x,y=radial(R,a);c,s=cos(a),sin(a)
  ox=x+D*.5*s;oy=y-D*.5*c
  ki=api.component(arc_class,L,D,H,qty);kit=api.kits[ki]
  n=len(p['rooms'])+1
  p['pieces'].append([ki,ox,oy,0.,a,n])
  rotated_blocks(p,kit,ox,oy,a)
  # Sector transforms are used for both wayfinding labels and tread height.
  def loc(u,v):return (x+c*u-s*v,y+s*u+c*v)
  corners=[loc(u*L/2,v*D/2) for u in (-1,1)for v in(-1,1)]
  Xs,Ys=zip(*corners);xx,yy=loc(L/2-5.53,0)
  name=('东环' if i<6 else '西环')+' · 阶梯教室 · '+str(qty)+'座'
  f.zone(name,'tiered',(min(Xs),min(Ys),max(Xs),max(Ys)),(xx,yy,-pi/2-a,-.136),ki)
  p['sectors'][str(n)]=[x,y,c,s,L/2,D/2,floorsteps(L,D,H,'tiered')]
  for u in (-L/2+2.27,L/2-1.431):
   m,t=loc(u,-D/2-.152)
   k.tag(m,t,2.698,2.548,.337,name[:2]+'   阶梯教室',BLUE,CHALK,a)
   k.serial(m-1.031*c,t-1.031*s,1.742,.594,.284,n,a,BLUE)
   p['links'].append(loc(u,-D/2-1.363))
  # A small glazed light well and bench between separate radial halls.
  if i<11:
   ang=(a+angles[i+1])*.5
   mid=radial(91.255,ang);w=7.45;d=2.93
   q=Kit()
   for sign in (-1,1):
    q.b(0,sign*d/2,.0,w,.105,.728,'d4cec1',STONE)
    q.b(0,sign*d/2,.724,w,.084,H-.754,'aec6cf',GLAZE)
    q.b(0,sign*d/2,.684,w+.14,.216,.082,'7d6f58',WOOD)
    q.b(sign*w/2,0,0,.119,d,.712,'ddd5bc',STONE)
    q.b(sign*w/2,0,.714,.111,d,H-.891,'a7c6cd',GLAZE)
    for h in (-.5,-.25,0,.25,.5):q.post(h*w,sign*d/2,0,.046,H-.115,FRAME)
   q.b(0,0,.064,w-.083,d-.07,.156,'8a9268',RUG)
   for z in range(5):plant(q,(z-2)*1.241,.301*cos(z*4),1.829+.772*sin(z*3.91))
   q.blocks=[];q.stop(0,0,w,d)
   rotated_blocks(p,q,*mid,ang);q.blocks=[]
   k.add(q,*mid,0.,ang)
 for i in range(56):
  a=(i+.5)*pi/56
  for r in (78.67,108.3):
   x,y=radial(r,a);light(k,x,y,H-.137,1.993,.316)
   for fac in (1,-1):k.b(x+.816*cos(a)*fac,y+.816*sin(a)*fac,.004,.081,r*pi/56+.021,.008,'9b8164',STONE,a)
  if i%4==1:
   x,y=radial(110.11,a)
   pillar(k,x,y,H,'e5deca','9d8364',True)
  if i%7==2:
   x,y=radial(108.3,a)
   way(k,x,y,H,'西环   ←   北门' if i>27 else '北门   →   东环',BLUE,a,2.794)
 return f

