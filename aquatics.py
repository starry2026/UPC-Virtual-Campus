"""Water surface, lane lines, timing boards and glazed deck. Approximate dimensions."""
from roomtypes import *
from campus_spaces import Floor,outerwall,way,slats
from plan_shapes import partition

def register(b,doors,L,D):
 # A least-squares line through the three door pods follows the main facade.
 coords=np.array([e['world'][:2] for e in doors]);mid=coords.mean(axis=0)
 cov=(coords-mid).T@(coords-mid)
 ang=.5*atan2(2*cov[0,1],cov[0,0]-cov[1,1])
 u,v=cos(ang),sin(ang)
 t=(coords-mid)@np.array([u,v]);h=(coords-mid)@np.array([-v,u])
 mid+=np.array([u,v])*(t.max()+t.min())*.5+np.array([-v,u])*((h.max()+h.min())*.5-D*.5)
 b['base'][0],b['base'][1],b['base'][3]=*mid,ang
 return (coords-mid)@np.array([u,v])

def basin(H):
 k=Kit('pool')
 L=54.;D=25.
 for s in (-1,1):
  k.b(0,D*.5+s*D*.5,H-.923,L,.518,.797,'839197',METAL)
  k.b(s*L*.5,D*.5,H-.923,.516,D,.791,'748589',METAL)
  r=-s*pi/2
  k.tag(s*(L*.5-.311),D*.5,4.537,4.623,1.72,'00 : 00 . 00',INK,'ffd494',r)
  k.tag(s*(L*.5-.315),D*.5,5.787,5.095,.492,'唐岛湾   ·   游泳馆',BLUE,CHALK,r)
 # Four splayed rooflights above the basin and linear lights along the edge.
 # The ramps are approximated with shallow recessed plaster rings.
 for j in range(4):
  x=(j-1.5)*13.5
  for m in range(14):
   a=(m+.5)/14
   w=13.1-6.49*a;d=24.61-12.42*a
   z=H-1.216+a*.97
   for sign in (-1,1):
    k.b(x+sign*w/2,D/2,z,.266,d+.414,.094,'d1e1ea',PLASTER)
    k.b(x,D/2+sign*d/2,z,w+.254,.487,.094,'dce9f0',PLASTER)
  k.b(x,D/2,H-.247,6.923,12.625,.051,'e8f7ff',LIGHT)
  for sign in (-1,1):
   k.b(x,D/2+sign*12.22,H-1.178,13.379,.124,.081,'f1eee2',LIGHT)
   k.b(x+sign*6.641,D/2,H-1.21,.32,D,.116,'d6dcd9',PLASTER)
   for q in range(6):
    k.post(x-5.621+q*2.23,D/2+sign*12.,H-1.32,.102,.162,FRAME)
    k.post(x-5.621+q*2.23,D/2+sign*12.,H-1.328,.085,.019,IVORY,LIGHT)
 for s in (-1,1):
  for i in range(17):
   y=5.01+i*.935
   k.b(s*(L*.5-.192),y,1.197,.031,.922,5.157,'adc6cf',GLASS)
   k.b(s*(L*.5-.229),y-.445,1.174,.048,.045,5.243,FRAME,METAL)
  for z in (1.2,3.,5.,6.35):
   k.b(s*(L*.5-.237),D/2,z,.062,15.947,.057,FRAME,METAL)
  k.b(0,D/2+s*11.631,.001,54,1.64,.011,'ad4544',RUG)
  for x in range(-24,25,4):k.b(x,D*.5+s*10.801,.014,.22,.588,.008,'41998e',PAINT)
 k.b(0,D-.06,H/2-.574,L,.158,.65,'418fc7',PAINT)
 # Keep a circulation aisle on all four sides. No swimming physics.
 l=50.;w=21.;n=8
 k.b(0,D/2,.002,l,w,.025,'288ab0',TILE)
 k.b(0,D/2,.031,l,w,.018,'369ac2',GLASS);k.stop(0,D/2,l,w)
 for s in (-1,1):
  for v in (-.284,.284):
   k.b(0,D/2+s*(w/2+.34+v),.011,l+1.27,.072,.018,'4b91b4',TILE)
   k.b(s*(l/2+.34+v),D/2,.011,.072,w+1.27,.018,'4b91b4',TILE)
  y=D/2+s*(w/2+.34)
  k.b(0,y,.006,l+.72,.253,.021,'a8bec1',STEEL)
  for i in range(200):k.b((i-99.5)*.25,y,.029,.015,.23,.005,'6e8588',STEEL)
  for x in (-16.,16.):
   for q in (-1,1):
    k.bar((x+q*.279,y,.062),(x+q*.279,y,.842),.043,EDGE)
    k.bar((x+q*.279,y,.842),(x+q*.279,y-s*.756,.842),.043,EDGE)
    k.bar((x+q*.279,y-s*.756,.842),(x+q*.279,y-s*.756,.046),.043,EDGE)
   k.stop(x,y,.633,.126)
 for i in range(n+1):
  y=(i-n/2)*2.5+D/2
  for j in range(100):
   c='d44242' if j<10 or j>=90 else 'f2d350' if 3<=i<=5 else '184595'
   k.b((j-49.5)*.5,y,.074,.413,.124,.113,c,RUG)
   k.b((j-49.5)*.5+.25,y,.083,.092,.113,.079,'efefeb',PAINT)
  if i>=n:continue
  y+=1.25
  k.b(0,y,.053,l-3,.14,.006,'1e527a',PAINT)
  for s in (-1,1):
   k.b(s*(l/2-1.5),y,.054,.155,1.155,.009,'1e527a',PAINT)
   x=s*(l/2+.481)
   k.b(x,y,0,.546,.584,.596,'293c51',PAINT)
   k.b(x,y,.585,.795,.659,.101,BLUE,RUG)
   k.tag(x+s*.286,y,.309,.296,.263,str(i+1),INK,CHALK,s*pi/2)
   k.stop(x,y,.813,.674)
 k.inc('lanes',n)
 return k

