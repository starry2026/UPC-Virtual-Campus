def yifuComplex():
 group('逸夫实验楼 · 主楼与西翼')
 # Body facing Guanghua Avenue; the rooftop name board remains on its original datum.
 labBlock(rect(-80,-164.3,-56.72,-77),24,5,'yifu','逸夫实验楼',(1,0,None))
 labBlock(rect(-168,-142.8,-80.04,-121),22.86,5,'yifu')
 labBlock(rect(-169.4,-120.91,-148,-88),22.87,5,'yifu')
 labBlock(rect(-148,-105,-121,-88),21.55,5,'yifu')
 labBlock(Polygon([(-127,-88),(-111,-104),(-67,-60),(-82,-45)]),21.58,5,'yifu')
 labBlock(rect(-82,-77,-57,-48),21.61,5,'yifu')
 labBlock(rect(-124.3,-153.6,-103,-142.82),13.48,3,'yifu','逸夫实验楼',(0,-1,-113))
 labBlock(rect(-102,-121,-80.12,-98.4),13.61,3,'yifu')
 roofhouse(-68,-89,24,11.2,9);roofhouse(-157,-99,22.87,10,8)
 roofhouse(-128,-132,22.86,10.6,6.9)
 for j in range(5):plant(-76,-149+4.43*j,24.1)
 for j in range(4):plant(-147+4.12*j,-126,22.92)
 for x in (-79.62,-57.05):
  for y in [-163+i*4.2 for i in range(21)]:box(x,y,24.26,.065,.072,.99,'6f7c81',27)
  for z in (24.7,25.23):box(x,-120.5,z,.076,85.7,.06,'758386',27)
 # Eastern rotunda / conference wing
 group('逸夫实验楼 · 会议区弧形玻璃厅')
 hall=rect(-64,-58,-39.2,-35.4).union(Point(-54,-44).buffer(14.84,quad_segs=24)).union(rect(-65.4,-40,-54,-27.7))
 cover(hall,0,11.61,'e1e0da',15)
 for z in (1.12,5.28,9.44):
  curtain(hall.buffer(.121),z,1.82,'37566a',3)
  curtain(hall.buffer(.22),z+1.84,.16,'d2d5cd',15)
 for i in range(44):
  p=hall.exterior.interpolate(i/44,normalized=True)
  box(p.x,p.y,.06,.35,.38,11.74,'dbdfda',15)
 roofpoly(hall.buffer(-.4),11.66,'8f9797')
 solid(hall)
 for z in (0,4.61,9.29):
  cyl(-48.57,-68.6,z,10.51,.72,'eeece2',15,64)
  if z<9:cyl(-48.57,-68.6,z+.72,10.13,3.91,'375969',3,64)
 for j in range(52):
  a=tau*j/52
  x,y=-48.57+10.165*cos(a),-68.6+10.165*sin(a)
  box(x,y,.14,.128,.116,9.34,'697c82',27,a)
  if j%5==0:
   box(x+.38*cos(a),y+.38*sin(a),.1,.69,.59,10.26,'e6e5dd',15,a)
 for z in (3.6,8.1):
  for j in range(52):
   def P(k):return (-48.57+10.18*cos(tau*k/52),-68.6+10.18*sin(tau*k/52))
   rib(P(j),P(j+1),z,.144,.107,'8f9b9d',27)
 cyl(-48.57,-68.6,10.01,10.08,.089,'9b9c92',14,64)
 solid(Point(-48.57,-68.6).buffer(10.55))
 labBlock(rect(-58,-62.85,-40,-55.55),10,2,'yifu')
 portal((-39.25,-50.33),pi/2,'逸夫楼会议室',7.2)
 pad(-35,-50.33,10,10.72,'c5bdaf',.168,28)
 pad(-43,-120.66,26.1,10.45,'bfb9ae',.172,28)
 pad(-113,-159,13,10.89,'bfb9ae',.181,28)
 for j in range(9):pad(-54+2.9*j,-120.66,.1,10.39,'8a8078',.179,28)
 solid(rect(-69.5,-31.1,-62.5,-23.46))
 box(-66,-32.4,0,6.24,7.38,13.5,'e6e6db',15)
 for j in range(7):
  z=3.5+4.44*j
  box(-62.44,-27.28,z,.174,1.23,2.74,'406070',3)
  box(-66,-23.08,z,1.92,.14,2.74,'406070',3)
 for side in (-1,1):
  for j in range(6):
   box(-62.456,-27.28+side*2.65,1+j*5.58,.082,.29,5.55,'cfceca',15)
 for z in (34.95,39.82):box(-66,-27.28,z,7.44,8.12,.26,'e1e1d8',15)
 for s in (-1,1):
  y=-120.66+s*7.29
  box(-47,y,.12,14.15,2.7,.31,'b6af9e',15);box(-47,y,.43,13.97,2.51,.58,'556e39',4)
  for i in range(22):ball(-53.38+i*.61,y,1.03,.48,.73,.22,'b45766' if i%3 else 'da847c',4,6)
