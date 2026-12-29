"""Tangdaowan training annex. Programme and counts follow the university
sports centre's published inventory. Positions inside the octagon are a model.
"""
from plan_shapes import *

def arc(k,x,y,r,lo,hi,color,z=.026,n=32,w=.055):
 for i in range(n):
  a=lo+(hi-lo)*(i+.5)/n
  k.b(x+r*cos(a),y+r*sin(a),z,w,r*(hi-lo)/n+.011,.008,color,PAINT,a)
def basketball():
 k=Kit('训练 · 木地板篮球场')
 k.b(0,0,.002,32,19,.013,'b57a49',WOODFLOOR)
 k.b(0,0,.015,28,15,.006,'d7ac75',WOODFLOOR)
 c='fff1cb'
 for s in (-1,1):
  k.b(14*s,0,.022,.059,15,.008,c,PAINT)
  k.b(0,7.5*s,.022,28,.055,.008,c,PAINT)
  k.b(11.116*s,0,.023,5.734,4.812,.003,'4a7981',RUG)
  k.b(8.222*s,0,.026,.053,4.892,.005,c,PAINT)
  for u in (-1,1):
   k.b(11.111*s,u*2.422,.026,5.78,.054,.008,c,PAINT)
   k.b(12.637*s,u*6.609,.026,2.732,.048,.008,c,PAINT)
  arc(k,8.221*s,0,1.802,0,tau,c)
  a=pi if s>0 else 0
  arc(k,12.421*s,0,6.744,a-1.369,a+1.369,c,n=52)
  k.b(14.972*s,0,.023,1.276,1.389,.966,'235979',CLOTH)
  k.bar((15.26*s,0,.78),(14.948*s,0,3.479),.176,'477081',STEEL,False)
  k.bar((14.948*s,0,3.473),(12.839*s,0,3.438),.128,'477081',STEEL)
  k.b(12.798*s,0,2.948,.07,1.811,1.054,'a1c5c6',GLAZE)
  for h in (2.964,3.958):k.b(12.769*s,0,h,.092,1.836,.051,'eef2dc',METAL)
  for v in (-.89,.89):k.b(12.777*s,v,2.963,.067,.056,1.013,'e8eee7',METAL)
  arc(k,12.453*s,0,.23,0,tau,'e75a34',z=3.047,n=17,w=.031)
  for i in range(10):
   a=i*tau/10
   k.bar((12.453*s+.222*cos(a),.222*sin(a),3.04),(12.453*s+.157*cos(a+.39),.157*sin(a+.39),2.662),.012,IVORY,CLOTH)
  k.stop(14.972*s,0,1.316,1.419)
 k.b(0,0,.022,.052,15,.009,c,PAINT)
 arc(k,0,0,1.801,0,tau,c)
 k.inc('basketball')
 return k
def ping_table():
 k=Kit('训练 · 乒乓球台')
 k.b(0,0,.711,2.74,1.525,.056,'345e89',PAINT)
 k.b(0,0,.773,2.739,.018,.005,CHALK,PAINT)
 for s in (-1,1):
  k.b(1.352*s,0,.77,.024,1.52,.004,CHALK,PAINT)
  k.b(0,.748*s,.77,2.71,.024,.004,CHALK,PAINT)
  for t in (-1,1):
   k.b(.953*s,.577*t,.003,.059,.058,.737,'27506a',METAL)
   k.b(.746*s,.588*t,.617,1.22,.076,.094,'42657b',METAL)
   k.bar((.972*s,.588*t,.114),(.24*s,.588*t,.626),.053,'b0b1ad',STEEL)
  k.post(0,.797*s,.691,.019,.233,INK,METAL)
 k.b(0,0,.771,.017,1.605,.155,'283944',CLOTH)
 k.b(0,0,.913,.017,1.638,.019,CHALK,CLOTH)
 k.stop(0,0,2.799,1.612);k.inc('pingpong')
 return k
