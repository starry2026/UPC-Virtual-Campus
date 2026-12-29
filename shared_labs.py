"""Raised cross-links and the teaching rows in the central laboratory group."""
from science_wings import *
def complex_wing(api,j):
 b=api.b;i=b['id'];X,Y=b['base'][:2]
 if i in (10,44,45,46,47):return engineering(api,j)
 if i==16:
  from research_complex import yifu
  return yifu(api,j)
 if i in (38,39):return foundation(api,j)
 west=i==36;main,other=(19,67) if west else (20,68)
 x1,y1=point(api,main);x2,y2=point(api,other)
 l,r=(-47.681,x2) if west else (x2,45.689)
 B,T=(-36.123,36.28) if west else (-34.663,35.410)
 c=x1-9.203
 links=[(c,x1)]+([(-245.6-X,-236.4-X)] if west else [])
 shape=rectangle(l,B,r,T)
 # The footprint contains street-level through routes. Elevated links
 # follow the parent exterior's Y=14..25 strip (extension.py).
 for a,z in links:shape=shape.difference(rectangle(a,B-2,z,14-Y)).difference(rectangle(a,25-Y,z,T+2))
 f=scaffold(api,j,shape,6.494,1)
 k=f.shell;H=f.H
 f.p['story']='综合实验楼 · '+('西区' if west else '东区')+('架空连廊' if j else '门厅与柱廊')
 for n,(a,z)in enumerate(links):
  x=(a+z)/2;y=19.5-Y
  postmark(f,x,y,'楼间连廊' if j else '开放柱廊',a=pi/2)
  for s in (-1,1):
   k.b(x,y+3.723*s,.014,z-a,.136,.012,'8f9b94',STONE)
   if j:bench(k,x,y+4.422*s,5,0 if s>0 else pi)
  f.zone(('西' if not n else '东')+('连廊' if j else '侧柱廊'),'rest',(a,14.22-Y,z,24.788-Y),(x-2.331,y,1.41,-.093))
 columns=[-38.329,-11.431,3.162,28.941,42.386] if west else [-38.995,-25.541,.751,14.519,28.41,41.]
 choices=['data','tech','studio','model','work','map','bridge']
 for ii,x in enumerate(columns):
  if x+6.617>r:x=r-6.827
  if ii>0 and x-columns[ii-1]<12.777:continue
  for s in (-1,1):
   if not west and s==-1 and ii==0:continue
   bay(f,x,(B+13.392 if s<0 else T-13.392),s,choices[(ii+3*(s>0)+j)%7],12.981,11.87)
  for yy in (-14.972,14.983):
   if abs(x-x2)<8.23 and abs(y2-yy)<4.26:continue
   if any(a-.43<x<z+.43 for a,z in links):continue
   if abs(x-6.494)<3.92 and yy>0:continue
   for dx in (-3.042,3.042):f.add(demo_piece,('tech','bridge','model')[(ii+j)%3],x=x+dx,y=yy,r=pi/2)
   postmark(f,x,yy-3.592,'教学展示区')
   f.zone('教学演示岛','maker',(x-5.672,yy-3.834,x+5.671,yy+3.834),(x,yy-3.182,.316,-.207))
  if abs(x-x2)>4 and abs(x-x1)>4 and abs(x-6.494)>4.55:
   bench(k,x,-4.595,6,pi);plant(k,x+2.287,-4.575,1.227)
 postmark(f,x1+2.531,y1,'综合实验楼',a=pi/2)
 return f
def foundation(api,j):
 bid=api.b['id'];narrow=bid==38
 t=point(api,33 if narrow else 28)[1]
 l,r=(-45.14,45.14) if narrow else (-106.48,106.12)
 if narrow:shape=Polygon([(l,-5.953),(-35.642,-5.953),(-30.614,t),(r,t),(r,14.3),(l,14.3)])
 else:
  x1,y1=point(api,28);x2,y2=point(api,69)
  shape=Polygon([(l,-16.19),(r,-16.19),(r,y1),(63.281,y1),(63.281,y2),(l,y2)])
 core=-3.773 if narrow else 9.473
 f=scaffold(api,j,shape,core,1 if narrow else -1)
 f.p['story']='基础实验教学 · '+('D 区' if narrow else '实验楼')
 themes=['data','tech','model','studio','work','map','material']
 for s in (-1,1):
  for ii,x in enumerate(np.arange(l+7.97,r-6.7,13.908)):
   if abs(x-core)<10.06 and s==(1 if narrow else -1):continue
   if any(abs(x-a)<8.301 and m==s for e,n,m,a,b in f.gates):continue
   if not shape.contains(rectangle(x-6.7,min(2.664*s,13.548*s),x+6.7,max(2.664*s,13.548*s))):continue
   bay(f,x,2.664*s,s,themes[(ii+j+int(s>0)*3)%7],13.422,10.841)
   if s>0 and ii%3==1:postmark(f,x,.161,'教学区   /   '+str(j+1)+'F')
 for e,n,m,x,y in f.gates:
  postmark(f,x,y-m*2.559,'基础实验楼',a=pi if m>0 else 0)
  for s in (-1,1):plant(f.shell,x+s*2.185,y-m*3.932,1.351)
  f.zone('入口大厅','desk',(x-3.372,min(y,m*3.582),x+3.372,max(y,m*3.582)),(x,y-1.735*m,pi if m>0 else 0,-.081))
 return f

