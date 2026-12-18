from shapely import STRtree
group('公共道路与人行道')
walls=unary_union(solids)
streetnames=[];roads=[];externalroads=[]
forbidden=unary_union([rect(-36,-215,35,135),rect(-46,135,46,362),rect(32,-165,152,-66),rect(35,27,160,125),east.buffer(2),rect(-151,524,-74,693)])
def parts(g):
 for p0 in getattr(g,'geoms',[g]):
  if isinstance(p0,LineString) and p0.length>1.35:yield p0
def addway(name,path,w,ext=False,t=''):
 line=LineString(path)
 if not ext:
  line=line.intersection(sv.site.buffer(6))
  if name!='华东路' and t!='aligned':line=line.difference(forbidden)
 else:line=line.intersection(rect(-1240,-255,1180,1340))
 line=line.difference(walls.buffer(w*.5+.16,quad_segs=3))
 if ext:line=line.difference(unary_union(obstacles[1:]).buffer(w/2))
 for p0 in parts(line):
  if w>5 and p0.length<4:continue
  if w<=5 and p0.length<2.5 and not name:continue
  roads.append((name,p0,w,ext))
  if name:streetnames.append((name,list(p0.coords),w))
  if ext:externalroads.append(p0.buffer(w*.5+1))
for k,(t,path) in enumerate(sv.ways):
 if t.get('tunnel') or t.get('highway')in ('secondary','tertiary_link','primary') or t.get('name')=='珠江路隧道':continue
 name=t.get('name','');kind=t['highway']
 if k==0:path=[(28,-171.4),(59,-171.4),(152,-171.4),(168,-170),(177,-164),(178,-154),*path[4:]]
 if k==34:path=[(59,-171.4),*path[1:]]
 if k==25:path=[*path[:7],(-77,-192),(-71,-184),(-71,-170),(-28,-170)]
 if k==29:path=[(-180,-157),(-177,-151),(-171,-150),(-156,-150),(-150,-156),(-147,-166),(-142,-170),(-71,-170)]
 if k==57:path=[(28,37),(104,37),(158,37),(179,43)]
 if k==58:path=[(28,-60),(78,-60),(131,-60),(177,-61)]
 if k==159:path=[(-424,419),(-446,417),(-462,417),(-462,445),(-461,500),(-460,510)]
 if k==270:path=[path[0],(291,1.7),(442,1.7),path[-1]]
 if k==1:path=[*path[:10],(-29,160),(29,160),*path[13:18],(239,229),(270,260),(289,279),(342,331),(371,359),(419,406)]
 if k==15:path=[(-235,508),(-234,500),(-235,468),(-236,444),(-236,439),(-237,422),(-238,405),(-233,362),(-231,355),(-230,320),(-230,278),(-230,241),(-230,210),(-230,160),(-228,116),(-229,105),(-228,77),(-228,54)]

 if k==9:path=path[4:]

 if k==23:path=np.array(path);path[1:4,0]=-359
 if k==20:path=[(-451,-143),(-449,-132),(-449,-98),(-450,-48)]
 if k==22:path=[(-271,-165),(-272,-136),(-272,-100),(-273,-46)]
 if k==4:continue
 

 if name in ['光华大道','秘密通道']:continue
 wd={'footway':2.78,'path':2.45,'steps':2.3,'service':5.4,'residential':8.3}.get(kind,7.2)
 addway(name,path,wd,False,"aligned" if k in (0,25,34,57,58,159) else "")

# Join the four approaches to the two sides of the avenue.
addway('',[(-36,-14.9),(-28,-14.9)],8.3,False,'aligned')
addway('',[(186.4,34.8),(179,34.8)],4.38)
addway('',[(186.4,56.95),(179,56.95)],4.38)
addway('',[(264.03,30.66),(264.03,16)],3.86)
for dx in (213.13,242.41):addway('',[(dx,26.3),(dx,16)],4.35)
addway('',[(179,34.8),(171,34.8),(166,32.42)],3.05,False,'aligned')
addway('',[(213.13,16),(213.13,1.55)],3.8,False,'aligned')
addway('',[(184.05,1.55),(264,1.55),(264,16)],2.68,False,'aligned')
for a,b,w in doorLinks:
 if hypot(*(b-a))>2.1:addway('',[a,b],w)
for a,b in [((289,222),(294,231)),((322,152),(314,140)),((344,140),(341,129)),((417,145),(423,122))]:
 addway('',[a,b],4.5,False,'aligned')

