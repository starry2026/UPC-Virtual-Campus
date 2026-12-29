"""Shared architectural coordinates for halls, courts and lecture wings.
Each area is a destination in a walkable storey. Its bounds describe wayfinding
only. Only the geometry builder creates collision rectangles.
"""
from roomtypes import *
from vestibule import exitframe

def box(k,l,b,r,t,z,h,c,m):
 k.b((l+r)/2,(b+t)/2,z,r-l,t-b,h,c,m)

def rsplit(rect,holes):
 out=[rect]
 for l,b,r,t in holes:
  cells=[]
  for u,v,x,y in out:
   a,c,d,e=max(l,u),max(b,v),min(r,x),min(t,y)
   if d<=a or e<=c:cells.append((u,v,x,y));continue
   for p in ((u,v,x,c),(u,e,x,y),(u,c,a,e),(d,c,x,e)):
    if p[2]-p[0]>.002 and p[3]-p[1]>.002:cells.append(p)
  out=cells
 return out

def panel(k,x,y,H,span,r=0,sill=.57,blind=False):
 a=Kit()
 h=H-sill-.408
 a.b(0,0,0,span,.185,sill,'d6d3c7',WALL)
 a.b(0,0,H-.411,span,.177,.343,'d8d8d2',PLASTER)
 if blind:a.b(0,0,sill,span,.16,h,WALLC,WALL)
 else:
  a.b(0,0,sill,span,.037,h,'a0bfc9',GLAZE)
  for s in (-1,1):a.b(s*(span/2-.021),-.008,sill,.047,.136,h,'46565a',METAL)
  a.b(0,0,sill,.055,.109,h,'52676d',METAL)
  for j in (0,.74,1):a.b(0,0,sill+j*h-.027,span,.147,.059,'51646a',METAL)
  a.b(0,-.069,sill-.058,span,.252,.084,'d8d2c4',STONE)
 a.b(0,-.091,.011,span,.082,.119,'78736e',STONE)
 k.add(a,x,y,0,r)

def outerwall(k,start,end,H,gates=(),style=0):
 # Clockwise-looking from inside, the outward normal points to local +Y.
 x,y=start;dx,dy=end[0]-x,end[1]-y;L=hypot(dx,dy)
 if L<.002:return
 r=atan2(dy,dx);a=Kit();last=0.
 for u in sorted(gates)+[L+1.23]:
  w=u-1.23-last
  if w>.01:
   n=max(1,round(w/3.87))
   for j in range(n):
    panel(a,last+(j+.5)*w/n,0,H,w/n,0,.24 if style==1 else .77 if style==2 else .54,style==3 or (style==2 and j%4==3))
  if u<L:
   a.add(exitframe(),u,0,0,pi)
   a.b(u,0,2.56,2.468,.164,H-2.636,IVORY,WALL)
   a.tag(u,-.129,2.806,1.45,.285,'出  口    EXIT',GREEN)
   a.b(u,-.798,.003,2.436,1.585,.011,'41626b',RUG)
   for s in (-1,1):a.b(u+1.18*s,0,0,.133,.21,2.642,FRAME,METAL)
  last=u+1.23
 k.add(a,x,y,0,r)

def slats(k,x,y,z,w,d,n,c='ad774f',across=False):
 for j in range(n):
  v=(j+.5)/n-.5
  k.b(x+(0 if across else v*w),y+(v*d if across else 0),z,w if across else .063,.063 if across else d,.12,c,WOOD)

def way(k,x,y,H,title,col=INK,ang=0.,w=3.36,z=None):
 z=z or min(H-.78,3.14)
 for s in (-1,1):k.post(x+.39*w*cos(ang)*s,y+.39*w*sin(ang)*s,z+.09,.014,H-z-.17,FRAME)
 k.tag(x,y,z,w,.411,title,col,CHALK,ang)
 k.sign(x-.024*sin(ang),y+.024*cos(ang),z,w*.941,.312,title,CHALK,ang+pi)
 k.b(x,y,z-.226,w,.059,.022,'fbd299',LIGHT,ang)