def exhibit():
 group('工科楼B座南 · 校友纪念抽油机')
 x=-313;y=-136.16
 pad(x,y,12.1,5.77,'bfb5a4',.147,28)
 box(x,y,.135,10.32,3.38,.39,'93999a',15)
 solid(rect(x-5.16,y-1.7,x+5.16,y+1.7))
 red='b64833';gray='414a50'
 for s in (-1,1):
  Y=y+1.07*s
  box(x,Y,.54,9.78,.23,.38,gray,27)
  for t in (-1,1):
   tube((x+.6+t*1.96,Y,.91),(x+.6,y+.41*s,6.64),.133,gray,27,6)
  for i in range(1,6):
   u=1.96*(1-i/6)
   tube((x+.6-u,Y-i*.11*s,.89+i*.94),(x+.6+u,Y-i*.11*s,.89+i*.94),.066,gray,27,6)
  tube((x-3.18,Y,2.1),(x-3.81,Y,5.76),.074,red,27,8)
  tube((x-3.18,Y,2.1),(x-4.27,Y,1.4),.382,red,0,10)
 box(x-2.62,y,.92,2.1,1.93,1.4,'47545b',27)
 tube((x-4.07,y,5.79),(x+4.13,y,7.61),.43,red,0,6)
 for s in (-1,1):
  pts=[(x+a,y+s*.446,z)for a,z in [(3.97,8.39),(4.76,7.72),(5.26,6.32),(5.31,5.49),(4.8,5.83),(3.56,7.41)]]
  face(pts if s>0 else pts[::-1],red)
  for i in range(6):face([pts[i-1],pts[i],(pts[i][0],y,pts[i][2]),(pts[i-1][0],y,pts[i-1][2])],red)
 for j in range(5):
  u=x+4.16+j*.226;z=7.96-j*.499
  tube((u,y-.46,z),(u,y+.46,z),.105,gray,27,10)
 tube((x+5.23,y,5.57),(x+5.23,y,.46),.034,gray,27,6)
 box(x+5.23,y,.21,.61,.72,.72,gray)
def podium():
 group('工科楼E座 · 塔楼入口及檐口')
 portal((221,-129.5),pi,'工科实验楼E座',9.45)
 pad(221,-123.65,24,10.97,'b7b7ad',.176,28)
 for i in range(9):pad(211+i*2.5,-123.65,.065,10.65,'757d7b',.183,28)
 for s in (-1,1):
  box(221+s*5.58,-129.03,.1,.91,2.26,8.37,'e5e4df',15)
  for j in range(4):box(221+s*(6.8+j*1.18),-128.63,4.49,.14,2.85,.19,'b5bcbf',27)
 box(221,-128.2,4.27,23,4.51,.31,'dae1df',15)
 for z in [4.37+7.93*i for i in range(10)]:
  for s in (-1,1):
   box(221,-147.56+s*17.3,z,56.28,.21,.267,'808b90',27)
   box(221+27.92*s,-147.56,z,.184,34.41,.27,'808b90',27)
 roofhouse(221,-148,80.22,14,8.1)
 for j in range(5):plant(202+j*3.44,-155,80.19)
 for i in range(6):plant(258,-168+i*4.12,22.16)
 pad(221,-107.5,8.6,21.39,'c7bbad',.163,28)
 for s in (-1,1):
  for k in range(5):
   x=221+s*7.2;y=-115+3.67*k
   box(x,y,.06,4.97,3.65,.27,'bbb4a7',15)
   box(x,y,.33,4.59,3.39,.41,'627745',4)
 solid(rect(192,-166,250,-129))