addway('',[(290,1.7),(290,-12),(294,-16),(305,-16)],2.8)
for a0,b0,w0 in [((151,130),(178,130),4.5),((-362,676),(-389,718),6),((284,582),(285,623),4.7),((-42,370),(49,370),3),((-46,162),(-39,162),4),((36,-94),(27,-94),4),]:
 addway('',[a0,b0],w0)
addway('',[(-182,752),(-191,744),(-201.66,731.28),(-206.75,725.1),(-213,720)],10,True)
addway('',[(-181,740),(-192,728),(-199.5,719.1),(-211,704),(-216,687)],4.6,True)
addway('',[(272,618),(272,627),(274.7,641),(274.7,655),(274,683),(275,706)],8.3,True)
addway('',[(298,618),(298,627),(294.65,642),(294.65,655),(296,688),(295,698),(294,706)],8.3,True)
addway('',[(-273.83,141.86),(-273.83,156.43)],5,False)
# East access from Zhujiang Road, OSM 856272955
addway('',[(454.6,-148.0),(462.7,-149.0),(482.9,-151.7)],8.65,True)
addway('',[(455.2,-141.61),(463.4,-142.41),(482.39,-144.68)],3.29,True)
addway('',[(433.3,-147),(454.6,-148)],3.31)
exec(compile(Path('avenues.py').read_text('utf-8-sig'),'avenues.py','exec'))
for name,p0 in outside:
 if name in ('江山南路','太行山路') or name=='珠江路' and p0[:,0].mean()>0:continue
 if name=='珠江路' and p0[:,0].mean()<0 and p0[:,1].mean()>350:continue
 addway(name,p0,12 if name in ('江山南路','太行山路','珠江路') else (9.5 if name=='长江西路' else 7.7),True)
for path in [[(487,-4),(648,-5),(840,-21),(1012,-21)],[(489,95),(671,99),(793,170),(1003,173)],[(517,696),(508,953),(565,1056)],[(115,728),(124,892),(195,1053)],[(-490,796),(-255,770),(98,725)]]:
 addway('',path,9,True)
# Bring the south carriageway into the north-west corner, keeping the central refuge.
for pts0,w0 in [([(-544,-128),(-589,-126)],7),([(-534,798),(-510,794),(-485,791)],9.5),([(-510,794),(-490,796)],9),([(971,798),(992,798)],9.5)]:
 addway('',pts0,w0,True)
# Asphalt crowns, textured paths, mitred curbs and uninterrupted sidewalk joins.
def surf(pts,w,c,h,mat):
 for p0,p1 in zip(pts,pts[1:]):
  seg=p1-p0;l=hypot(*seg)
  if l<.012:continue
  u=seg/l;v=np.array([-u[1],u[0]])*w*.5
  n=ceil(l/(1.5 if max(p0[0],p1[0])>86 and min(p0[1],p1[1])>112 else 1.25 if max(p0[0],p1[0])>280 and -21<min(p0[1],p1[1])<11 else 2.8 if max(p0[0],p1[0])>75 and min(p0[1],p1[1])>91 else 21))
  for j in range(n):
   lo=p0+(j*l/n-.036)*u;hi0=p0+((j+1)*l/n+.036)*u
   face([(x,y,h+terrain(x,y))for x,y in (lo-v,hi0-v,hi0+v,lo+v)],c,mat)
def mark(p,t,shift,z,l,w,c):
 x,y=p; u,v=t; x-=v*shift;y+=u*shift
 face([(a,b,terrain(a,b)+z)for a,b in [(x+u*l*i-v*w*j,y+v*l*i+u*w*j) for i,j in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]]],c,27)
def along(line,z):
 a=line.interpolate(z);b=line.interpolate(max(0,z-.24));c=line.interpolate(min(line.length,z+.24))
 d0=max(.001,b.distance(c))
 return (a.x,a.y),((c.x-b.x)/d0,(c.y-b.y)/d0)
drive=[l for name,l,w,ext in roads if w>5]
asphalt=unary_union([l.buffer(w/2+.14,quad_segs=4) for name,l,w,ext in roads if w>5])
paving=unary_union([l.buffer(w/2+.3,quad_segs=3) for name,l,w,ext in roads])
treeidx=STRtree(drive)
def clearance(pos,ln,r):
 return not any(drive[k] is not ln for k in treeidx.query(Point(pos),predicate='dwithin',distance=r))
