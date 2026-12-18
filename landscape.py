# Follow the site boundary except where it meets roads, structures or plazas.
group('临街围栏 · 石基与竖杆')
fence=[]
def build_edge():
 border=LineString(sv.site.exterior.coords).simplify(.9)
 gates=[rect(-58,-231,58,-167),rect(247,642,320,699),rect(-227,704,-182,744),rect(456,-165,475,-135),rect(-563,-133,-533,-123),rect(469,95,484,107)]
 exclusions=unary_union(gates+[walls,wideSurface.buffer(.78)])
 def span(p,q):
  ax,ay=p;bx,by=q;L=hypot(ax-bx,ay-by)
  if L<.01:return
  fence.append([list(p),list(q)])
  n=max(1,round(L/3.42))
  angle=atan2(by-ay,bx-ax)
  def pos(t):return ax+(bx-ax)*t,ay+(by-ay)*t
  for i in range(n):
   a=pos(i/n);b=pos((i+1)/n);z=terrain(*a);h=terrain(*b)
   if i%3==0:
    box(*a,z-.12,.37,.37,2.39,'c2b6a4',15,angle)
    box(*a,z+2.23,.45,.45,.12,'737981',15,angle)
   else:box(*a,z-.05,.103,.103,2.19,'374f51',0,angle)
   for base,ht,wd,col in [(-.12,.53,.31,'aca597'),(.405,.083,.37,'d2c7b2'),(.63,.055,.065,'334851'),(1.88,.07,.077,'32474b'),(2.05,.052,.073,'344853')]:
    if abs(z-h)<.08:rib(a,b,base+min(z,h),wd,ht,col)
    else:
     for side in [-1,1]:
      dx=-sin(angle)*wd*.5*side;dy=cos(angle)*wd*.5*side
      face([(x+dx,y+dy,e+base+dz) for (x,y),e,dz in [(a,z,0),(b,h,0),(b,h,ht),(a,z,ht)]],col)
   m=max(1,round(L/n/.183))
   for j in range(m):
    A=pos((i+(j+.5)/m)/n);u=z+(h-z)*(j+.5)/m
    for ang in (angle,angle+pi/2):
     dx=cos(ang)*.018;dy=sin(ang)*.018
     face([(A[0]+dx*k,A[1]+dy*k,u+v)for k,v in [(-1,.45),(1,.45),(1,2.1),(-1,2.1)]],'35484b')
   if i%3:
    u,v=pos((i+.5)/n)
    for side in [-1,1]:
     x=u-sin(angle)*1.26*side;y=v+cos(angle)*1.26*side
     if contains_xy(sv.site,x,y) and not contains_xy(exclusions,x,y) and not contains_xy(keep,x,y) and not contains_xy(paving,x,y):
      if i%6 in (1,2):box(x,y,terrain(x,y)-.09,L/n+.02,1.02,U(.77,1.01),pick(['45603b','546f43','4f6c41']),4,angle)
      break
 prepare(exclusions)
 for line in border.difference(exclusions).geoms:
  for a,b in zip(line.coords,list(line.coords)[1:]):span(a,b)
 for cap,returnpoint in [((-58,-205),(-29,-190)),((58,-210),(29,-190)),((247,684),(253,656)),((320,676),(315.6,653)),((-227,738),(-219,734)),((-182,731),(-190.6,711)),((463,-135),(464,-139)),((462,-165),(462,-156))]:
  A=min([tuple(a)for q in fence for a in q],key=lambda a:hypot(a[0]-cap[0],a[1]-cap[1]))
  assert Point(A).distance(Point(cap))<3
  span(A,returnpoint)
  x,y=returnpoint
  box(x,y,0,.51,.51,2.4,'c5b6a3',15)
  box(x,y,2.4,.63,.63,.14,'737981',15)
