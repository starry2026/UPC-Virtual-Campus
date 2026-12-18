group('街道 · 停车与公交候车亭')
random.seed(428)
def parked(x,y,theta,size=1):
 pt8,B8=local(x,y,theta)
 paint=pick(['d6dcdb','424d55','e2e0d5','9da5a6','38596e','eae9dc','a04a3a'])
 B8(0,0,.34,4.43,1.79,.61,paint,15)
 B8(-.14,0,.95,2.6,1.62,.54,'445a69',3)
 B8(-.13,0,1.5,2.58,1.63,.087,paint,27)
 for end in [-1,1]:
  B8(end*2.216,0,.49,.036,1.72,.086,'545b59')
  B8(end*.13,end*.85,.91,.091,.11,.63,paint)
  for side in [-1,1]:
   B8(end*2.218,side*.57,.71,.043,.48,.16,'ece8dc' if end>0 else 'a44539')
   u,v=pt8(1.38*end,side*.76);u1,v1=pt8(1.38*end,side*.96)
   tube((u,v,.47),(u1,v1,.47),.312,'272d33',27,10)
   u2,v2=pt8(1.38*end,side*.974)
   tube((u1,v1,.47),(u2,v2,.47),.185,'a6a8aa',27,10)
for name,ln,w,ext in roads:
 if not ext or ln.length<83:continue
 for j in np.arange(23,ln.length-5,59.8):
  (x,y),(u,v)=along(ln,j)
  if not clearance((x,y),ln,6.9):continue
  if 265<x<308 and 617<y<686:pick(range(7));continue
  if id(ln) in avenues:
   if any(abs(y-j)<24 for j in [-201,-150,-127,0,96,150,175,792]):continue
   lane=(int(j/59.8)*5+int(ln.length))%3
   side=1 if w<20 or int(j)%3 else -1
   r=(lane-1)*3.8 if w<20 else side*(2.1+lane*3.6)
   if terrain(x,y)<.015:parked(x+v*r,y-u*r,atan2(v*side,u*side))
  elif wideSurface.distance(Point(x,y))>6:parked(x+v*2.43,y-u*2.43,atan2(v,u))
for x,y,theta in [(-112,-271,0),(125,-222,pi),(134,723,-.11),(351,699,-.1)]:
 pt8,B8=local(x,y,theta)
 B8(0,0,3.04,12.3,2.92,.24,'326070',27)
 for i in [-5.6,-1.85,1.85,5.6]:B8(i,-.98,.06,.16,.23,3.03,'576168',27)
 B8(0,-1,.79,11.26,.059,2.09,'7f9997',26)
 B8(0,-.3,.62,8.17,.56,.11,'987958')
 for j in (-3,3):B8(j,-.3,.094,.36,.47,.55,'787f7e')
 if abs(y)>600:continue
 B8(0,1.38,2.54,5.6,.17,.65,'305069',15)
 sign('石油大学南门',pt8(0,1.479),(-cos(theta),-sin(theta)),5.43,.61,2.56)
# Low frontage and footways on the outside of Changjiang Road.
group('校外 · 临街裙房和人行道')
for x,y,ang,w in [(-346,806,-.121,85),(-198,802,-.142,101),(-71,842,-.12,94),(57,825,-.12,81),(605,721,.075,115),(889,804,.27,84),(509,38,1.56,66),(506,-74,1.56,97),(-744,439,1.49,91),(-745,588,1.49,78)]:
 pt8,B8=local(x,y,ang)
 B8(0,0,.08,w,12.1,7.26,'bdb5a7',15)
 for k in [0,1]:
  B8(0,-6.15,k*3.59+.48,w,.28,2.56,'4b626a',3)
  B8(0,-6.26,k*3.59+3,w,.89,.52,'dfdfd5')
 for j in np.arange(-w*.5,w*.5,5.41):
  B8(j,-6.35,.1,.37,.86,7.26,'d7d1c5')
 B8(0,0,7.36,w+1,13,.37,'96968c')
for ln in [l for n,l,w,e in roads if e and w>8 and id(l) not in avenues]:
 for side in (-1,1):
  for ps in parts(ln.offset_curve(side*7.77).difference(asphalt.buffer(1.74)).difference(river)):
   if ps.length>8:layer(pathBuffer(ps,3.32).difference(walkPaving).difference(tarmac),.092,'c3bba9',28)
for x,y,u,v in [(-656,145,1,.12),(-474,762,1,-.14)]:
 for d0 in [-1,1]:
  for k in range(-26,27,4):
   box(x+k*u-v*d0*14,y+k*v+u*d0*14,.08,.19,.19,.99,'d2d5ca',27)
  tube((x-26*u-v*d0*14,y-26*v+u*d0*14,1.04),(x+26*u-v*d0*14,y+26*v+u*d0*14,1.04),.092,trim,27,7)
# Paved and planted buffer outside the plot.
for j in range(5800):
 x=U(-1250,1270);y=U(-159,1340)
 if contains_xy(sv.site,x,y) or contains_xy(citymask,x,y) or contains_xy(asphalt,x,y):continue
 if (y>734 or x>475 or x<-525) and (sin(x*.061+y*.015)+cos(y*.095)>.4 or x<-780 or y>1020):tree(x,y,U(6,16))


# Extend the seafront avenue across the west foreground.
coastState=random.getstate()
for s0 in (-1,1):
 for i0 in range(9):
  x0=-1176+i0*57.4+12*sin(i0*4.2+s0*1.7)
  y0=survey(-202+s0*(3.46+(i0*7+s0)%3*7.07))
  parked(x0,y0,pi if s0>0 else 0)
for i0 in range(19):
 x0=-1190+i0*29.2
 for s0 in (-1,1):
  y0=-213.3 if s0>0 else -267.45
  cyl(x0,y0,.067,.128,8.95,'687573',27,9)
  tube((x0,y0,8.55),(x0,y0-2.45*s0,9.25),.091,'687573',27,7)
  box(x0,y0-2.64*s0,9.11,.44,1.39,.189,'697577',27)
  box(x0,y0-2.64*s0,9.07,.39,1.25,.055,'f8f0d1',27)
for i0 in range(56):
 x0=-1193+9.4*i0;y0=-209+sin(i0*4.8)*.83
 if not citymask.intersects(Point(x0,y0).buffer(1.6)):
  tree(x0,y0,6.52+1.51*sin(2.48*i0))
  box(x0,y0,.074,8.8,1.56,.38,'58733e',4)
 if i0%2 and abs(x0-wx)>18:
  tree(x0,-272.9,5.6+sin(2.73*i0),.14)
  box(x0,-272.9,.109,1.95,1.62,.12,'797d73',27)
random.setstate(coastState)