# The viewing area overlooks the same full-size model as the pool level.
# Geometry seen from either floor is instanced, never copied into the baked atlas.
def bleachers():
 k=Kit('训练 · 游泳馆看台')
 for j in range(3):
  for x,qty in [(-15.9,15),(-5.97,15),(4.21,16),(14.41,15)]:
   y=10.681+j*.924;z=j*.276
   k.b(x,y,0,qty*.557,.934,z+.399,'bbb8ac',STONE)
   k.b(x,y-.443,z+.397,qty*.557,.068,.012,'cddad7',RUG)
   for i in range(qty):
    u=x+(i+.5-qty*.5)*.557
    col='397fb4' if i%5 else '74bbcc'
    k.b(u,y,z+.403,.484,.432,.091,col,PAINT)
    if i==0:
     k.post(u-.318,y,z+.018,.025,1.151,EDGE,STEEL)
    k.inc('seats')
 assert k.count['seats']==183
 k.b(-1,9.089,0,54,.049,1.043,'8fb3c0',GLAZE)
 k.b(-1,9.089,1.025,54,.079,.064,EDGE,METAL)
 for i in range(37):k.post(-28+1.5*i,9.089,0,.025,1.06,FRAME)
 return k

def elevators(k,H,label):
 for x in (20.5,23.88):
  k.b(x,.156,0,3.259,2.847,H-.12,'c4d0cf',STONE);k.stop(x,.156,3.259,2.847)
  for s in (-1,1):
   k.b(x+.529*s,1.606,.011,1.039,.071,2.449,'adbcc0',STEEL)
   k.b(x+s*1.179,1.604,.012,.159,.18,2.616,'62787f',METAL)
  k.tag(x,1.627,2.897,1.405,.308,label+'   电梯厅',INK,CHALK,pi)
  k.b(x+1.446,1.594,1.05,.122,.084,.44,INK,METAL)
  k.b(x+1.446,1.645,1.194,.058,.019,.058,'ffdc8a',LIGHT)

