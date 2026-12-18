"""Compile the walkable storeys. The plans are interpretative, not as-built CAD."""
from hallparts import *
from vestibule import entrance, exitframe
from roomcatalog import catalog,save,DORMS
from collections import Counter
from functools import lru_cache

LABELS=dict(dorm='六人寝室',wash='盥洗室',shower='淋浴间',reading='阅览室',library='书库',lab='实验教室',lecture='多媒体教室',office='办公室',classroom='教室',meeting='会议室',dining='就餐区',food='餐饮窗口',guest='客房',clinic='诊疗室',fitness='体能训练室',desk='服务台',utility='服务厅',lodge='值班室',annex='综合用房',shop='便利店',pool='游泳馆',gym='篮球馆',link='连廊')
LABELS['class']='教室'
KITS=[];PLANS=[]
def push(k):
 KITS.append(k);return len(KITS)-1
@lru_cache(None)
def component(fn,*args):
 return push(fn(*args))
@lru_cache(None)
def stairs(W,D,H,lo,hi):
 k,r,t=staircase(W,D,H,lo,hi)
 return push(k),r,t

def rnd(x):
 if isinstance(x,(list,tuple)):return [rnd(i) for i in x]
 if isinstance(x,dict):return {k:rnd(i)for k,i in x.items()}
 return round(float(x),5) if isinstance(x,(float,np.floating)) else int(x) if isinstance(x,np.integer) else x
def plan(L,depth,hall=0):
 return dict(L=L,D=depth,hall=hall,stair=[],pieces=[],rooms=[],exits=[],blocks=[])
def draw(p,ki,x=0,y=0,z=0,a=0,n=0):
 k=KITS[ki]
 p['pieces'].append([ki,x,y,z,a,n])
 c=round(cos(a),7);s=round(sin(a),7)
 for l,b,r,t in k.blocks:
  u,v=(l+r)*.5,(t+b)*.5
  xx,yy=x+c*u-s*v,y+s*u+c*v
  dx,dy=(abs((r-l)*c)+abs((t-b)*s))*.5,(abs((r-l)*s)+abs((t-b)*c))*.5
  p['blocks'].append([xx-dx,yy-dy,xx+dx,yy+dy])
def doorpoint(p,e,x,y,nx,ny):
 p['exits'].append([e['id'],x,y,nx,ny])
 dist=1.203
 if not p['hall'] and min(p['L'],p['D'])<4.1:dist=.754
 e['inside']=[x-nx*dist,y-ny*dist,atan2(-nx,-ny)]
def orientation(b,e):
 X,Y,z,r=b['base'];x,y,_,t=e['world']
 return (x-X)*cos(r)+(y-Y)*sin(r),-(x-X)*sin(r)+(y-Y)*cos(r),sin(r-t),cos(r-t)

def corridor(L,H,A,ends,kind,which,stair,lo,hi):
 k=Kit('走廊 · '+which)
 green=kind=='dorm';basecol='d5d0c1' if green else 'd8d2c9'
 k.b(0,0,-.126,L,A*2,.126,basecol,TILE)
 cc=min(3.224,H-.133)
 k.b(0,0,cc,L,A*2,H-cc,'e5e4dc',PLASTER)
 trim=GREEN if green else ('854335'if kind=='library'else BLUE)
 for s in(-1,1):
  k.b(0,s*(A-.186),.001,L,.089,.007,'708682' if green else '756d68',STONE)
  k.b(0,s*(A-.308),.001,L,.024,.007,'8e8b7e',STONE)
  k.b(0,s*(A-.081),cc-.124,L,.18,.122,'c7c6bf',PLASTER)
  k.b(0,s*(A-.162),cc-.069,L,.078,.033,'ffe4a9',LIGHT)
  k.b(0,s*(A-.428),cc-.012,L,.019,.016,'a3a59e',METAL)
  t=Kit()
  if s in ends:
   for j in(-1,1):t.b(j*(A+1.07)*.5,0,.0,A-1.07,.167,H-.116,WALLC,WALL)
   t.b(0,0,2.51,2.211,.174,H-2.603,WALLC,WALL)
   t.add(exitframe())
  else:
   t.b(0,0,.0,A*2,.161,H-.12,'ddd9cd',WALL)
   t.b(0,.099,.012,2*A,.053,.121,'807c74',STONE)
   t.b(0,.112,.317,2*A-.32,.052,2.144,'bda588',WOOD)
   t.tag(0,.175,1.882,min(2.713,2*A-.592),.407,which,trim,CHALK,pi)
   t.b(.0,.171,.948,.564,.016,.642,CHALK,LEVEL,pi)
   for j in (-1,1):t.b(j*(A-.406),.182,.567,.066,.053,1.442,SUN,LIGHT)
  k.add(t,s*L/2,0,0,s*pi/2)
 n=round(L/3.842)
 for i in range(n):
  x=(i+.5)*L/n-L/2
  light(k,x,0,cc-.018,1.394,.283)
  if i%3==1:k.post(x+.94,0,cc-.072,.086,.056,'d1d6ce')
  if i%5==1 and abs(x-stair[0])>2.7:
   k.b(x,0,cc-.227,.037,.189,.231,'627678',METAL)
   k.tag(x+.022,.0,cc-.426,.949,.212,'疏散通道',trim,CHALK,pi/2)
   k.sign(x-.025,0,cc-.426,.856,.167,'疏散通道',CHALK,-pi/2)
 x,s,run,y0,W,depth=stair
 for j in (-1,1):
  u=x+j*(W/2-.081)
  k.b(u,s*(A-.099),0,.176,.274,cc,'767f7a',STONE)
  k.b(u,s*(A-.246),1.389,.18,.037,.365,trim,METAL)
  k.b(u,s*(A-.27),1.459,.164,.021,.197,CHALK,LEVEL,0 if s>0 else pi)
 k.b(x,s*(A-.196),cc-.509,W,.187,.473,trim,METAL)
 k.sign(x,s*(A-.296),cc-.278,1.561,.217,'楼梯间    STAIRS',CHALK,0 if s>0 else pi)
 return k

