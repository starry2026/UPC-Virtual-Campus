"""Three graduate residences with long spines and distinct northern returns.
Local origin, direction and paths are fixed by the actual game entrances.
The schedule of rooms and shared workspaces is illustrative.
"""
from campus_spaces import *
from residence_interiors import residence,profile,CN,laundry

def graduate(api,j):
 b=api.b;bid=b['id'];H=b['h'];front,side=sorted(api.doors,key=lambda e:e['side'])
 cx={41:367.,42:358.5,43:366.5}[bid]
 A=1.757
 D={41:9.18,42:9.552,43:9.699}[bid];edge=A+D
 # The side entrance to #3 faces east, near the end of the west return.
 # The other two side doors lie on the same frontage as the main door.
 fx,fy=front['world'][:2];sx,sy=side['world'][:2]
 ang=-.02989 if bid==41 else atan2(fy-sy,fx-sx)
 face=1 if bid==43 else -1
 cy=fy-((fx-cx)*sin(ang)+face*edge)/cos(ang)
 b['base'][0],b['base'][1],b['base'][3]=cx,cy,ang
 xdoor=api.orientation(b,front)[0];xside,yside=api.orientation(b,side)[:2]
 L,R,wl,wr,T={
  41:(-77.083,77.156,-77.083,xside,yside+5.64),
  42:(-69.232,69.972,53.17,69.972,27.271),
  43:(-73.881,74.29,53.675,74.29,30.044)}[bid]
 b['span']=[R-L,T+edge]
 # Gap for the 5.4 m stair enclosure, opposite the public entrance.
 def length(s):return (wr if bid==41 and s>0 else L,wl if bid!=41 and s>0 else R)
 u0,v0=length(-face);count=round((v0-u0-5.4)/4.421)
 W=round((v0-u0-5.4)/count,5)
 leftcount=round((xdoor-u0-2.7)/W);core=u0+leftcount*W+2.7
 q=Floor(api,j,2*max(-L,R)+1.185,2*T+1.237,A,core,-face,D)
 p,k=q.p,q.shell
 p.update(balcony=False,roomDepth=D,frames={},court=True,
  story=b['name']+(' · 西端侧厅' if bid==41 else ' · 东翼共享区'))
 p['bounds']=[L-.28,-edge-.394,R+.28,T+.264]
 p['outline']=[(L,-edge),(L,T if bid==41 else edge),(wr if bid==41 else wl,T if bid==41 else edge),(wr if bid==41 else wl,edge if bid==41 else T),(R,edge if bid==41 else T),(R,-edge)]
 tint={41:'245b68',42:'77432e',43:'395c82'}[bid]
 def glass(x,y,u,v,offset=None):
  w=hypot(u-x,v-y)
  outerwall(k,(x,y),(u,v),H,[] if offset is None else [offset],2)
  for a,d in ([(0,w)] if offset is None else [(0,offset-1.219),(offset+1.219,w)]):
   if d-a<.01:continue
   xc=x+(u-x)*(a+d)*.5/w;yc=y+(v-y)*(a+d)*.5/w
   k.stop(xc,yc,.131+abs(u-x)*(d-a)/w,.131+abs(v-y)*(d-a)/w)
 # Adapt the same corridor to different directions of entry.
 q.slabs([(L,-A,R,A),(wl,A,wr,T)],'d4d0c4')
 glass(L,-A,L,A);glass(R,A,R,-A)
 for s in (-1,1):
  k.b((L+R)/2,s*(A-.52),.003,R-L,.067,.006,tint,STONE)
  k.b((L+R)/2,s*(A-.24),H-.252,R-L,.323,.135,'e4e0d3',PLASTER)
 for i,x in enumerate(np.arange(L+1.675,R-.708,3.514)):
  light(k,x,0,H-.158,1.432,.324)
  if not i%6:k.b(x,0,H-.197,.181,2*A,.069,'adaeaa',METAL)
 def home(x,s,w,slot,utility=False):
  a=0 if s>0 else pi;n=len(p['rooms'])+1
  if utility:
   ki=q.add(laundry,w,D,H,0,x=x,y=s*A,r=a,n=n)
   name='自助洗衣房';kind='laundry';title='洗衣房'
  else:
   props=profile(bid,slot,s,j)
   ki=q.add(residence,w,D,H,*props,x=x,y=s*A,r=a,n=n)
   kind='dorm';name=api.kits[ki].name;title=CN[props[0]]
  k.stop(x,s*edge,w+.053,.169)
  q.zone(name,kind,(x-w*.5,min(s*(A+.021),s*edge),x+w*.5,max(s*(A+.021),s*edge)),(x,s*(A+.618),-a,-.078),ki)
  p['frames'][str(n)]=[x,s*A,a,w]
  k.serial(x+1.074*s,s*(A-.124),1.762,.533,.266,n,a,tint)
  k.tag(x-1.169*s,s*(A-.114),1.746,.779,.206,title,tint,CHALK,a)
  k.b(x+.798*s,s*(A-.131),2.364,.154,.108,.101,'dbb974',METAL,a)
 for i in range(count):
  home(u0+(i+.5)*W+(5.4 if i>=leftcount else 0),-face,W,i,i==count-1 and j==0)
 # Allocate the bays between entrances. A wide ground entrance becomes
 # an overlook/lounge on upper floors, preserving the same structural bays.
 lo,hi=length(face)
 entries=[(xdoor,front,3.128)]
 if bid!=41:entries=[(xside,side,2.267)]+entries
 w=4.428;start=lo
 for h,(x,e,gap)in enumerate(entries):
  u=x-gap
  if h:gap0=entries[h-1][2];prev=entries[h-1][0]+gap0
  else:prev=lo
  if h==0:
   n=int((u-lo)/w)
   for i in range(n):home(lo+(i+.5)*w,face,w,i)
   start=lo+n*w
  nextend=hi if h==len(entries)-1 else entries[h+1][0]-entries[h+1][2]
  n=int((nextend-x-gap)/w)
  finish=nextend-n*w
  if h<len(entries)-1:
   spare=finish-(x+gap);finish-=spare*.45
  for i in range(n):home(finish+(i+.5)*w,face,w,i+11+h*5)
  opened=e['floor']==j
  if opened:q.exit(e,x,edge*face,0,face)
  if face>0:glass(start,edge,finish,edge,x-start if opened else None)
  else:glass(finish,-edge,start,-edge,finish-x if opened else None)
  q.slabs([(start,min(A*face,edge*face),finish,max(A*face,edge*face))],'c7c1b4' if not j else 'd0cbbd')
  ang=0 if face>0 else pi
  center=(start+finish)/2;width=finish-start
  for u in (start+1.005,finish-1.005):
   for v in (1.842,5.781):light(k,u,face*(A+v),H-.177,.26,2.029)
  if not j:
   title='公寓门厅' if e==front else '侧门厅'
   name=title+' · 门禁与信息栏'
   for u in (-1,1):
    k.b(x+1.463*u,face*(edge-2.314),0,.253,1.264,.997,'9ea5a4',STEEL)
    k.b(x+1.463*u,face*(edge-2.314),.994,.271,1.283,.095,FRAME,METAL)
    k.b(x+1.463*u,face*(edge-2.314),1.077,.061,.792,.052,'6df2c5',LIGHT)
    k.stop(x+1.463*u,face*(edge-2.314),.271,1.283)
   deskx=finish-.84 if finish-x>x-start else start+.84
   table(k,deskx,face*(A+3.347),.941,3.21,.914,'a77f59')
   k.b(deskx,face*(A+3.347),.051,.835,3.135,.81,tint,PAINT)
   k.b(deskx,face*(A+3.347),.916,.073,.651,.511,INK,SCREEN)
   k.b(deskx,face*(A+3.347),.918,.421,.274,.042,FRAME,STEEL)
   plant(k,deskx,face*(A+5.569))
   kind='desk'
  else:
   title='自习角' if e==front else '休息区'
   name='沿窗'+title
   if e==front:
    table(k,center,face*(edge-.81),width-.71,.844)
    for dx in np.arange(-width/2+1.039,width/2-.446,1.248):
     chair(k,center+dx,face*(edge-1.573),ang,tint)
     k.b(center+dx,face*(edge-.769),.755,.343,.218,.031,'ebe2c9',CLOTH)
   else:
    bench(k,center,face*(edge-1.021),3,ang)
   water(k,start+.373,face*(A+3.267),pi/2)
   plant(k,finish-.603,face*(A+5.947),1.174)
   kind='quiet'
  way(k,x,A*face,H,title,tint,ang,min(2.712,width-.6),2.538)
  q.zone(name,kind,(start+.142,min(face*(A+.117),face*(edge-.31)),finish-.142,max(face*(A+.117),face*(edge-.31))),(x,face*(A+.47),-ang,-.137),None)
  start=finish+n*w
 # North-facing gallery. A clear route runs parallel to the outside wall.
 glass(wl,A,wl,T);glass(wl,T,wr,T)
 if bid==41 and j==0:
  q.exit(side,wr,yside,1,0)
  glass(wr,T,wr,edge,T-yside)
 else:glass(wr,T,wr,edge)
 # On the side adjoining the main row of bedrooms, the return is
 # closed by the bedroom party wall up to the window line.
 join=wr if bid==41 else wl
 k.stop(join,(edge+A)*.5,.134,edge-A)
 mid=(wr+wl)/2
 aisle=wr-3.01 if bid==41 else wl+3.976
 for u in np.arange(wl+1.61,wr-.629,3.788):
  for v in np.arange(A+1.776,T-.763,3.661):light(k,u,v,H-.177,1.75,.351)
 k.b(aisle-1.162,(T+A)/2,.003,.083,T-A,.006,tint,STONE)
 k.b(aisle+1.162,(T+A)/2,.003,.083,T-A,.006,tint,STONE)
 way(k,aisle,A+.393,H,'西侧门厅' if bid==41 and not j else '共享自习区',tint,0.,2.724,2.549)
 # Study tables on the quiet side, away from the washroom entrance.
 x0=wl+3.697 if bid==41 else wr-3.587
 for i,y0 in enumerate(np.arange(A+3.559,T-2.591,4.936)):
  for ix in range(1+(bid!=41)):
   x1=x0-ix*5.016
   table(k,x1,y0,3.348,1.205,.768,'bd905e')
   k.b(x1,y0,.766,3.242,.068,.372,tint,CLOTH)
   for s in (-1,1):
    for m in (-1,0,1):
     chair(k,x1+m*1.038,y0+s*.996,0 if s<0 else pi,tint if i%2 else '85745f')
     if (i+m+s)%2:k.b(x1+1.038*m,y0+.3*s,.775,.381,.272,.042,'eff3e9',CLOTH,.119)
    k.post(x1+1.443*s,y0,1.135,.019,.429,FRAME)
   k.b(x1,y0,1.534,3.068,.159,.069,FRAME,METAL)
   k.b(x1,y0,1.503,3.021,.137,.037,SUN,LIGHT)
 if bid==41:
  water(k,wr-.38,15.357,-pi/2)
  if j==0:way(k,aisle,yside-2.029,H,'侧门   EXIT  →',GREEN,pi,2.141,2.672)
 else:
  water(k,wl+.341,edge+3.262,pi/2)
  bench(k,mid,T-.895,4,0)
 for v in (A+1.098,T-1.044):plant(k,wl+.913,v,1.244)
 view=(aisle,A+1.954,-.389 if bid==41 else .583,-.124)
 q.zone(('西翼' if bid==41 else '东翼')+' · 共享研读区','quiet',(wl+.12,A+.089,wr-.122,T-.181),view)
 return q