def badminton(num):
 k=Kit('训练 · 羽毛球')
 k.b(0,0,.006,7.81,16.209,.014,'467f71',RUG)
 k.b(0,0,.022,6.116,13.411,.005,'40937d',RUG)
 for s in (-1,1):
  for x in (3.05,2.59):k.b(s*x,0,.031,.042,13.435,.003,CHALK,PAINT)
  for y in (1.98,5.94,6.7):k.b(0,s*y,.031,6.126,.043,.003,CHALK,PAINT)
  k.b(0,s*4.34,.032,.043,4.756,.002,CHALK,PAINT)
  k.b(3.181*s,0,.025,.291,.627,.168,'364858',METAL)
  k.post(3.09*s,0,.086,.031,1.471,'f0b543',PAINT)
 for i in range(13):k.b(0,0,.819+.059*i,6.185,.014,.008,'785246',CLOTH)
 for i in range(75):k.b((i-37)*.082,0,.809,.007,.014,.726,'76534a',CLOTH)
 k.b(0,0,1.507,6.206,.029,.05,IVORY,CLOTH)
 k.tag(3.094,-.063,1.226,.258,.24,str(num),'365972',CHALK)
 k.stop(0,0,6.478,.207);k.inc('badminton')
 return k
def annex(api,j):
 b=api.b;b['span']=[44.2,44.2];H=b['h'];X=22.1;A=2.17
 f=Floor(api,j,44.2,44.2,A,17.264,1,7.803);k=f.shell;p=f.p
 p['story']=['篮球 · 跆拳道 · 乒乓球','健美操馆与观赛廊','羽毛球馆'][j]
 f.standard_exits()
 # A double-height court with a protected spectator gallery on level two.
 cut=(-15.967,-19.967,15.967,-1.844)
 if j==0:f.ceils.append(cut)
 if j==1:f.voids.append(cut)
 C=13.9
 shape=Polygon([(-X,-C),(-X,C),(-C,X),(C,X),(X,C),(X,-C),(C,-X),(-C,-X)])
 build_skin(f,shape,0)
 # At the door the slab is set back from the glazed wall on all four sides.
 if j<2:
  if j:
   k.stop(0,-10.905,32.034,18.292)
   for l,u,r,v in [(-16.,-20.,16.,-20.),(-16.,-1.793,16.,-1.793),(-16.,-20.,-16.,-1.793),(16.,-20.,16.,-1.793)]:
    k.b((l+r)/2,(u+v)/2,0,abs(l-r)+.077,abs(u-v)+.077,1.089,'87b2bc',GLAZE)
    k.b((l+r)/2,(u+v)/2,1.082,abs(l-r)+.113,abs(u-v)+.113,.092,FRAME,METAL)
   f.zone('二层观赛回廊','gym',(-16.,-1.774,16.,.125),(3.356,-.747,3.424,-.411))
  else:
   f.add(basketball,x=0,y=-10.916)
   f.zone('篮球训练场','gym',(-16.041,-20.47,16.041,-1.41),(-10.19,-4.16,2.006,.024))
  if j:
   for u in range(-12,13,6):
    for v in (-16,-11,-6):light(k,u,v,H-.181,3.018,.277)
    k.b(u,-10.908,H-.612,.139,17.801,.239,EDGE,METAL)
 for x in range(-18,19,6):
  for y in np.arange(-18.,19.,4.64):
   if j<2 and -16<x<16 and y<-1.83 or not shape.contains(rectangle(x-1.193,y-.4,x+1.193,y+.4)):continue
   if 14<x<20 and 2.<y<10.:continue
   light(k,x,y,H-.197,2.182,.306)
 if j==0:
  # 3 x 3 tables, a separate padded floor, and the west-side lobby.
  k.b(3.329,10.378,.002,21.316,16.58,.012,'ba8458',WOODFLOOR)
  partition(k,-7.55,1.842,-7.55,18.93,H,[(5.,7.)],'4e736f')
  partition(k,-19.611,1.842,14.354,1.842,H,[(3.5,5.95),(16.373,18.846),(26.5,28.54)],FRAME)
  for x in (-4.,2.84,9.68):
   for y in (5.061,10.414,15.829):f.add(ping_table,x=x,y=y)
  way(k,2.78,2.593,H,'乒 乓 球 馆',BLUE,0,2.33,3.046)
  f.zone('乒乓球馆 · 九台','pingpong',(-7.44,1.924,14.15,19.034),(-1.66,3.026,.549,-.113))
  k.b(-13.549,10.202,.002,11.833,17.051,.012,'bb8e5e',WOODFLOOR)
  for x in range(10):
   for y in range(11):
    k.b(-18.192+x,4.923+y,.023,.997,.997,.034,'b64944' if min(x,9-x,y,10-y)<1 else '4c83ab',CLOTH)
  k.b(-20.89,9.023,.269,.061,10.229,2.222,'a8c5cf',GLASS)
  for i in range(4):
   k.post(-9.212,5.652+i*3.193,.063,.428,.32,'242d30',RUG)
   k.post(-9.212,5.652+i*3.193,.26,.291,1.439,'984238',CLOTH)
   k.stop(-9.212,5.652+i*3.193,.819,.824)
  way(k,-14.41,2.612,H,'跆 拳 道 馆',BLUE,0,2.33,3.046)
  f.zone('跆拳道馆','gym',(-20.,1.953,-7.64,17.74),(-14.586,3.535,.206,-.222))
 elif j==1:
  k.b(.019,9.507,.004,27.729,18.354,.024,'bd8e5f',WOODFLOOR)
  partition(k,-14.221,1.414,14.192,1.414,H,[(1.161,3.629),(20.36,22.94)],'535b61')
  for i in range(16):
   k.b((i-7.5)*1.698,19.369,.231,1.676,.145,2.421,'98b6c0',GLASS)
   if i%2==1:k.post((i-7.5)*1.698,18.638,.034,.027,1.039,FRAME)
  k.bar((-13.591,18.638,1.046),(13.591,18.638,1.046),.071,'986139',WOOD)
  k.stop(0,19.082,27.1,.975)
  for x in (-11.,-7.81,-4.56,-1.31,1.95,5.21,8.46,11.71):
   for y in (4.6,8.36,12.12):k.b(x,y,.028,.834,1.928,.023,'8499a7' if x<0 else '688e83',RUG)
  for s in (-1,1):
   k.b(s*12.415,16.082,.026,1.049,.859,1.986,'2c383c',METAL)
   k.stop(s*12.415,16.082,1.049,.859)
  way(k,.141,2.421,H,'健 美 操 馆',BLUE,0,3.021,3.083)
  f.zone('健美操教室','dance',(-14.,1.52,14.,18.54),(-10.728,2.69,.552,-.126))
 else:
  for i,x in enumerate((-11.766,-3.922,3.922,11.766)):
   f.add(badminton,1+i,x=x,y=-9.758)
  for i,x in enumerate((-9.415,-1.571,6.273)):
   f.add(badminton,5+i,x=x,y=9.758)
  for q in (-11.7,-3.91,3.91,11.7):
   k.b(q,0,H-.396,.161,36.6,.26,'697977',METAL)
  for s in (-1,1):
   for i in (-1,0,1):bench(k,18.56*s,-5.481+3.881*i,4,s*pi/2)
  way(k,.21,.031,H,'羽毛球馆   /   01 — 07',BLUE,0,3.87,3.691)
  f.zone('羽毛球馆 · 1 至 4 场','badminton',(-16.,-19.65,16.,-.276),(-13.637,-2.413,2.283,-.131))
  f.zone('羽毛球馆 · 5 至 7 场','badminton',(-14.,.332,12.202,19.56),(8.558,2.119,-.683,-.102))
 return f