def kindof(b,i,s,n,j):
 kind=b['kind'];k=b['id']
 if kind=='dorm':
  if s==-1 and i==n-1:return 'wash'
  if i==0 and s==1 and k in DORMS[3:9] and j>0:return 'shower'
  return 'dorm'
 if kind=='class':return 'lecture' if (i+s)%3==0 or k==14 else 'class'
 if kind=='clinic':return 'office'if i%4==3 else 'clinic'
 if kind=='meeting':return ('meeting','lecture','office','meeting')[(i+(s>0))%4]
 if kind=='lab':return ('lab','lab','lecture','lab','office','lab')[(i+(s>0))%6]
 if kind=='library':return 'reading'if (i+(s>0))%4 in (0,1,3) else 'library'
 if kind=='dining':return 'food' if s==1 and i%4!=0 else 'dining'
 if kind=='guest':return 'meeting'if not j and i%2==0 else 'guest'
 if kind=='fitness':return 'fitness'if i%3!=2 else 'office'
 if kind=='office':return 'meeting'if i%3==2 else 'office'
 return 'office'

def tower(b,doors):
 L0,D0=b['span'];H=b['h'];kind=b['kind'];k=b['id'];F=b['floors'];res=kind=='dorm'
 W,D,A=(4.18,7.32,1.556) if res else (8.18,9.48,2.06)
 if k==40:W,D,A=7.94,7.72,1.693
 if k==63:W,D,A=7.76,8.88,1.914
 N=min(36,max(3,int((L0-.36)/W)));L=N*W
 slots=[(i,s)for i in range(N)for s in(-1,1)]
 xc=lambda i:(i+.5)*W-L/2
 taken={};ends={};doorends=set()
 for e in doors:
  x,y,dx,dy=orientation(b,e);j=e['floor']
  if abs(dx)>abs(dy)*1.12:
   ss=-1 if dx>0 else 1
   if (ss,j) not in ends:
    ends[ss,j]=e;doorends.add(ss);continue
  s=-1 if dy>0 else 1
  i=min((u for u in range(N) if (u,s,j) not in taken),key=lambda u:abs(xc(u)-x))
  taken[i,s,j]=e
 used={(i,s)for i,s,j in taken}
 it,st=min([v for v in slots if v not in used],key=lambda v:abs(xc(v[0]))+(.661 if v[1]<0 else 0))
 # One fixed vertical core per wing, aligned across all floors.
 if not res and N>=5:
  reception=min([v for v in slots if v not in used and v!=(it,st)],key=lambda v:abs(xc(v[0])-xc(it))+(3.0 if v[1]==st else 0))
 elif res and N>=6:
  reception=min([v for v in slots if v not in used and v!=(it,st) and v not in ((N-1,-1),(0,1))],key=lambda v:abs(xc(v[0])-xc(it))+(1.5 if v[1]==st else 0))
 else:reception=None
 b['levels']=[];cache={}
 for j in range(F):
  lo=j!=0;hi=j<F-1
  entrances=tuple(e['id'] for e in doors if j==e['floor'])
  key=(lo,hi,entrances)
  if key in cache:b['levels'].append(cache[key]);continue
  balcony=res and k in DORMS[:19]
  p=plan(L,2*(A+D+(1.263 if balcony else 0)),A);p['W']=W
  p['balcony']=balcony
  p['stairIndex']=len(p['pieces'])
  ki,run,start=stairs(W,D,H,lo,hi)
  draw(p,ki,xc(it),st*A,0,0 if st>0 else pi)
  p['stair']=[xc(it),st,run,start,W,D]
  gate=[]
  for s in(-1,1):
   if (s,j)in ends:
    gate.append(s);doorpoint(p,ends[s,j],s*L/2,0,s,0)
  mid=corridor(L,H,A,gate,kind,b['name'],p['stair'],lo,hi)
  seq=0
  for i,s in slots:
   if (i,s)==(it,st):continue
   x,y,a=xc(i),s*A,0 if s>0 else pi
   if (i,s,j)in taken:
    e=taken[i,s,j];doorpoint(p,e,x,s*(A+D),0,s)
    ki=component(lobby,W,D,H,kind,False,b['name'])
    draw(p,ki,x,y,0,a);mid.tag(x,s*(A-.122),min(H-.52,2.698),2.033,.31,'出口   EXIT',GREEN,CHALK,a)
    mid.sign(x,s*(A-.09),min(H-.52,2.698),1.843,.217,'门厅   LOBBY',CHALK,a+pi)
    continue
   if balcony and (kindof(b,i,s,N,j)!='dorm' or ((i,s)==reception and not j)):
    p['blocks'].append([x-W/2,s*(A+D)-.091,x+W/2,s*(A+D)+.091])
   if (i,s)==reception and (not j or not res):
    title=dict(library='咨询与借阅',lab='实验教学中心',clinic='导诊服务',dining='餐厅服务台',dorm='公寓服务台',meeting='会议接待',classroom='教学服务台').get(kind,'服务台')
    ki=component(lobby,W,D,H,'desk',True,title)
    draw(p,ki,x,y,0,a)
    mid.tag(x,s*(A-.122),min(H-.52,2.656),1.754,.311,title,INK,CHALK,a)
    continue
   what=kindof(b,i,s,N,j)
   seed=(i*7+k*5+(s==1)*3)%(8 if res else 3)
   if what=='dorm':ki=component(dorm,W,D,H,seed,k in DORMS[19:])
   else:ki=component(common,W,D,H,what,seed)
   seq+=1
   draw(p,ki,x,y,0,a,seq)
   p['rooms'].append([seq,x,y,s,what,ki])
   trim='236b60' if res else ('76412e'if kind in ('library','meeting') else BLUE)
   mid.serial(x+s*1.011,y-.121*s,1.769,.529,.251,seq,a,trim)
   mid.tag(x-1.157*s,y-.125*s,1.706,.689,.186,LABELS[what],trim,CHALK,a)
   if i%4==2:
    pr=Kit();poster(pr,-W/2+.731,-.087,1.132,0,1.014,.652,('校园生活','信息公告','校园风采')[(i+(s>0))%3])
    if W>5:mid.add(pr,x,y,0,a)
   if W>5 and i%3==1:
    mid.b(x+s*2.578,y-s*.122,.118,.758,.134,1.062,'ad644f',PAINT)
    mid.tag(x+s*2.578,y-s*.216,.692,.519,.16,'消防设施','914433',CHALK,a)
  draw(p,push(mid))
  cache[key]=len(PLANS);b['levels'].append(len(PLANS));PLANS.append(p)

