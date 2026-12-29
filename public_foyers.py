"""Public foyer links for the administration and conference buildings."""
from science_wings import *

def foyer(api,j):
 b=api.b
 if b['id']==69:
  x,y=point(api,121)
  shape=rectangle(-18.412,-12.221,10.95,14.982)
  if not j:shape=shape.union(rectangle(x-3.611,y,-9.422,-5.978))
  f=scaffold(api,j,shape,-2.934,1)
  f.p['story']='行政中心 · '+('服务大厅' if not j else '办公与小型会议')
  bay(f,3.931,-2.478,-1,'studio' if j%4 in(0,2)else 'work',12.216,9.131)
  bay(f,-12.439,2.751,1,'work',10.481,11.511)
  if j:bay(f,-11.672,-2.48,-1,'work' if j%2 else 'studio',12.203,9.126)
  k=f.shell
  if not j:
   for m in range(3):
    u=x+8.424+m*2.697
    table(k,u,-8.087,2.679,.95,.937,'af805d')
    k.b(u,-8.474,.124,2.616,.226,.751,'275762',PAINT)
    monitor(k,u,-8.05,.952,pi,True)
    chair(k,u,-7.119,pi,'325b60')
   postmark(f,x+8.398,-11.47,'行政服务大厅')
   f.zone('服务前厅','service',(x-3.5,y+.02,-16.477,-6.14),(x,y+1.43,.831,-.19))
  bench(k,7.218,8.331,5,-pi/2)
  plant(k,7.176,11.626,1.25)
  return f
 a,t=point(api,27);l,c=point(api,70)
 # The upper tower is set back from both ends of the podium.
 if j<2:
  shape=unary_union([rectangle(l,-29.476,-28.,15.067),rectangle(-33.,-45.657,72.471,t),rectangle(39.319,6.921,72.471,45.217)])
 else:shape=rectangle(-44.733,-20.48,59.793,t)
 f=scaffold(api,j,shape,11.939,-1)
 f.p['story']='国际交流 · '+('会议前厅' if not j else '分组会议与研讨')
 k=f.shell
 for ii,x in enumerate((-36.991,-23.428,-9.865,3.698,21.169,34.732,48.295)):
  bay(f,x,-4.721,-1,'work' if (ii+j)%3==0 else 'studio',12.84,12.34)
  if x<-34 and j<2:continue
  if abs(x-a)>7.224:
   bench(k,x,t-1.1,5,0);plant(k,x+1.831,t-1.143,1.277)
   k.b(x,t-1.011,H1:=f.H-.367,6.142,.377,.153,'946646',WOOD)
   light(k,x,t-1.067,H1-.006,3.716,.191)
 if j<2:
  auditorium(f,-57.345,-22.862,25.55,18.968,'国际交流报告厅','2c6277')
  auditorium(f,34.091,-42.654,32.589,21.091,'学术报告厅','814b35')
  for i,x in enumerate((-23.57,-9.896,3.961)):bay(f,x,-25.97,-1,'studio',13.18,14.184)
  for i,x in enumerate((47.923,63.036)):bay(f,x,28.681,1,'studio',14.391,14.457)
  postmark(f,-68.77,c,'国际交流中心',a=-pi/2)
  for n in range(6):
   x=-63.812+n*5.61
   table(k,x,3.991,2.689,.91,.936,'a47c5a')
   monitor(k,x,3.913,.94,pi,True)
   chair(k,x,4.778,pi,'3a736d')
  f.zone('会议报到区','desk',(l+.05,-2.,-34.,14.974),(l+1.925,c,1.776,-.087))
  for s in (-1,1):
   for m in range(4):
    x=55.277+s*8.579
    bench(k,x,11.529+m*3.739,5,s*pi/2)
    plant(k,x,12.989+m*3.739)
  postmark(f,55.18,14.749,'休息与交流')
  f.zone('交流前厅','rest',(39.832,8.779,71.611,26.915),(55.22,9.458,.427,-.087))
 for u in (-4.81,4.81):
  table(k,a+u,t-3.718,3.11,1.15,.96)
  k.b(a+u,t-3.19,.061,3.059,.097,.856,'2b5967',PAINT)
  monitor(k,a+u,t-3.813,.971,0,True)
 postmark(f,a,t-2.287,'会议服务   SERVICE',a=pi)
 f.zone('接待处','desk',(a-7.36,1.458,a+7.36,t-.047),(a,t-1.379,3.762,-.162))
 return f

