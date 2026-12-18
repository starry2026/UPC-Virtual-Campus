# Sports Department 7677/list.htm. The coordinates below represent a visual fit to the courts.
courts=[]
enclosures=[]
def stripe(path,z=.205,w=.076,c='f7efdc'):
 for (x,y),(X,Y) in zip(path,path[1:]):
  l=hypot(X-x,Y-y)
  if l<.001:continue
  a=(Y-y)*w/(2*l);b=(x-X)*w/(2*l)
  face([(x+a,y+b,z),(X+a,Y+b,z),(X-a,Y-b,z),(x-a,y-b,z)],c,27)
def basketball(x,y,place):
 courts.append([place,'篮球',x,y,15,28])
 pad(x,y,15,28,'338675',.18,28)
 def paint(points):stripe([(x+i,y+j) for i,j in points])
 def arc(a,b,r,p,q,n=32):paint([(a+r*cos(z),b+r*sin(z))for z in np.linspace(p,q,n+1)])
 paint([(-7.5,-14),(7.5,-14),(7.5,14),(-7.5,14),(-7.5,-14)])
 paint([(-7.5,0),(7.5,0)])
 arc(0,0,1.8,0,tau)
 for s0 in (-1,1):
  def half(points):paint([(u,v*s0) for u,v in points])
  pad(x,y+11.1*s0,4.87,5.77,'b6574d',.197,28)
  half([(-2.45,14),(-2.45,8.2),(2.45,8.2),(2.45,14)])
  arc(0,8.2*s0,1.8,0,tau,24)
  a=acos(6.6/6.75)
  half([(-6.6,14)]+[(6.75*cos(z),12.425-6.75*sin(z))for z in np.linspace(pi-a,a,39)]+[(6.6,14)])
  half([(1.25*cos(z),12.425-1.25*sin(z))for z in np.linspace(0,pi,16)])
  for j in (9,10,11,12.25):
   for u in (-1,1):half([(2.45*u,j),(2.58*u,j)])
  def bp(i,j,h):return (x+i,y+j*s0,h+.18)
  def metal(u,v,r,col='226366'):tube(bp(*u),bp(*v),r,col,27,5)
  box(*bp(0,14.74,0),1.01,1.06,.52,'25696e',27)
  metal((0,14.8,.36),(0,14.35,3.44),.147)
  metal((0,14.4,3.35),(0,12.86,3.35),.095)
  for u in (-.55,.55):metal((0,14.6,1.92),(u,12.87,3.17),.049)
  box(*bp(0,12.8,2.9),1.8,.065,1.05,'9abec1',27)
  for W,H,Z in [(1.8,1.05,2.9),(.59,.45,3.05)]:
   for u in [-1,1]:
    box(*bp(u*W/2,12.756,Z),.043,.032,H,'fcf8ec')
    box(*bp(0,12.756,Z+(H if u>0 else 0)),W,.032,.04,'fcf8ec')
  for j in range(14):
   a=tau*j/14;b=tau*(j+1)/14
   def rim(a,r=.229,h=3.05):return (cos(a)*r,12.48+sin(a)*r,h)
   metal(rim(a),rim(b),.021,'df461f')
   A=bp(*rim(a));B=bp(*rim(b));C=bp(*rim(b+.24,.14,2.66));D=bp(*rim(a+.24,.14,2.66))
   face([A,np.array(B)*.11+.89*np.array(A),np.array(C)*.12+.88*np.array(D),D],'f6edd8',27)
def netcourt(x,y,place,kind='排球',turn=False):
 tennis=kind=='网球'
 w,d,H=(10.96,23.76,.97) if tennis else (9,18,2.37)
 courts.append([place,kind,x,y,d if turn else w,w if turn else d])
 def atp(u,v):return (x+v,y+u) if turn else (x+u,y+v)
 def ink(l):stripe([atp(*p)for p in l])
 a=w/2;b=d/2
 pad(x,y,d if turn else w,w if turn else d,'467784' if tennis else '348879',.18,28)
 ink([(-a,-b),(a,-b),(a,b),(-a,b),(-a,-b)])
 for s1 in [-1,1]:
  if tennis:
   ink([(4.12*s1,-b),(4.12*s1,b)]);ink([(-4.12,6.4*s1),(4.12,6.4*s1)])
  else:ink([(-a,3*s1),(a,3*s1)])
  cyl(*atp((a+.72)*s1,0),.18,.061,H+.11,'235c60',27,7)
 ink([(0,-6.4),(0,6.4)] if tennis else [(-a,0),(a,0)])
 for z in np.arange(H-.7,H+.17,.117):rib(atp(-a-.7,0),atp(a+.7,0),z,.022,.018,'2c494a',27)
 for j in np.arange(-a-.45,a+.53,.16):
  A=atp(j,0);B=atp(j+.017,0)
  face([(*A,H-.71),(*B,H-.71),(*B,H+.17),(*A,H+.17)],'2e4947',27)
 rib(atp(-a-.7,0),atp(a+.7,0),H+.136,.054,.081,'fff7dc',27)