def single(b,doors):
 k=b['id'];kind=b['kind'];L,D=b['span'];H=b['h']
 e=doors[0]
 if kind in ('gym','pool'):
  if k==6:L,D=57.,38.
  if k==7:L,D=36.,24.
  p=plan(L,D)
  court=openCourt(L,D,H,kind)
  # Leave each exit unobstructed at eye level. Split the two long curtain walls.
  overlays=Kit('场馆门厅')
  if k==74:
   court.boxes=[q for q in court.boxes if not (abs(q[1]-D)<.05 and (q[9]==GLAZE or (q[9]==WALL and q[5]<1.22)))]
   doors=sorted(doors,key=lambda e:e['id'])
   for xx in (-21,0,21):overlays.b(xx,D,2.617,2.34,.11,H-2.736,'8faeb9',GLAZE)
   for a,c in ((-28.5,-22.17),(-19.83,-1.17),(1.17,19.83),(22.17,28.5)):
    overlays.b((a+c)/2,D,0,c-a,.188,1.04,WALLC,WALL)
    overlays.b((a+c)/2,D,1.04,c-a,.108,H-1.212,'8faeb9',GLAZE)
  for j,e in enumerate(doors):
   if k==74:x,y,nx,ny=(j-1)*21.,D/2,0,1
   else:
    nx,ny=[(1,0),(0,1),(-1,0),(0,-1)][j]
    x,y=nx*L/2,ny*D/2
   doorpoint(p,e,x,y,nx,ny)
   overlays.add(exitframe(2.271),x,y+D/2,0,atan2(nx,-ny))
   overlays.b(x,y+D/2,2.533,.194 if nx else 2.489,2.489 if nx else .194,.505,FRAME,METAL)
  court.add(overlays)
  draw(p,push(court),0,-D/2)
 elif kind=='link':
  L,D=round(min(L,39),1),6.58;p=plan(L,D)
  t=Kit('连廊')
  base(t,L,D,H);wallSides(t,L,D,H)
  for s in (-1,1):
   for i in range(-5,6):
    x=i*L/11;y=D/2+s*D/2
    if s==-1 and i==0:continue
    q=Kit();bayEnd(q,L/11,0,H);t.add(q,x,y,0,pi if s<0 else 0)
    if s>0 and i%2:
     bench(t,x,y-.591,3,0)
     light(t,x,D/2,H-.129)
  t.add(exitframe());t.b(0,0,2.541,L/11,.16,H-2.582,'ece8da',WALL)
  for i,n in enumerate((1,2)if k==34 else(2,3)):
   s=1 if i==0 else -1
   t.tag(s*(L/2-.211),D/2,1.693,1.882,.36,str(n)+' 号公寓',GREEN,CHALK,-s*pi/2)
  draw(p,push(t),0,-D/2);doorpoint(p,e,0,-D/2,0,-1)
  b['offset']=1
 else:
  # Orient each small service room and its outside view to the mapped doorway.
  b['base'][3]=e['world'][3]
  if k==77:L,D=5.73,4.88
  elif min(L,D)<4.1:L,D=max(L,2.787),max(D,2.82)
  else:L,D=min(L,13.74),min(D,8.37)
  p=plan(L,D)
  ki=push(smallHall(L,D,H,kind,b['name']));draw(p,ki,0,-D/2)
  doorpoint(p,e,0,-D/2,0,-1)
 b['levels']=[len(PLANS)]*b['floors'];PLANS.append(p)