def coffer(k,x,y,H,w,d,c='f3ede1'):
 k.b(x,y,H-.256,w,d,.117,c,PLASTER)
 for s in (-1,1):
  k.b(x+s*(w/2-.068),y,H-.291,.049,d,.041,'ffe6b1',LIGHT)
  k.b(x,y+s*(d/2-.075),H-.291,w,.049,.041,'ffe6b1',LIGHT)
  light(k,x+w*.238*s,y,H-.249,min(2.71,w*.422),.206)

def pillar(k,x,y,H,c='e0d9c9',trim='a89b83',round_=False):
 k.b(x,y,0,.615,.615,H-.1,c,STONE,cyl=int(round_));k.stop(x,y,.671,.671)
 k.b(x,y,.016,.681,.681,.192,trim,METAL,cyl=int(round_))
 k.b(x,y,H-.469,.804,.804,.391,c,PLASTER,cyl=int(round_))
 for z in (.23,H-.517):k.b(x,y,z,.666,.666,.039,trim,METAL,cyl=int(round_))

def water(k,x,y,r=0.):
 a=Kit();a.b(0,0,.017,1.133,.451,1.269,'607880',METAL)
 a.b(0,-.011,1.28,1.153,.456,.496,'c1c8c7',STEEL)
 a.b(0,-.239,.866,1.06,.046,.481,'293438',METAL)
 a.b(0,-.266,.847,1.054,.296,.054,'b1b6af',STEEL)
 for i in (-1,0,1):
  a.b(i*.316,-.298,1.232,.032,.104,.069,'b4c1c4',STEEL)
  a.b(i*.316,-.245,1.443,.069,.022,.067,'eea174' if i else '61c8db',LIGHT)
 a.tag(0,-.254,.567,.739,.201,'直饮水',BLUE)
 a.stop(0,-.056,1.182,.574);k.add(a,x,y,0,r)