signposts=[];crossings=[]
# Clip linework to actual asphalt edges and reserve each crosswalk.
zebras=[(179,34.8,0,1),(213.13,16,1,0),(264,16,1,0),(275,3,0,1),(453,2,0,1),(158,164,1,.025),(-230,105,0,1),(-273.8,160.84,1,.012),(-32,160.18,1,0),(32,160,1,0)]
junctionCuts=unary_union([Point(x,y).buffer(5.6) for x,y,_,_ in zebras]+[rect(-35,150,35,170),rect(267,10,282,23),rect(170,9,187,22),rect(172,29,187,47),rect(-46,-177,46,-165),rect(-49,-22,-28,-9),rect(24,-67,40,-52),rect(24,30,40,44)])
for n0,l0,w0,e0 in roads:
 if e0 or not n0 or w0<7 or l0.length<48:continue
 for d0 in (10.8,l0.length-10.8):
  a0,b0=along(l0,d0)
  if clearance(a0,l0,8.8) and not junctionCuts.intersects(Point(a0)) and all(hypot(a0[0]-x,a0[1]-y)>32 for x,y in crossings):
   crossings.append(a0);zebras.append((*a0,*b0))
reserved=unary_union([junctionCuts]+[Point(x,y).buffer(6.5)for x,y in crossings])
exec(compile(Path('roadmesh.py').read_text('utf-8-sig'),'roadmesh.py','exec'))
for m0,(name,ln,w,ext) in enumerate(roads):
 pts=np.array(ln.coords);lanes.append((pts,w))
 if w<7:continue
 quiet=ln.distance(Point(365,1.7))<1
 if id(ln) not in avenues:roadTrim(name,ln,w,ext,quiet)
 for j in np.arange(9,ln.length,36 if not ext else 47):
  (x,y),(u,v)=along(ln,j);ang=atan2(v,u)
  x+=v*(w*.5+.69);y-=u*(w*.5+.69)
  if any(LineString([a,b]).distance(Point(x,y))<w0*.5+.7 for a,b,w0 in doorLinks):continue
  if -237<x<-219 and 101<y<109:continue
  if quiet or (172<x<186 and 29<y<41) or (442<x<482 and -165<y<-127) or (248<x<318 and 632<y<689) or (-226<x<-180 and 707<y<748):continue
  if abs(x)<36 and 151<y<170:continue
  if id(ln) in avenues and -595<x<-530 and 200<y<385:continue
  if -542<x<-488 and y>775 or 473<x<505 and 89<y<105:continue
  if wideSurface.distance(Point(x,y))<.51 or not clearance((x,y),ln,6) or walls.distance(Point(x,y))<1:continue
  z=terrain(x,y)
  box(x,y,z,.146,.159,6.65,'55626a',27)
  box(x,y,z,.36,.36,.64,'42515b',27)
  box(x-.5*v,y+.5*u,z+6.52,.28,1.57,.164,'535d63',27,ang)
  box(x-v,y+u,z+6.47,.4,.81,.11,'faf0ce',27,ang)
 if name and not ext and ln.length>56:
  for dist0 in (15,ln.length-15):
   (x,y),(u,v)=along(ln,dist0)
   X=x+v*(w*.5+.97);Y=y-u*(w*.5+.97)
   if clearance((x,y),ln,8) and not reserved.contains(Point(X,Y)) and walls.distance(Point(X,Y))>2 and all(hypot(X-a,Y-b)>31 for _,a,b,_,_ in signposts):signposts.append((name,X,Y,u,v))
exec(compile(Path('roadpaint.py').read_text('utf-8-sig'),'roadpaint.py','exec'))
finishPaint()
for x,y,u,v in zebras:
 if any(hypot(x-X,y-Y)<12 for X,Y in manual):continue
 matches=[(line.distance(Point(x,y)),line,width)for _,line,width,_ in roads if width>=7 and line.distance(Point(x,y))<2.15]
 if not matches:continue
 _,line,width=min(matches,key=lambda r:r[0])
 q=line.project(Point(x,y));pt,direction=along(line,q)
 if abs(direction[0]*u+direction[1]*v)<.84:continue
 span=4.55 if x==-273.8 else 3.25
 if not tarmac.covers(Polygon([(pt[0]+direction[0]*u0-direction[1]*v0,pt[1]+direction[1]*u0+direction[0]*v0) for u0,v0 in [(-span/2,-width/2+.25),(span/2,-width/2+.25),(span/2,width/2-.25),(-span/2,width/2-.25)]])):continue
 for j in range(-4,5):
  mark(pt,direction,j*(width-.95)/8,.17,4.55 if x==-273.8 else 3.25,.409,'ebe9de')
