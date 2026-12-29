"""Academic wings aligned to the geometry of the exterior release."""
from science_wings import *
from shapely.geometry import Point
def yifu(api,j):
 # Translate the exterior component rectangles of labs.yifuComplex into
 # the same local frame as its portals. Eastern assembly rooms only occupy
 # the lower storeys. The upper storeys use the laboratory spine.
 (east,_),(_,south),(rotunda,yhall)=[point(api,i) for i in (40,41,42)]
 plates=[rectangle(24.,-71.31,east,16.22),
         rectangle(-64.,-49.8,24.16,-28.001),
         rectangle(-65.4,-28.113,-44.,5.04),
         rectangle(-44.201,-12.08,-16.978,5.04),
         Polygon([(-23,5),(-7,-11),(37,33),(22,48)]),
         rectangle(21.941,15.912,47.094,45.)]
 # Only the section directly under the crossbar is open above the third floor.
 if j<3:
  plates+=[rectangle(-20.35,south,.984,-49.72),rectangle(1.987,-28.335,24.18,-5.423)]
 if j<2:
  plates+=[rectangle(40.041,34.837,rotunda,57.581),
    Point(50.,49.).buffer(14.773,quad_segs=5),rectangle(38.612,53.,50.21,65.279),Point(55.43,24.4).buffer(10.127,quad_segs=5)]
 shape=unary_union(plates).buffer(0).simplify(.048)
 f=scaffold(api,j,shape,30.064,-1,8.172)
 p=f.p;k=f.shell;H=f.H
 p['story']='逸夫楼 · '+('实验翼与弧形会议区' if j<2 else '实验教学与研讨')
 choices=['data','tech','studio','material','work','map','rig','geo']
 for i,x in enumerate([-56.414,-42.598,-28.782,-14.966,-1.15,12.666]):
  # West crossbar has a corridor on the north, bedrooms never occupy it.
  if j==0 and i==3:continue
  bay(f,x,-35.477,-1,choices[(i+j)%len(choices)])
 for i,x in enumerate([-58.348,-44.791,-31.234]):
  bay(f,x,-7.192,1,choices[(i+j+1)%len(choices)],13.042,11.451)
 for v in (-56.761,-33.072,7.261):
  if v==-33.072:continue
  bay(f,36.12,v,1 if v>0 else -1,choices[(j+3)%len(choices)],13.183,11.258)
 # The main spine stays open from its middle entrance to both wings.
 for x in (27.53,43.81):
  for yy in (-53.32,-41.266,-17.712):f.add(demo_piece,'material' if x<33 else 'tech',x=x,y=yy,r=pi/2)
 if j<3:
  x=point(api,41)[0]
  if not j:postmark(f,x,south+3.2,'逸夫实验楼')
  for t in (-1,1):
   f.add(demo_piece,'model',x=x+t*5.717,y=south+6.076,r=pi/2)
  f.zone('南门展厅','maker',(-20.18,south+.21,.833,-50.36),(x,south+1.841,.446,-.139))
  for t in (-1,1):
   for yy in (-21.522,-14.271):
    table(k,13.231+5.169*t,yy,3.918,1.041)
    for v in (-1,1):
     for m in (-1,0,1):chair(k,13.231+t*5.169+m*1.194,yy+.946*v,0 if v<0 else pi,'475c61')
  f.zone('研讨区','studio',(2.38,-27.531,23.82,-6.64),(12.89,-24.736,.353,-.147))
 for i in range(5):
  y=i*7.32-1.8
  for a in (-1,1):
   x=y-5.774+9.411*a
   if abs(x-30)<4.:continue
   if shape.contains(rectangle(x-1.6,y-1.6,x+1.6,y+1.6)):
    f.add(demo_piece,'rig' if i%2 else 'bridge',x=x,y=y,r=pi/4)
  k.b(y-5.774,y,H-.299,13.038,.239,.184,'b4a897',METAL,-pi/4)
 postmark(f,8.041,14.183,'斜向连廊  /  会议区' if j<2 else '学术交流廊',a=-pi/4)
 f.zone('斜向交流廊','rest',(1.058,6.582,21.7,33.15),(4.651,10.421,.821,-.174))
 if j<2:
  # Meetings in the drum, a raked academic auditorium behind the glazed foyer.
  auditorium(f,51.839,39.469,19.373,17.481,'逸夫礼堂' if not j else '逸夫楼报告厅','854737' if not j else '375b80')
  table(k,55.353,24.513,8.172,1.975,.767,'9a6443')
  for s in (-1,1):
   for i in range(6):chair(k,51.984+i*1.338,24.513+s*1.573,0 if s<0 else pi,'4c605c')
  postmark(f,55.434,30.024,'小会议室',a=pi)
  f.zone('弧形会议区','meeting',(47.76,16.621,63.39,32.71),(49.77,19.81,.994,-.15))
  postmark(f,48.613,36.171,'逸夫会议中心','7e452b')
  for x in (41.838,46.34,56.83,61.395):plant(k,x,37.444,1.174)
 else:bay(f,36.18,31.08,1,'work')
 return f