class Floor:
 def __init__(self,api,j,L,D,A,core,side=1,depth=7.52):
  self.api=api;self.j=j;self.b=b=api.b;self.H=H=b['h'];self.L=L;self.D=D;self.A=A
  self.x=L/2;self.y=D/2
  self.p=p=api.plan(L,D,A)
  self.shell=k=Kit('大厅 · '+b['name']+str(j+1))
  p.update(W=5.4,stairIndex=0,areas=[],titles={},risers=[],open=True,outline=[],links=[])
  p['story']=b['name']+' · '+str(j+1)+'F'
  w=5.4;ki,run,start=api.stairs(w,depth,H,j>0,j<b['floors']-1)
  p['stair']=[core,side,run,start,w,depth]
  api.draw(p,ki,core,side*A,0,0 if side==1 else pi)
  self.sbox=(core-w/2,min(A*side,(A+depth)*side),core+w/2,max(A*side,(A+depth)*side))
  way(k,core,(A-.33)*side,H,'楼梯    STAIRS',INK,0,2.321,2.731)
  self.core=core;self.side=side
  self.gates=[]
  for e in api.doors:
   if e['floor']!=j:continue
   x,y,dx,dy=api.orientation(b,e)
   n,m=((-1 if dx>0 else 1),0) if abs(dx)>abs(dy) else (0,(-1 if dy>0 else 1))
   self.gates.append((e,n,m,x,y))
  self.voids=[];self.ceils=[]
 def exit(self,e,x,y,n,m):
  self.api.doorpoint(self.p,e,x,y,n,m)
  # The doorway is a transition, never a path through the exterior void.
  # Passage.aperture opens the jamb only while crossing the sill.
  self.p['blocks'].append([x+n*.383-.12-1.34*abs(m),y+m*.383-.12-1.34*abs(n),x+n*.383+.12+1.34*abs(m),y+m*.383+.12+1.34*abs(n)])
 def standard_exits(self,align=False):
  for e,n,m,x,y in self.gates:
   if n:y=0 if align else max(2.6-self.y,min(self.y-2.6,y));x=n*self.x
   else:x=max(2.8-self.x,min(self.x-2.8,x));y=m*self.y
   self.exit(e,x,y,n,m)
 def add(self,fn,*params,x=0.,y=0.,z=0.,r=0.,n=0):
  ki=self.api.component(fn,*params)
  self.api.draw(self.p,ki,x,y,z,r,n)
  return ki
 def put(self,kit,x=0.,y=0.,z=0.,r=0.,n=0):
  ki=self.api.push(kit);self.api.draw(self.p,ki,x,y,z,r,n);return ki
 def zone(self,name,kind,bounds,view,ki=None):
  p=self.p;nr=len(p['rooms'])+1
  l,b,r,t=bounds;xx,yy,yaw,pitch=view
  assert l<=xx<=r and b<=yy<=t,(name,bounds,view)
  s=1 if yy>=0 else -1
  p['rooms'].append([nr,xx,yy-s*.46,s,kind,ki if ki is not None else -1])
  p['titles'][str(nr)]=name;p['areas'].append([*bounds,xx,yy,yaw,pitch])
  return nr
 def step(self,l,b,r,t,z):
  self.p['risers'].append([l,b,r,t,z])
 def perimeter(self,points=None,style=0):
  X,Y=self.x,self.y
  if points is None:points=[(-X,Y),(X,Y),(X,-Y),(-X,-Y)]
  self.p['outline']=points
  for (x,y),(u,v)in zip(points,points[1:]+points[:1]):
   w=hypot(u-x,v-y);a=(u-x)/w;b=(v-y)/w
   gates=[]
   for idx,X0,Y0,n,m in self.p['exits']:
    r=(X0-x)*a+(Y0-y)*b
    if -.001<=r<=w+.001 and abs((X0-x)*b-(Y0-y)*a)<.005:gates.append(r)
   outerwall(self.shell,(x,y),(u,v),self.H,gates,style)
 def slabs(self,rects=None,c='cbc7bd',finish=TILE):
  if rects is None:rects=[(-self.x,-self.y,self.x,self.y)]
  for cell in rects:
   for l,b,r,t in rsplit(cell,[self.sbox]+self.voids):
    box(self.shell,l,b,r,t,-.124,.124,c,finish)
   for l,b,r,t in rsplit(cell,[self.sbox]+self.ceils):
    box(self.shell,l,b,r,t,self.H-.132,.112,'f2f1e9',PLASTER)
 def finish(self):
  p=self.p
  self.shell.inc('storey')
  ki=self.put(self.shell)
  for room in p['rooms']:
   if room[-1]<0:room[-1]=ki
  self.b['levels'].append(len(self.api.plans));self.api.plans.append(p)
  assert all(len(e['inside'])==3 for e,*_ in self.gates)
  assert len(p['rooms'])==len(p['areas'])

def compile_building(b,doors,plans,kits,push,component,stairs,plan,draw,doorpoint,orientation):
 from types import SimpleNamespace
 api=SimpleNamespace(**locals())
 from courtyard_homes import courtyard
 from graduate_homes import graduate
 from shared_labs import complex_wing
 from public_foyers import foyer
 from training_annex import annex
 from aquatics import aquatics
 from dining_halls import refectory
 from teaching_wings import teaching
 from ring_lectures import ring
 from reading_halls import east,main
 typ=b['kind'];b['levels']=[]
 fn=aquatics if typ=='pool' else foyer if b['id']in(50,69) else complex_wing if typ=='lab' else annex if b['id']==7 else graduate if b['id']in(41,42,43) else courtyard if b['id']in(27,28,31) else ring if b['id']==14 else refectory if typ=='dining' else teaching if typ=='class' else east if b['id']==76 else main
 for j in range(b['floors']):
  q=fn(api,j)
  q.finish()
 # The pool, its balcony and the training court are seen from two floors.
 # Share the actual furnishings and shell, but never inherit obstacles at
 # a different height. The stair flight already instantiates its neighbours.
 if typ=='pool' or b['id']==7:
  lo=1 if typ=='pool' else 0
  pair=[plans[i] for i in b['levels'][lo:lo+2]]
  visible=[[row for n,row in enumerate(p['pieces']) if n!=p['stairIndex']] for p in pair]
  for j,p in enumerate(pair):
   p['paired']=lo+1-j
   for ki,x,y,z,r,n in visible[1-j]:
    p['pieces'].append([ki,x,y,z+(1-2*j)*b['h'],r,n])