pad(0,290.18,92.1,5.4,'a99d8b',.151,28)
for x in (-34.7,34.7):
 pad(x,290.18,.136,5.36,'827d74',.173,28)
group('校内路牌与楼名')
for name,x,y,u,v in signposts[:32]:
 z=terrain(x,y)
 cyl(x,y,z,.068,3.11,'607278',27,8)
 box(x,y,z+2.42,3.04,.13,.81,'1d4c55',0,atan2(v,u))
 for a0 in (-1,1):
  sign(name,(x+v*a0*.088,y-u*a0*.088),(u*a0,v*a0),2.84,.686,z+2.48)
print('Roads',len(roads),'crossings',len(crossings),'signs',len(badges))



group('门前铺地与绿化')
for x in (269.93,299.07):
 pad(x,654,4.88,34,'bfb6a7',.098,28)
for x in [264,304]:
 for j in range(10):
  y=662.8+2.05*j
  if j in [1,5,9]:tree(x,y,6.2)
  ball(x,y,.78,1.47,1.52,.97+.2*sin(j),'617941' if j%2 else '506836',4,7,.126)
for x,y in [(285,664),(285,669),(285,674)]:
 box(x,y,.08,6.21,4.92,.17,'b7af97',15)
 box(x,y,.25,5.84,4.87,.5,'69874d',4)
 for u in (-2,2):ball(x+u,y,1,1.02,1.72,.79,'536f3c',4,7,.14)
for i in [-1,1]:
 for j in range(10):mark((284.65+i*9.97,663.28+(i*.25)),(0,1),(j-4.5)*.78,.171,3.29,.39,'e2e3dc')
for j in range(12):mark((-202.12,730.69),(.635,.773),(j-5.5)*.77,.175,3.02,.41,'eceadc')
for j in range(9):
 x=-204.1+j*2.48;y=699+sin(j*.81)*1.17
 tree(x,y,7.8+j%3)
 for q0 in (0,1):ball(x+q0,y,.71,1.28,1.12,1.22 if j%2 else .96,'4e6d3e' if q0 else '687f42',4,8,.19)

group('东门 · 衔接黄山路')
for j in range(10):mark((469.25,-149.85),(.992,-.13),(j-4.5)*.804,.169,3.3,.39,'e9e5d6')
for j in range(10):mark((454.56,-130.8),(0,1),(j-4.5)*.76,.171,3.21,.36,'e4e3d6')
for h in (-173,-72,22):
 x=454.5 if h<0 else 452
 cyl(x-5.55,h,.17,.071,3.37,'496271',27,8)
 box(x-5.55,h,2.59,3.1,.13,.83,'254e4e',27)
 for t in [-1,1]:sign('黄山路',(x-5.55,h-t*.078),(t,0),2.96,.74,2.64)

group('东门 · 门前铺装、树池和弧形路口')
for s in (1,-1):
 for j in range(5):
  x=465.6+j*1.45
  y=-149.4-(x-465.6)*.13+s*6.75
  box(x,y,.026,1.47,4.51,.083,'bfb5a1',28,-.129)
for j in range(4):
 x=465.5+j*1.89;y=-158.98-.128*(x-465.5)
 box(x,y,.05,1.92,1.14,.26,'a09684',15,-.128)
 for a in (-.56,0,.56):
  ball(x+a,y,.56,.61,.59,.48,'435c37' if a==0 else '557140',4,8,.153)
for x,y in [(468,-136),(468,-164)]:
 box(x,y,.04,2.21,2.23,.32,'aca597',15)
 box(x,y,.36,2.03,2.05,.38,'597342',4)
 tree(x,y,8.5,.36)
for q in [(-141.45,1),(-154.68,-1)]:
 y,s=q
 for j in range(11):
  a=(j+.5)*pi/22
  x=461.38-2.66*cos(a);v=y-2.66*s*sin(a)
  if x<460.27:box(x,v,.127,.41,.18,.13,'c9c8b7',15,pi/2+s*a)