def netfence(poly):
 loop=LineString(poly.exterior.coords).simplify(.61)
 for A,B in zip(loop.coords,list(loop.coords)[1:]):
  L=hypot(A[0]-B[0],A[1]-B[1])
  if L<.05:continue
  pts=np.linspace(A,B,ceil(L/3.4)+1)
  for i,(x,y) in enumerate(pts):
   box(x,y,.13,.088,.088,3.45,'346965',27)
   if i==0 or L>12 and abs(B[0]-A[0])>abs(B[1]-A[1]) and i==len(pts)//2:continue
   for h in [.25,1.85,3.53]:rib(pts[i-1],pts[i],h,.05,.046,'316462',27)
   for h in np.arange(.46,3.52,.24):
    a,b=pts[i-1],pts[i]
    face([(*a,h),(*b,h),(*b,h+.013),(*a,h+.013)],'527d72',27)
   for p,q in zip(np.linspace(pts[i-1],pts[i],13)[1:-1],np.linspace(pts[i-1],pts[i],13)[1:-1]+.005*(pts[i]-pts[i-1])):
    face([(*p,.25),(*q,.25),(*q,3.54),(*p,3.54)],'527d72',27)
def outdoor():
 for k,(tag,q,_) in enumerate(sv.L):
  if tag.get('leisure')!='pitch' or k in (31,221,326):continue
  p=sv.polyfix(q); x,y,X,Y=p.bounds;w=X-x;h=Y-y
  areas.append(p)
  roofpoly(p,.158,('ad514a' if k in (122,123,125,126,127,436) or 437<=k<=449 else 'ae7c65' if k==429 else '618675'),28)
  if k in range(430,436):pitch((x+X)/2,(y+Y)/2,w-1,h-1,True)
  if k in (122,123,125,126,127):netfence(p)
  if k in range(437,442):
   for i in range(3):basketball(x+w*(i+.5)/3,(y+Y)/2,'讲堂群西侧')
 for x,y in [(-199.5,570.3),(-179.3,570.3),(-220,537),(-199.8,537)]:basketball(x,y,'体育馆东侧')
 for x in (-192.7,-177.8):
  for y in (614.8,638.7,662.5):netcourt(x,y,'体育馆东侧')
 for x in (293.8,312.5,331.4):basketball(x,-71,'研究生公寓南侧')
 for i in range(4):netcourt(358+i*16.6,-74.6,'研究生公寓南侧')
 netcourt(430,-74,'研究生公寓南侧','网球',True)
 for i in range(4):
  for y in (-4.6,26):basketball(-439.6+20.4*i,y,'工科楼北侧')
  for j in range(3 if i else 2):netcourt(-503.1+13.9*i,-23.6+25.7*j,'工科楼北侧')
 for i in range(2):
  for j in range(6):netcourt(143.2+16.3*i,549.2+20.3*j,'讲堂群西侧')
 netcourt(151.6,668,'讲堂群西侧',turn=True)
 for i in range(4):netcourt(-.6+i*17.6,540,'看台东侧','网球')
 for i in range(2):
  for j in range(4):netcourt(182.4+i*(13.9 if not j else 21),582+j*24.11,'讲堂群西侧','网球')
 for b in [rect(70.6,522,127.5,682),rect(135,538,168,675),Polygon([(175,569),(203,569),(203,595),(220,595),(220,666),(175,666)])]:netfence(b)
 for x,ys in [(-168,(610,637,667)),(-203,(608,637,667)),(-210.7,(560,586)),(-168,(558,586)),(67,range(530,685,32)),(130,range(530,685,32)),(-456,[-16,12,39]),(-366,[-15,14,39]),(285,[-54]),(340,[-54])]:
  for y in ys:
   cyl(x,y,.12,.11,9.94,'bac5c3',27,7)
   for d0 in [-.44,.44]:
    box(x,y+d0,9.88,.33,.72,.45,'5d6d74',27)
    box(x,y+d0,9.86,.36,.65,.3,'eceadc',27)
group('室外运动场 · 篮排网球与五人制')
outdoor()