def lockers(k,x,y):
 for i in range(12):
  u=x+(i-5.5)*.456
  for j in range(2):
   z=.128+j*.923
   k.b(u,y,z,.451,.521,.916,'4287a2' if i%3 else '66adc5',PAINT)
   k.b(u+.131,y-.281,z+.43,.068,.049,.125,'d5e1df',STEEL)
   for l in range(3):k.b(u,y-.27,z+.07+l*.05,.27,.019,.017,'285c7a',METAL)
 k.stop(x,y,5.491,.528)
 bench(k,x,y-2.096,6)

def aquatics(api,j):
 b=api.b;L,D=66.,36.
 if j==0:
  b['span']=[L,D];register(b,api.doors,L,D)
 f=Floor(api,j,L,D,1.935,29.472)
 k=f.shell;H=f.H
 f.p['story']=['设备层 · 循环水处理示意','泳池与更衣区','观众席与办公区','服务大厅'][j]
 label=b['floorNames'][j]
 low=-1.82 if j in (0,3) else -18.
 if j in (0,3):k.stop(0,(low-18.)/2,L,18.+low)
 if j==3:f.standard_exits()
 f.perimeter([(-33,18),(33,18),(33,low),(-33,low)],style=1 if j==3 else 3)
 cut=(-28.,-16.,26.,9.)
 if j==1:f.ceils.append(cut)
 if j==2:f.voids.append(cut)
 f.slabs([(-33,low,33,18)],'dfe4de' if j==1 else 'd3d2c9')
 for x in range(-30,31,6):
  for y in (-13,-8,-3,2,7,12,16):
   if y<low or (j in (1,2) and -28<x<26 and y<9) or (x>26 and 1.4<y<10):continue
   light(k,x,y,H-.189,2.061,.246)
 k.tag(29.474,1.583,3.758,2.634,.488,label+'  ·  '+['设备层','泳池','看台','大厅'][j],BLUE)
 if j in (1,2):
  # Open two-storey competition volume with a continuous balcony.
  if j==1:
   pool=f.add(basin,2*H,x=-1,y=-16)
   for y in (-16,9):k.b(-1,y,H-.067,54.015,.183,.292,'8c9ea1',METAL)
   for x in (-28.,26.):
    k.b(x,-3.5,0,.201,16.,H,'d4dedf',WALL);k.stop(x,-3.5,.21,16)
   # Separate wet and dry areas. Wide openings leave a linked route around the pool.
   partition(k,-28,11.81,26,11.81,H,[(2.1,5.1),(17.26,19.71),(31.93,34.43),(49.2,51.7)],BLUE,False)
   for u in (-26,-13,0,13,25):
    partition(k,u,11.81,u,18,H,(),BLUE,False)
   for u in (-19.5,-6.5,6.5,19):
    lockers(k,u-2.,17.529);lockers(k,u+3.62,17.529)
    k.tag(u,11.702,2.92,2.938,.43,'更衣区',BLUE)
   for v in (-11,-4,3):bench(k,-32.445,v,8,pi/2)
   f.zone('八泳道比赛池','pool',(-28,-16,26,11.71),(-26.783,-15.276,1.229,-.046),pool)
   f.zone('储物柜与更衣凳','wash',(-26,11.9,-13,17.9),(-23.961,12.951,.707,-.14))
   f.zone('出发端','pool',(-27.96,-13.78,-26.014,6.785),(-27.456,-8.23,.858,-.193))
  else:
   f.add(bleachers)
   k.stop(-1,-3.5,54.141,25.247)
   for x,y,w,d in [(-28,-3.5,.071,25),(26,-3.5,.071,25),(-1,-16,54,.071)]:
    k.b(x,y,0,w,d,1.071,'95bdc3',GLAZE);k.b(x,y,1.057,w+.019,d+.019,.09,FRAME,METAL)
   k.tag(-1,-17.824,1.817,16.533,1.131,'中国石油大学（华东）  ·  唐岛湾游泳馆',BLUE,CHALK,pi)
   for x,qty in [(-15.9,15),(-5.97,15),(4.21,16),(14.41,15)]:k.stop(x,11.584,qty*.557,2.818)
   partition(k,-29,14.8,21.8,14.8,H,[(4.1,6.4),(20.,22.41),(33.6,36.3),(45.1,47.8)])
   for x in (-28.,-16.,-5.,6.,15.):
    table(k,x+1.473,16.83,2.262,.796,.774);chair(k,x+1.472,16.091,pi)
    monitor(k,x+1.47,17.023,.775,0,True)
    k.b(x+1.476,16.571,.775,.465,.165,.027,FRAME,METAL)
    k.b(x+2.136,16.714,.775,.343,.345,.06,BLUE,PAINT)
    k.b(x+2.136,16.714,.835,.316,.318,.012,CHALK,PAINT)
    k.tag(x+1.461,17.871,1.963,1.631,.311,'赛事工作台',BLUE)
   f.zone('183 席观众看台','pool',(-22,9.148,20,14.696),(-11.011,9.898,2.122,-.145))
   f.zone('沿池观赛回廊','pool',(21.27,9.154,26.,14.677),(22.443,11.092,4.241,-.346))
   f.zone('赛事办公室','office',(-28.9,14.881,21.7,17.81),(-22.53,15.782,5.101,-.196))
  # The lift bank remains on the dry side of both basements.
  unit=Kit();elevators(unit,H,label);k.add(unit,-31.52,36.67,0,-pi/2)
 else:
  unit=Kit();elevators(unit,H,label);k.add(unit,-31.52,36.67,0,-pi/2)
  if j==3:
   k.b(-1,5.044,.03,12.891,1.218,.99,'407888',STONE);k.stop(-1,5.044,12.891,1.264)
   k.b(-1,5.044,1.029,13.16,1.359,.084,'dde2d7',STONE)
   for x in (-5,-1,3):
    k.b(x,5.141,1.113,.159,.166,.334,FRAME,METAL)
    k.b(x,5.232,1.32,.699,.11,.404,INK,PAINT)
   k.tag(-1,5.673,.61,4.12,.497,'服务台  ·  RECEPTION',GREEN,CHALK,pi)
   slats(k,-1,4.481,H-.417,15.1,6.114,71)
   k.tag(-1,-1.668,2.437,10.329,.947,'中国石油大学（华东）游泳馆',BLUE,CHALK,pi)
   for x in (-6.22,-4.68,-3.14,4.44,5.98,7.52):
    k.b(x,10.981,.0,.372,1.592,.966,'9cb1b4',STEEL);k.stop(x,10.981,.38,1.605)
    k.b(x,10.981,.965,.376,1.596,.059,FRAME,METAL)
    k.b(x,11.423,1.021,.226,.326,.019,'62deaa',LIGHT)
   for x in (-26,-21,-16,-11,10,15,20,25):
    for y in (7.74,10.525):bench(k,x,y,6,pi)
   for x in (-26,-15,-8,8,16,26):
    k.post(x,3.536,.005,.312,H-.127,'d5dfdf',STONE);k.stop(x,3.536,.636,.636)
   f.zone('前台与服务大厅','service',(-8,-1.5,7.5,17.6),(-3.213,13.751,2.886,-.132))
   f.zone('候场区','rest',(-29.,5.,-10.,15.),(-18.441,12.867,2.214,-.128))
  else:
   # Illustrative plant only. No site-specific services or routing.
   partition(k,-32.8,4.3,26.52,4.3,H)
   for x in (-27.,-15.,-3.,9.,21.):
    for u in (-2.3,2.3):
     k.post(x+u,10.677,.042,1.378,2.927,'488396',STEEL)
     for z in (.206,1.559,2.794):k.post(x+u,10.677,z,1.424,.13,EDGE,STEEL)
     k.stop(x+u,10.677,2.75,2.75)
   k.tag(-2,4.197,1.752,4.476,.503,'循环水处理  ·  示意',INK)
   f.zone('水处理展示廊','service',(-31,-1.3,18,4.17),(-3.033,.086,.405,-.073))
 return f