build_edge()
group('沿路种植 · 松柏与小乔木')
def thin():
 result=[];used={};r=random.Random(796)
 gateclear=unary_union([rect(-218,706,-196,744),rect(250,640,318,703),rect(-290,137,-259,185),LineString([(-186,748),(-206,726),(-216,708),(-219,680)]).buffer(7.45),LineString([(-220,707),(-239,710)]).buffer(6.6)])
 prepare(gateclear)
 for x,y,z,h,c1,c2,c3,rot in trees:
  if contains_xy(gateclear,x,y) or any(abs(x-bx)<5.6 and abs(y-by)<17 for bx,by in [(-322.86,460),(-350.9,344),(-376.5,223),(-401.7,103)]) or (contains_xy(treeclear,x,y) and not (320<x<350 and abs(y+10)<.01)):continue
  protect=abs(x)<55 and y<391 or y<-212
  if protect or not (-750<x<1080 and -214<y<904):
   result.append((x,y,z,h,c1,c2,c3,rot));continue
  a,b=floor(x/7),floor(y/7)
  if any((x-u)**2+(y-v)**2<max(4.85,min(h,H)*.7)**2 for i in range(a-1,a+2)for j in range(b-1,b+2)for u,v,H in used.get((i,j),[])):continue
  used.setdefault((a,b),[]).append((x,y,h))
  startv,startf=len(verts),len(faces)
  k=r.random()
  if k<.082 and h>5:
   H=h*r.uniform(.79,1.09)
   tube((x,y,z),(x,y,z+H*.83),.16,'685743',0,6,.061)
   for j in range(9):
    al=.17+j*.083
    branch=[]
    for k0 in range(20):
     a=k0*pi/10+j*1.618
     R=H*(.214-.019*j)*r.uniform(.82,1.22)*(.61 if k0%2 else 1.0)
     branch.append((x+cos(a)*R,y+sin(a)*R,z+H*(al+r.uniform(-.046,.043))))
    for k0 in range(20):
     face([branch[k0-1],branch[k0],(x,y,z+H*min(1,al+.25))],r.choice(['394f3c','425f43','537451','597856']),4)
     face([branch[k0],branch[k0-1],(x,y,z+H*(al+.019))],'314a3a',4)
   verts.i=startv;faces.i=startf
   fir(x,y,z,H,.212*H,9)
  elif k<.17:
   tube((x,y,z),(x,y,z+h*.31),.117,'625241',0,6,.068)
   for i in range(3):
    ball(x+cos(i*2)*.76,y+sin(i*2)*.79,z+h*.31+r.uniform(-.3,.4),1.64,1.62,1.68,r.choice(['839350','87934b','64864a','94a654']),4,7,.21)
   verts.i=startv;faces.i=startf
   result.append((x,y,z,max(3.8,h*.68),1.055*c1,1.04*c2,.88*c3,rot))
  else:
   q=int((sin(x*.058)+cos(y*.077)+2)*1.45)%5
   a1,b1,d1=[(.77,.94,1.15),(.98,1,.94),(1.1,1,.79),(.89,.96,.97),(1.21,1.02,.78)][q]
   result.append((x,y,z,h*r.uniform(.78,1.01),a1*c1,b1*c2,d1*c3,rot))
  if ((-36<y<51 and any(abs(x-k)<4.65 for k in (-282,-241,-169))) or (-143<y<-86 and any(abs(x-k)<4.7 for k in (-449,-359,-272))) or (214<x<228 and -133<y<-71) or (-321<x<-306 and -168<y<-130) or (-141<y<-120 and any(abs(x-k)<4.4 for k in (-473,-386,-298,-207)))):
   if len(verts)>startv:verts.i=startv;faces.i=startf
   elif result and result[-1][0]==x and result[-1][1]==y:result.pop()
 return result
trees=thin()
for x in (323,337,346):
 if not any(abs(t[0]-x)<.1 and abs(t[1]+10)<.1 for t in trees):tree(x,-10,7.35+.37*(x%3),1.55)
for x,y in [(184.05,27.1),(184.05,43),(184.05,61),(184.05,72)]:tree(x,y,5.98+.29*(y%4),.35)
print('Fence runs',len(fence),'length',sum(LineString(q).length for q in fence))