def shapes():
 # Unit cube, ten-sided cylindrical bars and posts. Shared vertex order and winding.
 geom=[]
 def tri(a,b,c,n1,n2=None,n3=None):
  for pt,normal in ((a,n1),(b,n2 or n1),(c,n3 or n1)):geom.extend((*pt,*normal))
 for i in range(3):
  for s in(-1,1):
   n=np.eye(3)[i]*s;u=np.eye(3)[(i+1)%3];v=np.cross(n,u)
   a,b,c,d=[(n+x*u+y*v)*.5 for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))]
   tri(a,b,c,n);tri(a,c,d,n)
 off=len(geom)//6
 for i in range(10):
  a=tau*i/10;b=tau*(i+1)/10;n=(cos(a),sin(a),0);m=(cos(b),sin(b),0)
  pts=[(k[0]*.5,k[1]*.5,z)for k,z in ((n,-.5),(m,-.5),(m,.5),(n,.5))]
  p,q,r,t=pts
  tri(p,q,r,n,m,m);tri(p,r,t,n,m,n)
  tri((0.,0.,.5),t,r,(0,0,1));tri((0.,0.,-.5),q,p,(0,0,-1))
 return [off,geom]
def main():
 data=catalog()
 data['labels']=LABELS;data['shapes']=shapes()
 for b in data['buildings']:
  doors=[data['doors'][i]for i in b['doors']]
  for e in doors:e['kit']=push(entrance(e,b))
  if b['floors']==1 or b['kind']=='link':single(b,doors)
  else:tower(b,doors)
  assert all('inside' in e for e in doors),b
 from facadekit import compile_facades
 data['exterior']=compile_facades(push)
 print('facades',data['exterior'])
 from vestibule import cabin
 data['cab']=push(cabin())
 from windowtrim import compile_windows
 compile_windows(push,data)
 from elevations import compile_details
 compile_details(push,data)
 data['plans']=PLANS
 counts=Counter(t[4] for b in data['buildings'] for i in b['levels'] for t in PLANS[i]['rooms'])
 data['counts']=dict(counts)
 print('levels',sum(b['floors']for b in data['buildings']),'plans',len(PLANS),'rooms',sum(counts.values()),counts)
 materialize(KITS,data)
 save(D/'manifest.json',rnd(data))
 print('manifest',round((D/'manifest.json').stat().st_size/1e6,2),'MB')
if __name__=='__main__':main()
