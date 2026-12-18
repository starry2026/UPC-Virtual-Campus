from pathlib import Path
groups=[]
def group(label):groups.append((label,len(faces)))
import numpy as np, random, os,sys,math,subprocess
from math import *
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
random.seed(1953)
U=random.uniform; pick=random.choice
V=np.array
def norm(v):return v/np.linalg.norm(v)
@lru_cache(None)
def rgb(c):return tuple(bytes.fromhex(c)[j]/255 for j in range(3))
verts=[];faces=[]
def face(points,c,m=0,n=None):
 a,b,d=points[:3]
 if n is None:
  x,y,z=[p-q for p,q in zip(b,a)];i,j,k=[p-q for p,q in zip(d,a)]
  n=(y*k-z*j,z*i-x*k,x*j-y*i);l=hypot(*n) or 1;n=tuple(t/l for t in n)
 tail=(*n,*(rgb(c) if type(c)==str else c),m)
 h=len(verts)
 verts.extend((*p,*tail) for p in points)
 for j in range(1,len(points)-1):faces.append((h,h+j,h+j+1))
def box(x,y,z,w,d,h,c,m=0,r=0):
 a=cos(r)*w/2;b=sin(r)*w/2;e=-sin(r)*d/2;f=cos(r)*d/2
 l=[(x-a-e,y-b-f,z),(x+a-e,y+b-f,z),(x+a+e,y+b+f,z),(x-a+e,y-b+f,z)]
 u=[(x,y,z+h) for x,y,z in l]
 face(u,c,m)
 for i in range(4):face([l[i-1],l[i],u[i],u[i-1]],c,m)
 if z>1:face(l[::-1],c,m)
def pad(x,y,w,d,c,z=.03,m=0):
 face([(x-w/2,y-d/2,z),(x+w/2,y-d/2,z),(x+w/2,y+d/2,z),(x-w/2,y+d/2,z)],c,m)
def tube(a,b,r,c,m=0,N=10,r2=None):
 a=V(a);b=V(b);n=norm(b-a);i=norm(np.cross(n,[1,0,0] if abs(n[0])<.8 else [0,1,0]));j=np.cross(n,i)
 ring=[i*cos(k*tau/N)+j*sin(k*tau/N) for k in range(N)]
 l=[a+r*t for t in ring];u=[b+(r if r2==None else r2)*t for t in ring]
 for k in range(N):face([l[k-1],l[k],u[k],u[k-1]],c,m)
 face(u,c,m,n);face(l[::-1],c,m,-n)
def cyl(x,y,z,r,h,c,m=0,N=32):tube((x,y,z),(x,y,z+h),r,c,m,N)
def ball(x,y,z,w,d,h,c,m=0,N=10,jitter=0):
 for j in range(N//2+1):
  a=j*tau/N-pi/2
  ring=[]
  for k in range(N):
   b=k*tau/N+(j%2)*pi/N
   q=U(1-jitter,1+jitter) if j and j<N//2 else 1
   ring.append((x+w*cos(a)*cos(b)*q,y+d*cos(a)*sin(b)*q,z+h*sin(a)*q))
  if j:
   for k in range(N):
    if j>1:face([prev[k-1],prev[k],ring[k]],c,m)
    if j<N//2:face([prev[k-1],ring[k],ring[k-1]],c,m)
  prev=ring
stone='f4f0e5';trim='d8d7cf';glass='41677b';roof='959e9f';lawn='8bac50';road='808589';walk='ded5c3'
group('Central promenade')
# Central promenade
pad(0,420,2400,1320,lawn,0,4)
pad(0,1250,5200,2900,lawn,-.28,4)
pad(0,-82.25,59,128.5,road)
pad(0,1.5,59,39,'c6bcae',.044,28)
pad(0,74,59,106,'858583',.049)

pad(0,141.5,59,29,'858583',.049,38)
for x in [-26,-18,-12,12,18,26]:pad(x,1.5,.092,39,'a99d89',.055)
for y in [-15,-9,-3,3,9,15]:pad(0,y,59,.086,'aca08d',.056)

pad(0,-140,59,10,road)
pad(0,-202,4300,48,road)
pad(0,-167,4230,26,'749647',.06,4)
pad(0,-231,4350,9,'e6d6b9',.05,2)
for a in [-1,1]:
 pad(a*32.15,-9,5.3,272,"bfb6a5",.08,2)
 pad(a*32,141,5,28,"9d9185",.083,2)
 pad(a*70,186,4,98,"aaa596",.08,2)
 pass
 for y in range(31,148,8):
  if a>0 and abs(y-78)<7:continue
  pad(a*16.35,y,.13,3.58,"dadad1",.114);pad(a*20.82,y,.13,3.58,"dadad1",.114)
 for y in range(-133,-14,12):pad(a*22,y,.18,5,stone,.14)
 

 for y in [-224,-180,-201,-203]:
  if a==1:pad(0,y,4192,.24,'efc479',.094)
 for x in range(-1365,650,13):
  if -649<x<-584:continue
  if not 23<abs(x)<43:
   for y in [7,14]:pad(x,-202+a*y,6,.19,stone,.08)
 for x in range(27,39):pad(a*x,-202,.55,42,stone,.09)


box(0,-76,.09,13.37,103,.62,'668732',4)
for y in [-127.5,-24.5]:cyl(0,y,.126,6.63,.58,'668732',4,52)
group('Buildings')
# Buildings

ivory='f3f2ea'; dark='284752'; pale='c3c8c6'; ledge='dadcd7'
def photo(points,uvs,m):
 for tri in [(0,1,2),(0,2,3)]:
  face([points[i] for i in tri],'ffffff',m)
  for j,k in enumerate(tri):
   u,v=uvs[k];verts[j-3]=(*verts[j-3][:6],u,v,1,m)
def panel(a,b,z0,z1,rect,m=20):
 x,y=a;X,Y=b
 uv=rect
 if type(uv[0])!=tuple:
  l,t,r,d=uv;uv=[(l,t),(r,t),(r,d),(l,d)]
 w,h={20:(5272,1510),21:(1024,682),22:(2048,3072)}[m]
 photo([(x,y,z1),(X,Y,z1),(X,Y,z0),(x,y,z0)],[(i/w,j/h) for i,j in uv],m)
def rib(a,b,z,d,h,c,m=0):
 x,y=a;X,Y=b
 box((x+X)/2,(y+Y)/2,z,hypot(X-x,Y-y)+.093,d,h,c,m,atan2(Y-y,X-x))
def local(x,y,r=0):
 def pt(i,j):return x+i*cos(r)-j*sin(r),y+i*sin(r)+j*cos(r)
 def part(i,j,z,w,d,h,c,m=0):box(*pt(i,j),z,w,d,h,c,m,r)
 return pt,part
def roofkit(x,y,w,d,h,r=0,detail=True):
 pt,B=local(x,y,r)
 B(0,0,h,w+.34,d+.34,.28,'737974',14)
 for a in [-1,1]:
  B(a*w*.5,0,h,.29,d,.94,ledge)
  B(0,a*d*.5,h,w,.28,.94,ledge)
  if detail:
   for i in range(int(w/5)):
    B(i*5-w/2+1,a*(d/2-1.2),h+.27,.18,.18,.37,'fafaf6')
 if not detail:return
 for i in range(int(w/6)):
  B(i*6-w/2,0,h+.29,.075,d-.5,.05,'c2c2b9')
 B(.235*w,0,h+.27,w*.18,d*.31,2.95,pale)
 B(.235*w,0,h+3.23,w*.18+.26,d*.31+.32,.15,'828583')
 for i in range(2+int(w/11)):
  u=-w/2+3+i*2.27
  B(u,1,h+.28,1.91,1.34,1.13,'b9bdb8')
  B(u,1,h+1.42,1.52,.91,.14,'465561')
  B(u,1.671,h+.43,1.62,.08,.76,'707876')
 for j in [-.38,-.5]:B(-w*.21,j,h+.38,w*.48,.09,.15,stone)
def building(x,y,w,d,h,style=0,r=0):
 pt,B=local(x,y,r)
 B(0,0,0,w,d,h,'556570',3)
 stories=round(h/4);dz=h/stories
 brick=style==2
 for j in range(stories):
  B(0,0,j*dz,w+.28,d+.28,1.56 if brick else 1.17,'c97054' if brick else 'e6e3da',15)
  if brick and j in [0,stories-1] or not brick:
   B(0,0,j*dz+1.09,w+.54,d+.54,.15,stone)
 for a in [-1,1]:
  for i in np.linspace(-w/2,w/2,round(w/(2.8 if style==1 else 4.1))+1):
   B(i,a*d*.5,0,.87 if style else .41,.68,h,stone if not brick else 'db825a',15)
  for j in np.linspace(-d/2,d/2,round(d/3.5)+1):B(a*w*.5,j,0,.84,.73,h,trim,15)
  B(a*(w/2-1.23),0,0,2.6,d+.53,h,ivory,15)
  B(a*w*.31,0,0,1.26,d+.71,h+.7,stone,15)
 B(0,0,h-.96,w+.59,d+.59,1.12,stone,15)
 roofkit(x,y,w,d,h,r,abs(x)<230)
group('Sculpture')
# Sculpture
for j in range(7):cyl(0,0,j*.141,12.65-j*.407,.145,'c4bbb2',15,144)
for a in [-1,1]:
 for j in range(72):
  t=(j/72-.5)*1.86;t1=t+1.86/72
  def hedge(b,r):return (a*r*cos(b),r*sin(b))
  if abs(t)<.22:continue
  rib(hedge(t,11.49),hedge(t1,11.49),.45,1.82,.91,'4d6a29',4)
  rib(hedge(t,11.49),hedge(t1,11.49),.15,2.18,.61,'b6ad9e',15)
box(0,0,.97,11.5,4.48,.54,'624d42')
box(0,0,1.51,14.86,5,2.08,'c2bcb2',6)
box(0,0,3.59,10.66,3.93,.38,'b78364',5)
for a in [-1,1]:
 panel((-7.43*a,-2.51*a),(7.43*a,-2.51*a),1.51,3.59,(255,481,761,550),21)
def p(x,z,y=0):return ((x-510)*.03,y,3.57+(480-z)*.03)
# digital sandstone relief
mask=Image.new('L',(410,320))
draw=ImageDraw.Draw(mask)
def shape(points,val=255):draw.polygon([(x-290,z-165) for x,z in points],fill=val)
shape([(331,478),(337,453),(336,427),(331,418),(298,402),(294,386),(300,364),(297,348),(301,326),(369,323),(386,320),(402,323),(426,331),(455,340),(473,349),(494,352),(512,341),(516,320),(525,311),(543,309),(585,314),(596,323),(599,313),(583,305),(567,288),(562,269),(560,248),(565,231),(576,219),(580,204),(581,186),(575,182),(575,176),(580,180),(582,173),(585,180),(589,177),(593,185),(598,210),(601,213),(617,205),(624,209),(629,220),(626,239),(626,246),(663,246),(664,214),(677,211),(693,211),(691,215),(680,217),(684,253),(680,263),(652,278),(641,287),(640,306),(646,322),(651,347),(646,411),(641,426),(638,467),(613,467),(611,445),(606,427),(594,420),(582,414),(561,413),(546,424),(546,452),(552,471),(543,475)])
shape([(603,243),(603,254),(611,251),(611,244)],0)
ma=np.array(mask)>0
dist=np.zeros(ma.shape,dtype='f')
sh=ma.copy()
for _ in range(49):
 dist+=sh
 sh=sh & np.roll(sh,1,0)&np.roll(sh,-1,0)&np.roll(sh,1,1)&np.roll(sh,-1,1)
def blur(v,n):
 for i in range(n):
  v=.2*(v+np.roll(v,1,0)+np.roll(v,-1,0)+np.roll(v,1,1)+np.roll(v,-1,1))
 return v
base=np.asarray(Image.open('data/109.jpg').convert('L'))[165:485,290:700].astype('f')/255
Z,X=np.indices(ma.shape);Z+=165;X+=290
rad=blur(np.sqrt(dist)*.178,6)*np.clip((Z-217)/114,.69,1.42)+.19*blur(base,3)+.09
rad+=.34*np.exp(-((X-586)/14)**2-((Z-228)/46)**2)+.16*np.exp(-((X-615)/11)**2-((Z-225)/17)**2)
# indexed front and reverse relief, connected boundary
ids={}
for a in [-1,1]:
 grid=np.full(ma.shape,-1)
 grid[ma]=np.arange(ma.sum())+len(verts)
 ids[a]=grid
 dy,dx=np.gradient(rad)
 normal=np.stack([-dx/.03,np.full(ma.shape,a),dy/.03],axis=2)
 normal/=np.linalg.norm(normal,axis=2)[:,:,None]
 build=np.stack([(X-510)*.03,a*rad,3.57+(480-Z)*.03,*normal.transpose(2,0,1),X/1024,Z/682,np.ones_like(X),np.full_like(X,21)],axis=2)
 verts.extend(map(tuple,build[ma]))
 A,B,C,D=grid[:-1,:-1],grid[1:,:-1],grid[1:,1:],grid[:-1,1:]
 for tri in [(A,B,C),(A,C,D)]:
  ok=np.minimum.reduce(tri)>=0
  ix=np.stack([q[ok] for q in tri],1)
  faces.extend(map(tuple,ix if a==1 else ix[:,::-1]))
for k,l in [(1,0),(0,1),(-1,0),(0,-1)]:
 edge=ma&~np.roll(ma,k,0) if k else ma&~np.roll(ma,l,1)
 for j,i in zip(*np.where(edge)):
  for u,v in [(j+abs(l),i+abs(k)),(j+abs(l)-k,i+abs(k)-l)]:
   if u>=320 or v>=410 or not ma[u,v]:continue
   A,B,C,D=ids[-1][j,i],ids[1][j,i],ids[1][u,v],ids[-1][u,v]
   faces.extend([(A,B,C),(A,C,D)])
   break
metal='e2ebef'
def pipe(x,z,a,b,r=.19,y=0):tube(p(x,z,y),p(a,b,y),r,metal,1,32)
for seq in [[(420,341),(420,145),(682,145)],[(354,332),(354,311),(356,305),(361,302),(462,302),(470,298),(476,289),(476,279),(470,270),(462,265),(299,265),(292,261),(289,251),(294,163),(298,155),(307,150),(420,149)]]:
 for (x,z),(a,b) in zip(seq,seq[1:]):
  pipe(x,z,a,b,.224)
  ball(*p(a,b),.223,.223,.223,metal,1,12)
for z in [265,302]:
 for x in [439,444,450]:pipe(x,z,x+2,z,.31)
pipe(306,150,346,150,.27)
ball(*p(420,146),1.109,1.109,1.109,metal,1,48)
for i in list(range(4,12))+[13,14,15]:
 t=i*tau/16
 pipe(420,146,420+69*cos(t),146-69*sin(t),.146)
 pipe(420+67*cos(t),146-67*sin(t),420+72*cos(t),146-72*sin(t),.201)
for i in range(7):
 pipe(533+13*i,145,527+16*i,145-66*cos((i-3)*.35),.182)
for i in range(3):
 pipe(635+16*i,145,646+15*i,164+21*i,.167)
pipe(675,206,675,211,.21)
pipe(495,145,630,145,.25)
for i in range(1420):
 t=U(-.92,.92);r=U(9.94,12.13)
 a=pick([-1,1]);z=U(1.25,1.41);col=pick(['59712f','58732f','6b8137','445d23','647931'])
 if abs(t)>.22:ball(a*r*cos(t),r*sin(t),z,.26,.22,.17,col,4,4)
for a in (-1,1):
 cyl(a*6.32,0,3.59,.59,.78,'9b958a',15)
 cyl(a*6.32,0,4.37,.64,.12,'797b79')
 for b in (-1,1):
  box(a*9.45,b*5.7,1,.55,.47,.69,'787568')
  box(a*9.45,b*5.7,1.69,.61,.49,.14,'f9e6c8')

group('library north')
# library north
# Plaza is clipped against the road union in roadmesh.py
libV=len(verts)
box(-19,331,0,60,31,43,glass,3)
box(28,331,0,41,32,62,glass,3)
box(31,314,0,21,3,63,stone,15)
def libpanel(a,b,z0,z1,l,t,r,d):
 panel(a,b,z0,z1,(l*2,190+t*2,r*2,190+d*2),22)
for i in range(7):
 x=-49+i*8.5
 for j in range(10):
  y=279+(j%5)*35.9
  libpanel((x,315.38),(x+8.5,315.38),4+j*3.9,7.9+j*3.9,128,y,197,y+35)
 box(x,315.1,3,.61,1,40,trim)
for j in range(11):box(-19,315.03,3.72+j*3.9,60,.82,.34,ledge)
for x in [10.55,15.5,20.5,41.9,47.4]:
 for j in range(16):
  libpanel((x-2.39,314.89),(min(48.49,x+2.39),314.89),j*3.88,(j+1)*3.88,585,125,658,161)
  box(x,314.71,j*3.88,4.86,.54,.15,trim)
for j in range(12):
 box(33,312.3,4+j*3.81,13,.5,1.5,glass,3)
 for x in range(27,40,2):box(x,311.98,4+j*3.81,.08,.13,1.48,pale)
libpanel((26.6,312.39),(39.7,312.39),49,61.6,741,94,854,186)
# Pier with a transverse circular opening above the reading wing.
for k in range(96):
 def corner(j,r,side):
  t=j*tau/96
  R=r or min(15.5/max(.00001,abs(cos(t))),10/max(.00001,abs(sin(t))))
  return (-48+side*2,331+R*cos(t),53+R*sin(t))
 for a in (-1,1):
  q=[corner(k,6.9,a),corner(k,0,a),corner(k+1,0,a),corner(k+1,6.9,a)]
  face(q if a>0 else q[::-1],stone,15)
 for r in (0,6.9):
  q=[corner(k,r,-1),corner(k+1,r,-1),corner(k+1,r,1),corner(k,r,1)]
  face(q if not r else q[::-1],stone,15)
cyl(0,332,43,12,20,glass,3,60)
for j in range(11):cyl(0,332,43+2*j,12.25,.24,stone,0,60)
for x in [-36,-14]:
 for k in range(64):
  a=k*tau/64;b=(k+1)*tau/64
  def edge(t,r,z=63):return (x+r*cos(t),331+r*sin(t),z)
  def outer(t):return edge(t,min(11/max(1e-6,abs(cos(t))),16/max(.00001,abs(sin(t)))))
  face([edge(a,9.5),outer(a),outer(b),edge(b,9.5)],stone)
  face([edge(a,9.5),edge(b,9.5),edge(b,9.5,61),edge(a,9.5,61)],trim,15)
box(-1,315,61,100,1,3,stone,15)
box(-1,347,61,100,1,3,stone)
box(-4,331,62,20,32,1.6,stone)
box(29,331,63,47,36,.54,'757c7e')
box(30,334,63.54,16,16,5,trim,15)
# Revised portico in academic.py
verts[libV:]=[(x,y+78,*a) for x,y,*a in verts[libV:]]
building(-58,361,25,112,26)
group('基础实验楼群 D 区')
building(98,426,89,27,27)
group('West residences')
# West residences 18 and 19
def residence(x,y,n,grad=False):
 h=23.8 if not grad else 26.4
 floors=7 if not grad else 8
 dz=h/floors; w=n*3.8
 terra='ce6945' if not grad else 'd2d5ce'
 box(x,y,0,w,16,h,'edeae0',15)
 for a in [-1,1]:
  for j in range(floors):
   z=j*dz
   box(x,y+a*8.12,z,w,.57,.36,trim)
   for i in range(n):
    X=x+(i-(n-1)/2)*3.8
    box(X,y+a*8.04,z+.45,2.77,.25,2.34,'416070',3)
    box(X-.32,y+a*8.21,z+.45,.109,.13,2.38,ivory)
    box(X,y+a*8.21,z+2.27,2.77,.13,.07,pale)
    if not grad:
     box(X,y+a*8.85,z+.19,3.8,1.84,.22,'e2ded2')
     box(X,y+a*9.66,z+.41,3.66,.078,.87,'628684',27)
     box(X,y+a*9.66,z+1.29,3.68,.087,.077,dark)
     if (i+j)%4==1:box(X+.49,y+a*9.74,z+.58,.79,.04,1.1,pick(['dfd9cf','698b99','9b5c4d']))
   if 1<j<6 and not grad:box(x,y+9.85*a,z,w+.5,.55,.51,terra)
   box(x+a*w/2,y,z+1,.36,2,1.94,glass,3)
   box(x+a*(w/2+.195),y,z+1,.07,.08,1.96,trim)
  for i in range(n+1):
   X=x+(i-n/2)*3.8
   box(X,y+8.73*a,0,.46,1.61,h,ivory)
   if not grad:box(X,y+9.78*a,dz*2,.56,.73,dz*4,terra)
  if not grad:
   box(x,y+a*9.7,dz*6,w+.5,.68,.87,terra)
   for b in [-1,1]:
    box(x+b*(w/2+.22),y+a*9.08,.04,.82,2.03,dz*6+.81,terra)
    box(x+b*(w/2+.21),y+a*5.56,dz*6,.78,6.49,.8,terra)
   box(x,y+a*9.72,h-1.14,w,1.27,.27,'42958f',27)
  for b in [-1,1]:
   X=x+b*(w/2-14.9)
   box(X,y+a*9.04,0,6.28,4.45,h+2.93,ivory,15)
   box(X,y+a*11.31,.51,3.75,.47,h+2.52,glass,3)
   for j in range(floors+1):box(X,y+a*11.58,j*dz+.51,3.88,.13,.11,pale)
   box(X,y+a*11.61,.53,.092,.11,h+2.5,roof)
   box(X,y+a*9.04,h+2.93,6.57,4.76,.27,trim)
 roofkit(x,y,w,16,h)

group('Yifu')
# Yifu and clock
box(-66,-22,.01,6.93,6,34.91,'e2e2de',15)
group('Laboratory sign')
# Laboratory sign, unscaled bilingual artwork from the official SKLDOG header.
def labBoard():
 # wall faces east. -Y is the approach from the south gate.
 sy=-109;mid=26.12;W=34.35;H=W*698/3836
 # survey() expands negative y below. Cancel that factor on the rigid sign assembly.
 P0,B0=local(-55.68,sy,pi/2)
 def P(u,d):return P0(u/1.24,d)
 def B(u,d,z,w,depth,h,*args):B0(u/1.24,d,z,w/1.24,depth,h,*args)
 for u in np.linspace(-16.54,16.54,9):
  B(u,.43,22.36,.164,.27,6.79,'5a6469',27)
  tube((*P(u,2.43),24.54),(*P(u,.43),28.98),.069,'7a8588',27,7)
  B(u,2.43,24.46,.47,.62,.13,'727a80',27)
 for h in (-2.8,-.57,2.72):B(0,.48,mid+h,35.4,.22,.12,'8d9c9c',27)
 B(0,.06,mid-H/2-.32,W+.98,.44,H+.64,'29455d',27)
 for side in [-1,1]:
  B(0,-.17,mid+side*(H/2+.283)-.047,W+1.12,.19,.094,'b0bab8',27)
  B(side*(W/2+.455),-.17,mid-H/2-.32,.102,.191,H+.64,'a1aead',27)
 for u in np.linspace(-16.45,16.45,7):
  B(u,-.34,mid-H/2-.35,.83,.43,.072,'607780',27)
  B(u,-.47,mid-H/2-.273,.63,.112,.033,'dddccf',27)
 photo([(*P(q*W/2,-.182),mid+t*H/2)for q,t in [(-1,1),(1,1),(1,-1),(-1,-1)]],[(0,0),(1,0),(1,1),(0,1)],32)
labBoard()
box(-66,-22,0,7,6.1,40,stone,15)
box(-66,-22,39.9,6.45,5.61,.46,'6e7776')
for i in range(4):
 pt,B=local(-66,-22,i*pi/2)
 dy=3.05 if i%2==0 else 3.5
 B(0,dy,35.28,6.16,.19,4.82,ivory)
 B(0,dy+.09,35.9,4.32,.21,3.64,'536166')
 panel(pt(2.1,dy+.23),pt(-2.1,dy+.23),35.92,39.52,[(4112,782),(4157,786),(4156,820),(4111,817)])
 for j in range(12):
  a=j*pi/6
  B(1.64*cos(a),dy+.26,37.62+1.42*sin(a),.14,.13,.19,stone)
 for a in [pi*.5,pi*.13]:
  tube((*pt(0,dy+.36),37.68),(*pt(1.31*cos(a),dy+.36),37.68+1.29*sin(a)),.067,'ffffef',0,8)

group('south teaching')
# south teaching
def stair(x,y,w,d,h):
 box(x,y,0,w,d,h,'3d6570',3)
 for k in range(round(h/2)):
  box(x,y,2*k,w+.18,d+.18,.115,pale)
 for a in [-1,1]:
  for i in np.linspace(-w*.5,w*.5,round(w/1.3)+1):box(x+i,y+a*d*.5,0,.082,.16,h,roof)
  for i in np.linspace(-d*.5,d*.5,round(d/1.3)+1):box(x+a*w*.5,y+i,0,.16,.082,h,roof)
 for k in range(round(h/4)):
  for i in range(2):
   for j in range(9):
    box(x+(i-.5)*w*.38,y+(j-4)*d/11*(1-i*2),k*4+2*i+j*.23,w*.36,d/10,.19,'d3d5ce')
 roofkit(x,y,w,d,h,0,False)
def academic(x,y,w,d,h):
 box(x,y,0,w,d,h,'345461',3)
 box(x,y,h-2.12,w+.8,d+.8,2.12,ivory,15)
 for a in [-1,1]:
  box(x+a*(w/2-1),y,0,2.4,d+.7,h,stone,15)
  box(x,y+a*(d/2-1),0,w+.6,2.28,h-5.3,ivory,15)
  for j in range(round((h-6)/4)):
   z=j*4
   for i in range(round((w-6)/6)):
    X=x-w/2+3+i*6
    for k in [-1,1]:
     box(X+3+1.38*k,y+a*(d/2+.15),z+.96,2.46,.27,2.44,'395463',3)
    box(X+3,y+a*(d/2+.22),z+.74,5.5,.43,.19,'9da5a6')
  for i in [-1,1]:box(x+i*w*.446,y+a*d*.5,0,1.41,1.02,h-4.71,stone,15)
  box(x,y+a*d*.5,h-5.4,w*.9,1,.66,stone)
  box(x+a*w/2,y,h-5.43,.96,d,5.43,stone,15)
  for i in range(int(d/2.19)):
   box(x+a*(w/2+.48),y-d/2+1.7+i*2.13,h-4.22, .22,1.28,2.81,'435665',3)
 roofkit(x,y,w,d,h)
academic(95,54,88,23,26)
academic(95,104,88,25,26)
for x in [54,136]:
 box(x,79,0,16,49,24,glass,3)
 for j in range(6):box(x,79,j*4,16.48,49,.43,pale)
 for a in [-1,1]:
  box(x+a*8,79,18.3,1.2,49,5.72,stone,15)
  for j in range(19):box(x+a*8.63,57+j*2.4,19.72,.14,1.41,2.89,glass,3)
 roofkit(x,79,16,49,24)
for j in range(3):
 y=56.5+j*14.34
 panel((45.83,y+14.34),(45.83,y),10.22,18.24,[(1728,1269),(1969,1195),(1969,1299),(1728,1385)])
# South Teaching Building, recessed glazing and two-storey west projection
for y in np.linspace(56.5,99.5,35):box(45.72,y,10.27,.16,.097,7.96,'647377',27)
for z in [10.63,12.97,14.12,14.46,17.12,18.17]:box(45.72,78,z,.16,43.1,.097,'748084',27)
for y in [55.78,99.4]:
 box(46.4,y,0,3,2.55,24.8,'e5e0d5',15)
for y in [49.12]:
 box(50.34,y,0,1.37,13.23,25.86,'cfcabd',15)
 box(49.54,y+.85,.82,.43,6.45,23.44,'4b6769',3)
 for i in range(7):box(49.29,y-2.36+i*1.07,.82,.127,.058,23.44,'6b726e',27)
 for z in np.linspace(.82,24.26,17):box(49.29,y+.85,z,.127,6.44,.067,'6b726e',27)
# Raised vertical lettering at southwest corner
font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',54)
for j,ch in enumerate('南教楼'):
 im=Image.new('L',(64,64))
 ImageDraw.Draw(im).text((32,32),ch,font=font,anchor='mm',fill=255)
 for k,row in enumerate(np.asarray(im)):
  edges=np.where(np.diff(np.r_[False,row>119,False].astype(int)))[0]
  for l,r in zip(edges[::2],edges[1::2]):
   box(49.56,44.77+(32-(l+r)/2)*.034,23.72-k*.034-2.43*j,.14,(r-l)*.034,.0345,'6d7059',27)
box(42.65,78,0,7.3,43.7,10.31,'405960',3)
box(42,78,4.59,10.66,44.8,1.22,'d9d5ca',15)
box(41.82,78,9.62,11.1,44.8,1.49,'e9e5da',15)
for a in [-1,1]:
 box(41.82,78+a*21.58,0,11.1,1.64,10.53,'e3ddd2',15)
box(37.71,78,5.73,1.57,42.16,3.98,'5b757a',3)
for j in range(15):
 y=57.49+j*2.93
 box(36.91,y,5.68,.84,.49,4.1,'d8d5cb',15)
 if abs(y-78)>5.6:box(38.86,y,.15,.33,.3,4.47,'c8c6bc',15)
 for a in [-1,1]:
  box(36.91,y+a*.74,5.77,.15,.082,3.86,'728284',27)
  if abs(y-78)>5.6:box(38.91,y+a*.74,.2,.15,.069,4.34,'7d8784',27)
 if not j%2 and abs(y-78)>5.6:box(37.14,y,0,.64,.68,4.74,'e4dfd2',15)
for z in [6.19,8.42,9.34]:box(36.9,78,z,.15,41.1,.086,'76827f',27)
box(37.24,78,5.66,1.95,41.56,.18,ledge)
box(36.74,78,.07,4.4,43.2,.3,'b5b3aa',15)
roofkit(41.58,78,9.67,43.9,11.08,0,False)
for x in [63,86,113,136]:
 for y in [42.2,116.8]:
  box(x,y,0,6.6,1.32,22.8,'61797a',3)
  for xx in range(-3,4):box(x+xx,y+(-.72 if y<80 else .72),0,.085,.13,22.74,roof,27)
  for z in range(1,23,2):box(x,y,z,6.66,1.53,.11,roof)
  box(x,y,22.79,6.84,1.63,.37,stone)

stair(48,104,7.4,9.3,26.85)
stair(95,116,7,5.6,24.5)
stair(139,103,6,8,26)
group('Graduate residences')
group('Humanities courtyard')
# Humanities courtyard
for y in [-64,-124]:
 box(100,y,0,100,20,22,glass,3)
 for a in [-1,1]:
  for j in range(5):
   z=j*4.18
   box(100,y+a*10,z,100,.71,1.47,ivory,15)
   box(100,y+a*10,z+1.43,100,1.2,.27,trim)
   for i in range(16):
    X=53+i*6
    box(X,y+a*10,z,.68,1,4.22,ivory,15)
    if a==1:
     panel((X+5.62,y+10.411),(X+.36,y+10.411),z+1.7,z+4.03,[(2556,855),(2606,858),(2606,878),(2556,875)])
    box(X+3,y+a*10.48,z+2.42,5.42,.105,.08,'d9d9dc')
  box(100+a*48,y,0,4.4,21,22,stone,15)
 box(100,y,20.55,100.7,21.39,1.54,stone,15)
 roofkit(100,y,100,20,22)
 stair(117,y+7,5.53,10,23.55)
group('Arts and Sciences west entrance')
# Arts and Sciences west entrance
# Coordinates in this block are before transformation to the campus map.
base='d7d3c8'; steps='a5a399'; edge='d0cdc3'
box(55,-94,0,14,43,21,stone,15)
for i in range(13):
 for j in range(5):box(47.89,-112+i*3,j*3.91+1.17,.26,1.57,2.2,dark,3)
roofkit(55,-94,14,43,21)
box(49.8,-94,0,4.8,79.6,23.4,'a69884',15)
box(46.22,-94,0,2.84,75,21.25,'c8c4b9',15)
for i in range(33):
 y=-130.6+i*2.25
 if i>3 and i<30:
  for j in range(4):
   box(44.77,y,1.02+j*4.38,.24,1.18,2.86,glass,3)
   box(44.62,y,1.02+j*4.38,.06,.055,2.88,trim)
   box(44.63,y,3.14+j*4.38,.06,1.18,.09,roof)
 box(47.34,y,21.64,.19,1.34,.72,dark,3)
roofkit(49.8,-94,4.8,79.6,23.4,0,False)
# Outer colonnade, slate soffit and skylights
box(40.5,-94,17.46,8.74,57.8,2.32,stone,15)
box(40.59,-94,17.31,8.5,56.6,.16,'7d806e')
box(40.5,-94,19.8,8.64,57.8,.13,'7e8380',14)
for y in np.linspace(-122.15,-65.85,7):
 box(38.17,y,.18,4.05,1.22,17.4,'e8e7df',15)
 box(38.17,y,.17,4.18,1.38,.56,base,15)
for j in range(28):
 y=-121+j*2
 box(42.3,y,16.72,5.19,.34,.72,ivory,15)
 box(42.26,y+.95,17.18,4.72,1.54,.06,'b0c8c9',27)
for y in [-131.45,-56.55]:box(46.3,y,0,3.48,1.08,21.33,ivory,15)
pad(39.55,-94,19.8,79,'d5cbbb',.136,28)
box(40.97,-94,.14,9.12,59,.58,'c3bdb3',15)
for side in [-1,1]:
 for j in range(4):
  box(39.98,-94+side*(30.76-j*.33),.128,9.82,.355,.151*(j+1),steps,15)
# Lower and upper flights, landing and clear side panels
def incline(x0,z0,x1,z1,y,d,c,m=0):
 v=[(x0,y-d/2,z0),(x1,y-d/2,z1),(x1,y+d/2,z1),(x0,y+d/2,z0)]
 face(v,c,m)
 for a in [-1,1]:
  Y=y+a*d/2
  face([(x0,Y,z0),(x1,Y,z1),(x1,Y,z1-.53),(x0,Y,z0-.53)],c,m)
def stairs(y):
 width=7.97
 for j in range(4):
  box(35.89+.32*j,y-6.15,.143,.328,3.56,.148*(j+1),steps,15)
 for x,z,n in [(31.97,.15,16),(38.86,2.79,16)]:
  for i in range(n):
   X=x+.328*i
   Z=z+.165*i
   box(X+.164,y,Z-.296,.335,width,.461,'88857d',15)
   box(X+.157,y,Z+.137,.348,width+.025,.042,'cbc6b8',15)
   box(X+.023,y,Z+.179,.013,width-.12,.006,'68645f')
  incline(x,z-.238,x+.328*n,z+.165*n-.238,y,width,'8b8b84')
 for X,w,Z in [(38.05,1.65,2.79),(44.53,.9,5.43)]:
  box(X,y,Z-.45,w,width,.45,edge,15)
 for a in [-1,1]:
  Y=y+a*width*.5
  for x1,z1,x2,z2 in [(31.94,.179,37.22,2.81),(37.22,2.81,38.86,2.81),(38.86,2.81,44.1,5.45),(44.1,5.45,44.85,5.45)]:
   incline(x1,z1+.13,x2,z2+.13,Y,.258,stone,15)
   tube((x1,Y,z1+.981),(x2,Y,z2+.981),.053,'a9bbc0',27,10)
   face([(x1,Y,z1+.13),(x2,Y,z2+.13),(x2,Y,z2+.943),(x1,Y,z1+.943)],'68aaaa',26)
   for t in np.linspace(0,1,1+ceil((x2-x1)/1.18)):
    X=x1+(x2-x1)*t;Z=z1+(z2-z1)*t
    cyl(X,Y,Z+.09,.031,.89,'8e9ca3',27,8)
  box(34.36,Y+a*.91,.14,4.66,1.65,.31,trim,15)
  for k in range(32):
   ball(U(32.34,36.2),Y+a*U(.43,1.52),U(.47,1.18),.36,.36,.445,pick(['789335','5d8435','699344','466f26']),4,8,.14)
 box(44.62,y,5.43,.35,7.41,5.76,'214553',3)
 for j in range(7):box(44.36,y-3.6+j*1.2,5.44,.13,.073,5.67,'69747a',27)
 for z in [5.52,8.34,11.06]:box(44.38,y,z,.14,7.4,.086,steelGrey,27)
 for j in [-1,1]:box(44.21,y+.17*j,6.17,.072,.047,1.09,silverGrey,27)
steelGrey='6d838b';silverGrey='d1d2ce'
stairs(-117.39)
# Tile panel with the vertical name from the university photograph
box(44.62,-127.11,0,1.84,9.77,21.46,'d6d1c6',15)
def walluv():
 for i in range(12):
  for j in range(10):
   pts=[];uv=[]
   for a,b in [(0,0),(1,0),(1,1),(0,1)]:
    u=(i+a)/12;v=(j+b)/10
    pts.append((43.686,-122.32-9.58*u,21.41-21.21*v))
    uv.append(((927+215*u+(1+47*u)*v)/2000,(480+87-55*u+v*(427+104*u))/1333.33))
   photo(pts,uv,31)
walluv()
for j in range(58):
 ball(U(41.9,43.54),U(-131.3,-124.3),U(.45,1.54),.73,.46,.68,pick(['536230','455a22','627c32']),4,8,.15)
for j in range(5):
 for i in range(5):
  box(35.55+.35*j,-124.04-.33*i,.15,.36,.345,.117*(min(i,j)+1),steps,15)
# Bikes under portico 
def bike(X,Y,hue):
 for j in [-1,1]:
  x=X+j*.548
  for i in range(16):
   a=i*pi/8;b=(i+1)*pi/8
   tube((x+.312*cos(a),Y,.996+.312*sin(a)),(x+.312*cos(b),Y,.996+.312*sin(b)),.02,'293436',0,5)
 for (x,z),(u,v) in [((-.55,1),(-.15,1.5)),((-.55,1),(0,1.01)),((0,1.01),(-.15,1.5)),((0,1.01),(.35,1.41)),((.35,1.41),(-.15,1.5)),((.55,.996),(.31,1.65))]:
  tube((X+x,Y,z),(X+u,Y,v),.024,hue,0,5)
 box(X-.15,Y,1.51,.25,.11,.073,dark)
 box(X+.31,Y,1.67,.073,.45,.037,roof)
for i in range(10):bike(37.4,-110+i*.69,pick(['356880','cba357','973932','494949']))
for i in range(3):
 box(44.67,-97.1+i*5,1,.48,3.69,3.06,glass,3)
 for j in [-1,0,1]:box(44.37,-97.1+i*5+j*1.66,1,.12,.102,3.08,roof)


group('Engineering tower')
# Engineering tower
e0=len(verts)
x=182;y=-105;w=56;d=28;h=80
box(x,y,0,w-.29,d-.86,h,'285166',3)
for a in [-1,1]:
 for i in range(27):
  X=x+28-i*56/26
  bottom=63.4 if 7<i<10 else 0
  box(X,y+a*13.82,bottom,.857,.95,h-bottom,ivory,15)
 for j in range(1,13):
  box(x+a*27.86,y-14+j*28/13,0,.79,.88,h,ivory,15)
 for j in range(11):
  z=j*7.93
  if j<8:
   box(x+20.47,y+a*14,z,15.6,1.85,.92,ivory,15)
   box(x-10.79,y+a*14,z,34.5,1.85,.92,ivory,15)
  else:box(x,y+a*14,z,56.65,1.85,.92,ivory,15)
  box(x+a*27.99,y,z,1.8,28.97,.92,ivory,15)
 box(x+12.93,y+a*14,0,.97,2,64,stone)
 box(x+6.38,y+a*14,0,.97,2,64,stone)
 for j in range(2):
  panel((194.48,y+a*13.92),(188.87,y+a*13.92),j*31.69,(j+1)*31.69,(2076,377,2115,621))
 for i in range(26):
  X=x+28-i*56/26
  if 7<=i<10:continue
  panel((X-.397,y+a*14.063),(X-1.75,y+a*14.063),1.03,79.58,(2158,243,2166,751))
roofkit(182,-105,56,28,80)
for a in [-1,1]:box(182+27*a,-105,80,.12,.12,2.54,roof)

verts[e0:]=[(x+39,y-14,*a) for x,y,*a in verts[e0:]]
group('gate and')
# gate and roadside details
for a in [-1,1]:

 for y in range(-132,127,22):
  if a<0 and y in (-110,-44):continue
  x=a*29
  box(x,y,0,.17,.17,7,roof)
  box(x-a*.82,y,6.87,2,.5,.21,stone)
 for y in [176,200,224]:
  box(a*13,y,.2,.11,.11,5.8,roof)
  box(a*12.4,y,3,1.12,.05,2.7,'c04737')
 for y in []:
  for h in [0,.14,.28]:box(a*6,y,.9+h,.74,1,.5,'718836')
for l,r in [(-510,-38),(-26,26),(38,510)]:
 n=ceil((r-l)/5.5)
 for j in range(n+1):
  X=l+(r-l)*j/n
  box(X,-236,0,.16,.16,1.4,stone)
  if j<n:box(X+(r-l)*.5/n,-236,1.22,(r-l)/n,.18,.1,stone)
for ax in (-32,32):
 pad(ax,-231,10,9,'d7cebe',.116,28)
 pad(ax,-177,10,14,'bfb09a',.129,28)
 for i in range(10):pad(ax,-226.1+i*.92,7.7,.46,stone,.148)

nv,nf=len(verts),len(faces)
for i in range(42):
 x=pick([-1,1])*U(4,11);y=U(144,232)
 box(x,y,.87,.43,.3,.66,pick(['b83a33','f8f8ee','345372']))
 ball(x,y,1.66,.16,.15,.21,'573e28',0,6)
 for a in [-1,1]:tube((x+a*.12,y,.95),(x+a*.112,y+a*.14,.13),.091,'283241',0,5)
del verts[nv:];del faces[nf:]
# paved approaches and street furniture
for x in [-1,1]:
 for y in range(-145,126,14):
  if abs(y)<16:continue
  if x<0 and abs(y+120)<9 or x>0 and abs(y+60)<10:continue
  box(x*29.6,y,.09,.29,13.22,.18,'bdbbb4')
 for y in [175,197,219]:
  box(x*14.1,y,.17,.5,2.3,.43,'826349')
  box(x*14.1,y,.6,.69,2.43,.11,'b28052')
 for y in []:
  for i in range(2): 
   box(x*(5.1+i),y,.14,.18,.18,5.36,roof)
   box(x*(5.1+i),y,5.5,.58,.42,.19,stone)
 for i in range(7):
  y=-33-i*14
  box(x*7.46,y,.08,.28,13.98,.26,stone)
  box(x*8.2,y,.28,1.3,13.96,.56,'58812c',4)




# entrance portico, rainwater heads, perforated roof fencing
for y in [54,104]:
 for i in range(2):
  Y=y+(-1 if i==0 else 1)*11.9
  for k in range(8):box(55+11*k,Y,0,.114,.16,25,roof)

# park paths
for i in range(12):pad(-85-i*1.92,-15-i*1.1,4,4.1,walk,.19,2)
pad(-116,-6,6.9,58,walk,.15,2)


group('coastal promenade')
# coastal promenade
for j in range(85):
 x=j*14-595
 if abs(x)>46:
  box(x,-231,.1,11,4,.5,'739743')
  box(x,-231,0,.18,.18,8,roof)
  box(x,-230,8,.47,2.4,.19,stone)
for j in range(20):
 x=U(-90,-37);y=U(-130,-56)
 # retired placeholder hedges, preserve the seed for other campus areas
for a in [-1,1]:
 for i in range(17):
  x=a*(34+i*8)
  if a<0 and x> -91:continue
  pad(x,-16,6,13,walk,.12,2)
  pad(x,-17,5,10,lawn,.135,4)
 
for y in range(-120,-51,6):
 pad(-72,y,9,6,walk,.13,2)

group('moving traffic')
# moving traffic
for a in [-1,1]:
 for j in range(22):
  x=j*38-425+U(-12,12);y=-202+a*pick([4,11,18])
  paint=pick(['f7f3ea','f1efed','426078','3c4a5c','bc5845'])
  if 23<abs(x)<41:continue
  box(x,y,.33,4.5,1.9,.83,paint,12+a)
  box(x,y,1.17,2.7,1.76,.65,'335065',12+a)
  box(x,y,1.78,2.37,1.8,.15,paint,12+a)
  for u in [-1,1]:
   for v in [-1,1]:
    box(x+1.47*u,y+.88*v,.11,.74,.26,.62,'242a30',12+a)
group('skyline')
# skyline
for j in range(88):
 t=U(-.31,3.61);r=U(1660,2020)
 x=r*cos(t);y=r*sin(t)
 if y< -160:continue
 h=U(29,76);w=U(19,38)
 box(x,y,0,w,24,h,pick(['90aabb','c8c5b9','8ba2ac']),8)
 box(x,y,h,w*.8,20,3,trim)
group('Qingdao hills')
# Qingdao hills
r0=random.getstate()
for layer in range(3):
 prev=None
 for j in range(311):
  a=-.205+j*.0116;r=1790+layer*390+62*sin(8*a)
  h=(59+layer*44+27*sin(7*a+layer)+11*cos(19*a)+5*sin(67*a)+U(-3,3))*min(1,(j/25)**1.4,((310-j)/36)**1.45)-1
  points=[(radius*cos(a),radius*sin(a),z) for radius,z in [(r-188,-1),(r-95,h*.48),(r,h),(r+38,h*.93),(r+140,0)]]
  if prev:
   for i in range(4):face([prev[i],prev[i+1],points[i+1],points[i]],['678074','587778','627479'][layer],35)
  prev=points
for j in range(120):
 a=U(-.175,3.3);r=U(1400,1740)
 x=r*cos(a);y=r*sin(a);h=U(32,83)
 box(x,y,0,U(25,54),26,h,pick(['d0c4b1','c7c6c0','a3b7be']),8)
 box(x,y,h,16,14,3,trim)
random.setstate(r0)
group('Tangdao Bay')
# Tangdao Bay
def strip(pts,colors):
 for a,b in zip(pts,pts[1:]):
  for j,(c,m) in enumerate(colors):
   face([a[j],b[j],b[j+1],a[j+1]],c,m)
def bank(x):
 return -1400+85*sin(x*.006)+59*cos(.003*x)+17*sin(.022*x)+4*sin(.053*x)+max(0,x-930)*.62
def dune(x):
 return 9+2.1*sin(x*.017)+2.1*cos(.031*x)+19*exp(-((x+551)/275)**2)
def grove(x,y,z,r,blue=False):
 col=pick(['345443','2e563c','446a37','475f39','405b36','597340'] if not blue else ['18443c','284f39','1f473a','355840'])
 ball(x,y,z,r,r*.94,r*U(.68,1.14),col,34,6,.22)
pts=[]
for x in range(-2000,2600,8):
 y=bank(x);h=dune(x)
 w=3+19*exp(-((x-335)/192)**2)
 pts.append([(x,y+6,-2),(x,y,.24),(x,y-w,1.39),(x,y-w-29,h*.76),(x,y-112,h),(x,y-268,h*.92),(x,y-360,-2)])
strip(pts,[('9f9983',0),('e7d5b6',0),('43613b',34),('506f3b',34),('4e663e',34),('44673e',34)])
for j in range(2800):
 x=U(-1400,2210);o=U(21,215)
 grove(x,bank(x)-o,dune(x)*min(.96,o/88),U(5,14))
group('Island and light')
# Island and light
pts=[]
for j in range(181):
 a=j*tau/180
 radius=1+.042*sin(6*a)+.054*cos(5*a)+.019*cos(14*a)
 pts.append([(-311+254*radius*s*cos(a),-819+109*s*radius*sin(a),z) for s,z in [(1.02,-1.52),(1,.38),(.973,.78),(.92,5.4),(.72,11.4),(.46,16.1),(0,19)]])
strip(pts,[('847f68',0),('d9cab2',0)]+[('244937',34)]*4)
for j in range(540):
 a=U(0,tau);s=sqrt(U(0,.919))
 r=s*(1+.042*sin(6*a)+.054*cos(5*a)+.019*cos(14*a))
 grove(-311+254*r*cos(a),-819+109*r*sin(a),20-17*s*s,U(4,10),True)
cyl(-127,-745,0,1.4,5,stone,N=10)
group('Distant architecture')
# Distant architecture
for j in range(4):
 x=328+65*j;y=bank(418)-178-abs(1.5-j)*16;h=34+(j%3)*2
 box(x,y,7,64,33,h-7,'64929b',3)
 for k in range(7):box(x,y+16.6,11+k*3.82,64,1.52,.73,'edeee3')
 for k in range(9):box(x-32+k*8,y+16.5,8,1.4,1.6,h-8,ivory)
 box(x+28,y,7,11,36,h-6,stone)
 box(x,y,h,65,35,1.34,stone)
 box(x-16,y,h,13,16,2.51,trim)
for j in range(48):
 x=pick([U(822,1300),U(-1070,-470)])
 y=bank(x)-U(126,202)
 box(x,y,6,U(25,45),21,U(9,17),pick(['d8d4c7','c9c2b6','cbc8ad']),8)
for j in range(28):
 x=U(1410,2110);y=bank(x)-U(51,232);h=pick([63,84,101,114])+U(-4,4)
 w=U(25,38)
 box(x,y,4,w,28,h,pick(['d1bead','d4cfbc','b5b5ab']),8)
 for a in [-1,1]:box(x+w*a/2,y,4,3.7,23,h+1,'c9bba9')
 box(x,y,h+4,.78*w,22,4,'b8b3a5')
pad(0,-18000,90000,36400,'56acd2',-1,9)
group('Coastal park')
# Coastal park
def beach(x):return -304-18*cos(x*.025)-5*sin(.057*x)-2.6*cos(.133*x)
pts=[]
for x in range(-2470,2472,2):
 y=beach(x)
 pts.append([(x,y-2,-1.28),(x,y,.38),(x,y+7,.4),(x,y+9,.48),(x,-267+4*sin(x*.057),.73),(x,-265+4*sin(x*.057),.74),(x,-235,.035)])
strip(pts,[('9b998d',0),('e0d9cb',2),('bc7f62',2),('92a754',4),('d5c2a6',0),('80a54b',4)])
for x in [-164,144,322]:
 y=beach(x)
 box(x,y-9,-.86,6,19,1.34,'a97859')
 box(x,y-18,-.89,20,5,1.38,'a57557')
for x,y,sz in [(210,-591,.93),(241,-636,.72),(675,-504,1),(-34,-556,.48),(154,-339,.48),(160,-342,.52),(166,-344,.46)]:
 def hull(a,b,c):return (x+a*sz,y+b*sz,-1+c*sz)
 for side in [-1,1]:
  face([hull(-6,side,0),hull(4,side,0),hull(8,0,1.74),hull(-6,side*2,1.22)],'f5f3e9')
 box(x,y,-1+sz,7*sz,3*sz,1.1*sz,ivory)
 box(x,y,-1+2.1*sz,4*sz,2.35*sz,.7*sz,glass)
 if sz>.68:
  tube(hull(.53,0,1),hull(.53,0,17),.083,stone,N=5)
  face([hull(-5.8,0,3),hull(.3,0,3.5),hull(.3,0,17)],'fffbee')
  face([hull(1,0,3),hull(6,0,2.3),hull(1,0,14)],'fbdb9a')


trees=[]
def tree(x,y,h=9,z=0):
 trees.append((x,y,z,h,U(.82,1.05),U(.84,1.04),U(.83,1.13),U(0,tau)))
for a in [-1,1]:
 for y in range(-136,283,7):
  if -19<y<19:continue
  tree(a*31+U(-1,1),y+U(-.73,.73),U(6.3,12.3))
  if y>16:tree(a*17,y,U(6,9))
  elif -127<y<-45:tree(a*4,y,U(5,8))
 for y in range(18,253,5):
  for x in [39,46,69,79,85]:
   if a<0 and y>220 and x in (46,69):continue
   if a>0 and 42<y<117:continue
   tree(a*x+U(-2,2),y,U(8,14))
 for x in range(34,455,5):
  for y in [-173,-163,-151,-36,14,180,243]:
   if a<0 and -54<y<0 and x<112:continue
   tree(x*a+U(-2,2),y+U(-4,4),U(6,13))
 for i in range(265):
  x=U(36,157)*a;y=U(-39,38)
  if abs(y)<11 or (a<0 and y<0 and x>-125):continue
  tree(x,y,U(5,10))
 for i in range(620):
  tree(a*U(360,670),U(-186,545),U(7,19))
 for i in range(210):
  tree(a*U(42,386),U(368,558),U(7,16))
for i in range(145):
 x=U(-89,-36);y=U(-130,-55)
 if abs(x+72)>5:tree(x,y,U(4,9))
for j in range(215):
 x=U(-710,710);tree(x,U(-258,-238),U(4,9),.38)
for x in range(-624,624,7):
 y=beach(x)
 if abs(x)>44 and abs(x%144-75)>19:tree(x,y+U(11,16),U(4,7),.45)
for i in range(95):
 x=U(-124,-92);y=U(-98,-73)
 if not(-104<x<-85 and y<-78):tree(x,y,U(5,10))

for i in range(130):
 x=U(-530,530);tree(x,-231,U(4,9))
for j in range(25):
 for a in [-1,1]:tree(a*(43+j*8),-136,U(7,10))
for y in range(43,117,5):
 tree(33,y,U(7,13))
 tree(29,y,U(9,14))
for i in range(50):
 tree(U(49,133),U(120,130),U(11,17))
for a in [-1,1]:
 for y in range(15,260,6):
  tree(a*21,y,U(5,11))
  tree(a*37,y,U(9,15))
 for y in range(-127,-44,10):
  tree(a*7,y,U(4,7))
  tree(a*28,y,U(10,13))
for i in range(500):
 x=U(-325,325);y=U(-180,-160)
 if abs(x)>38:tree(x,y,U(5,12))
for j in range(100):
 x=U(-108,-37);y=U(-21,-7)
 if abs(x+66)>6:tree(x,y,U(6,12))
for j in range(430):
 x=U(154,360);y=U(-147,230)
 if 161<x<173 or abs(y)<9:continue
 if y< -60 and 143<x<213 or abs(y-76)<35 and x<232 or x>225 and abs(y-39)<70:continue
 tree(x,y,U(8,16))
for j in range(77):
 tree(U(76,147),U(-49,-36),U(6,15))
for j in range(80):
 tree(U(45,165),U(27,40),U(8,14))
for a in [-1,1]:
 for j in range(40):
  tree(U(-235,235),-174,U(5,9)) if False else None
 for j in range(35):tree(a*(41+j*7),-171,U(8,12))
 for j in range(20):tree(a*(37+j*8),-233,U(5,8))
# Gate alignment
# The gate and connecting road are on the same central axis as the sculpture.
G=-190.
def survey(y):
 return y if y>=0 else (y*1.24 if y> -153 else y-36.72 if y>=-178 else y-36.72-(min(48,-178-y)*.052))
# Compact geometry after campus-axis remapping to bound working memory
class Packed:
 def __init__(self,a,n,dt,name):
  self.buf=np.memmap(name,mode='w+',shape=(len(a)+n,len(a[0])),dtype=dt)
  self.i=len(a)
  for k in range(0,len(a),50000):self.buf[k:min(k+50000,len(a))]=a[k:k+50000]
 def __len__(self):return self.i
 def append(self,item):
  self.buf[self.i]=item;self.i+=1
 def extend(self,items):
  items=list(items);n=len(items)
  if n:self.buf[self.i:self.i+n]=items;self.i+=n
 def __getitem__(self,key):return self.buf[:self.i][key]
 def __setitem__(self,key,v):self.buf[:self.i][key]=v
for ix0,(x0,y0,*tail0) in enumerate(verts):verts[ix0]=(x0,survey(y0),*tail0)
verts=Packed(verts,7000000,'f4','vertices.tmp')
faces=Packed(faces,4000000,'i4','indices.tmp')
trees=[(x,survey(y),*v) for x,y,*v in trees if not (y< -145 and y> -183 and abs(x)<46) and not(-145<y<-17 and abs(x)<8.1)]
def slab(x,y,z,w,d,h,c,m=0):
 box(x,G+y,z,w,d,h,c,m)
def pier(x,y,z,r,h,c,m=0,N=10):
 cyl(x,G+y,z,r,h,c,m,N)
def pole(a,b,r=.078,c='83979c',m=27,n=8):
 tube((a[0],G+a[1],a[2]),(b[0],G+b[1],b[2]),r,c,m,n)
def surf(pts,c,m):
 face([(x,y+G,z) for x,y,z in pts],c,m)
steel='82959c';silver='c4cfd0';on='1a2127';black='1b2428'
group('Gate plaza')
# Gate plaza
for i in range(27):
 y=-25.2+i*1.
 w=35+75*(max(0,-y-4)/21)**1.83
 def half(q):return 17.5+37.5*(max(0,-q-4)/21)**1.83
 lo=half(y-.5);hi=half(y+.5)
 surf([(-lo,y-.5,.151),(lo,y-.5,.151),(hi,y+.5,.151),(-hi,y+.5,.151)],'cac6c0',28)
pad(0,G+5,72,12,'c7c9c5',.153,28)
pad(0,G+13,55,6,'b7bbbc',.174,28)
pad(0,G-1,72,7,'c7c9c5',.193,28)
for a in [-1,1]:
 for i in range(26):
  u=i/26;v=(i+1)/26
  def arc(t):return (a*(17.5+37.5*t**1.83),-4-21*t)
  p0,p1=arc(u),arc(v)
  rib((p0[0],G+p0[1]),(p1[0],G+p1[1]),.13,.26,.15,ledge)
  if i>9:tree(p0[0]+a*2,G+p0[1]+2,U(2,3.7))
 for j in range(10):
  X=a*(43+6.25*j)
  slab(X,-4,.13,6.26,.32,.39,'c8c8bd')
  for k in range(21):slab(X+k*.29-2.94,-4,.5,.05,.059,1.32,'416657')
  slab(X,-4,1.83,6.28,.11,.13,'547c5f')
  slab(X-3.12,-4,.1,.38,.4,1.95,'c4c1bb')
 for j in range(20):
  Y=G+28+j*7.3
  tree(a*6.35,Y,U(5.7,7.5))
  if Y<-31:cyl(a*6.35,Y,.76,.139,1.34,'eee9d9',0,10)
 for j in range(1):
  x=a*(9.85+3.74*j)
  # temporary guide rails in the forecourt
  for i in range(4):
   y=-6.9-2.75*i
   slab(x,y,.154,.43,.36,.11,'28559b')
   slab(x,y,.245,.24,.19,.49,'28569d')
   if i==3:break
   pole((x,y,.4),(x,y-2.75,.4),.026,'e3e7e5',0)
   for k in range(5):
    pole((x,y-.55*k,.62),(x,y-.55*(k+1),.62),.045,'eeede7' if k%2==0 else 'ce4635',0)
group('Monument')
# Monument
slab(0,0,.166,18.84,2.41,.34,black,25)
slab(0,0,.507,18.81,2.39,.042,'383f41',25)
slab(0,0,.549,16.45,.77,1.82,black,25)
slab(0,0,2.573,16.45,.77,.208,black,25)
for a in [-1,1]:
 slab(a*6.951,0,2.367,2.548,.77,.211,black,25)
for j in range(7):slab(-5.58+j*1.86,0,2.367,.242,.77,.218,black,25)
for x in range(-7,8):
 slab(x,-1.212,.167,.008,.01,.33,'606462')
for a in [-1,1]:
 for j in range(7):
  x=-5.68+j*(11.36/7)
  x2=x+11.36/7-.012
  slab((x+x2)/2,a*.457,.57,x2-x,.14,1.806,'76b0ae',29)
  for k in range(22):
   slab((x+x2)/2,a*.534,.599+k*.081,x2-x,.008,.004,'bad3cd')
# Independent six-piece nameplate with perspective-correct UV and shallow relief.
seg=[72,291,429,564,696,823,1009]
bound=[-5.68,-3.04,-1.41,.23,1.855,3.436,5.68]
source=np.asarray(Image.open('data/gate.jpg').convert('RGB')).astype('f')
for i in range(6):
 l=seg[i];r=seg[i+1]
 def warp(t,b):
  return (t+(5 if i<2 else 1)*b,421-.0068*t+(158-.0161*t)*b)
 L=bound[i];R=bound[i+1]
 xs=np.linspace(l,r,1+(r-l)//2)
 zs=np.linspace(0,1,78)
 xx,zz=np.meshgrid(xs,zs)
 ux,uy=warp(xx,zz)
 area=source[uy.astype(int),ux.astype(int)]
 rel=np.clip((area[:,:,0]-area[:,:,1]+19)/21,0,1)*np.clip((area[:,:,0]-125)/48,0,1)
 rel*=((zz>.053)&(zz<.927)&(xx>163)&(xx<932))
 rel=(rel+.6*np.roll(rel,1,1)+.6*np.roll(rel,1,0))/2.2
 y=-.551-rel*.041
 x=L+.005+(xx-l)/(r-l)*(R-L-.01)
 z=2.363-zz*1.8
 dy,dx=np.gradient(y)
 nn=np.stack([dx/.024,-np.ones_like(dx),-dy/.023],2);nn/=np.linalg.norm(nn,axis=2)[:,:,None]
 data=np.stack([x,y+G,z,*nn.transpose(2,0,1),ux/1084,uy/808,np.ones_like(x),np.full_like(x,23)],axis=2)
 grid=np.arange(x.size).reshape(x.shape)+len(verts)
 verts.extend(map(tuple,data.reshape(-1,10)))
 A,B,C,D=grid[:-1,:-1],grid[1:,:-1],grid[1:,1:],grid[:-1,1:]
 for tri in [(A,B,C),(A,C,D)]:faces.extend(map(tuple,np.stack(tri,2).reshape(-1,3)))
 slab(L,-.535,.56,.017,.05,1.81,'324e54')
group('Gatehouses')
# Gatehouses
for a in [-1,1]:
 X=a*22
 slab(X,0,.169,8.74,8.25,.24,'535959',25)
 slab(X,0,.407,8.34,7.96,.77,'414d50',25)
 slab(X,0,1.177,8.18,7.74,2.23,'527b7e',30)
 slab(X,0,3.405,9.22,8.71,.15,'2d3e45')
 slab(X,0,3.55,9.25,8.68,.47,'ada9a0',15)
 slab(X,0,4.022,9.47,8.87,.1,silver,27)
 slab(X,0,4.13,9.26,8.63,.12,'707777')
 for j in [-1,1]:
  for k in range(9):
   slab(X+j*4.11,k*.966-3.864,1.16,.085,.065,2.23,steel,27)
   slab(X+k*1.02-4.08,j*3.889,1.16,.074,.093,2.23,steel,27)
  for z in [1.19,2.81,3.33]:
   slab(X,j*3.9,z,8.18,.094,.067,silver,27)
   slab(X+j*4.12,0,z,.07,7.74,.068,silver,27)
  for k in range(18):
   slab(X+a*1.94,j*3.96,1.23+k*.114,3.72,.107,.049,'53656a',27)
  for s in [-1,1]:
   pier(X+3.81*s,3.84*j,.39,.19,3.2,silver,27,16)
  slab(X-a*2.81,j*3.95,.371,1.28,.123,2.87,dark,30)
  slab(X-a*2.3,j*4.068,1.32,.043,.054,.59,metal,27)
  for k in range(12):slab(X-4.59+k*.83,j*4.352,3.56,.012,.01,.461,steel)
 # folding stainless gate, one side partially open
 n=29 if a==1 else 14
 pitch=.299 if a==1 else .107
 start=17.4
 for i in range(n):
  p=a*(start-i*pitch);q=p-a*pitch
  slab(p,-.79,.232,.035,.065,1.64,silver,27)
  for sign in [-1,1]:
   yp=-.82+.124*sign
   for k in range(2):
    z=.29+.745*k
    pole((p,yp,z),(q,yp,z+.737),.019,silver,27,6)
    pole((q,yp,z),(p,yp,z+.737),.019,silver,27,6)
   pole((p,yp,1.85),(q,yp,1.85),.043,steel,27,8)
  if i%3==0:
   pole((p,-1.03,.254),(p,-.549,.254),.096,dark,0,10)
 slab(q,-.817,.206,.34,.64,1.69,'505b5c',27)
 for j in range(10):slab(q,-1.15,.27+.153*j,.31,.022,.054,'f8b451')
 for j in range(3):
  x=a*(10.2+2.7*j)
  slab(x,2,.193,.57,2.31,.18,ledge)
  slab(x,2,.385,.35,1.82,.75,'495659',27)
  slab(x,2,1.135,.38,1.86,.057,silver)
  slab(x,1.13,1.23,.32,.101,.31,dark,30)
group('Wing trusses')
# Wing trusses
for a in [-1,1]:
 for j in [-1,1]:
  for sx in [-1,1]:
   x=a*(22+sx*3.88)
   pole((x,j*3.63,4.18),(x,j*3.63,5.47),.154,silver,27,12)
   pole((x,j*3.63,5.45),(a*22,j*3.68,6.26),.131,steel)
   pole((x,j*3.63,5.38),(x+a*sx*2.38,j*3.99,7.19),.116,silver)
  pole((a*17.95,j*3.63,5.42),(a*26.08,j*3.63,5.42),.132,steel)
  pole((a*22,j*3.63,4.21),(a*22,j*3.65,6.42),.148,steel)
 for s in [-1,1]:
  extent=12.75 if s<0 else 17.2
  count=8 if s<0 else 10
  def wing(u,v,delta=0):
   return (a*(22+s*u*extent),v*(4.02+1.16*u**2),6.28+(2.74 if s<0 else 3.29)*(2*u-u*u)+.64*abs(v)-.42*v*v+delta)
  def bot(u,v):return wing(u,v,-.41-.72*sin(u*pi)-.35*(1-u))
  for i in range(count):
   u=i/count;t=(i+1)/count
   for j in range(6):
    v=j/3-1;w=v+1/3
    surf([wing(u,v),wing(t,v),wing(t,w),wing(u,w)],'8ebebd',26)
    pole(wing(u,v,-.038),wing(u,w,-.038),.039,steel,27,6)
    pole(wing(u,v,-.042),wing(t,v,-.042),.036,steel,27,6)
    if i==count-1:pole(wing(t,v),wing(t,w),.072,steel)
    if j in [0,3,5]:
     pole(wing(u,v,-.137),wing(u,v,.041),.047,silver)
     for dv in [-.044,.044]:pole(wing(u,v,-.13),wing(u+.012,v+dv,.029),.021,steel,27,5)
   for v in [-1,0,1]:
    pole(wing(u,v,-.132),wing(t,v,-.132),.102 if v!=0 else .077,steel,27,10)
    pole(bot(u,v*.874),bot(t,v*.874),.069,steel)
    pole(bot(u,v*.874),wing(u,v,-.136),.051,silver)
    pole(bot(u,v*.874),wing(t,v,-.136),.042,silver)
    pole(wing(u,v,-.136),bot(t,v*.874),.041,silver)
   if i%2==0:
    for j in [-1,1]:
     pole(bot(u,0),wing(u,j,-.12),.073,steel)
     pole(bot(u,j*.874),wing(u,0,-.12),.061,steel)
     pole(bot(u,j*.874),bot(t,0),.036,steel)
  pole(bot(1,-.874),bot(1,.874),.057,steel)
  for side in [-1,1]:
   pole(wing(.0,side),bot(.12,side*.874),.058,silver)
   pole(wing(.825,side),wing(1,side,-.72),.036,steel)
   pole(wing(1,side,-.72),bot(1,.874*side),.041,steel)
   pole(wing(1,side,-.72),wing(1,0,-.72),.039,silver)
   pole((a*22,side*3.7,5.46),bot(.354,side*.874),.128,steel)
   pole((a*(22+s*3.87),side*3.63,5.46),bot(.5,side*.874),.121,silver)
 for j in [-1,1]:
  pole((a*18.12,j*3.63,5.45),(a*22,j*3.63,6.63),.137,silver)
  pole((a*25.88,j*3.63,5.45),(a*22,j*3.63,6.63),.137,silver)
 for j in range(4):
  x=a*(a*0+29+3*j)
  pier(x,0,.15,.093,2.11,steel,27)
  for h in [.4,1.25,2.06]:pole((x,0,h),(x+a*3,0,h),.056,steel)
  for k in range(12):pole((x+a*k*.25,0,.4),(x+a*k*.25,0,2.05),.026,steel,27,5)
 for j in range(1):
  x=a*(12.9+j*5.56);y=6.3+j*1.35
  pier(x,y,.19,.113,5.69,steel,27)
  pier(x,y,.18,.208,.37,black,27)
  for side in [-1,1]:
   pole((x,y,5.36),(x+side*1.34,y,5.85),.046,steel)
   pole((x+side*1.34,y,5.85),(x+side*1.67,y,5.85),.069,silver)
# a shallow oval pavement apron on the north face of the sign
for a in [-1,1]:
 for j in range(7):
  y=17+2.35*j
  slab(a*11.4,y,.113,2.65,.45,.026,'f3f2e6')
 for j in range(2):
  x=a*(16.2+j*3.6)
  slab(x,6.76,.169,1.33,.97,.42,'817164',15)
  for i in range(55):
   ball(x+U(-.64,.64),G+U(6.31,7.23),U(.57,.78),.12,.093,.12,pick(['df4851','c9403e','ac3651','8a9838']),0,6)
 for j in range(6):
  X=a*(32.4+j*1.74)
  slab(X,7,.152,1.83,1.6,.79,'5b812e',4)
 for j in range(3):
  x=a*(14+1.22*j)
  slab(x,1.99,.48,.16,.148,1.01,silver,27)
  slab(x,1.98,1.488,.207,.19,.09,'386da1')
 
for k in range(54):
 l=pi*k/54;r=pi*(k+1)/54
 def ap(t,d=1):return (9.4*cos(t)*d,1.11+3.42*sin(t)*d,.211)
 surf([(0,1.11,.211),ap(l),ap(r)],'848e8f',28)
 rib((ap(l)[0],G+ap(l)[1]),(ap(r)[0],G+ap(r)[1]),.151,.174,.135,'5e676b')



trees=[t for t in trees for x,y in [t[:2]] if not (24<x<48 and -171<y<-129 or -81<x<-54 and -168<y<-73 or -162<x<-66 and 34<y<94 or 220<x<354 and -27<y<121)]

# Site fixtures, asphalt gutters, kerb blocks and tree wells
random.seed(215)
group('Campus sidewalks')
for a in (-1,1):
 for y in range(-149,-32,3):
  box(a*29.38,y,.045,.21,2.972,.141,pick(['b5b2a8','b6b8af','c0bdb1']),15)
  pad(a*28.97,y,.57,2.998,'707476',.055)
 for y in range(-148,-28,15):
  box(a*28.91,y,.057,.41,.89,.022,'495253')
  for j in range(12):box(a*28.91,y+j*.068-.37,.078,.36,.035,.008,'8b8c82')
 for y in range(-138,-25,35):
  cyl(a*24.97,y,.033,.44,.018,'5c6260',0,20)
  cyl(a*24.97,y,.051,.392,.008,'727471',0,20)
 for y in range(-126,-51,19):
  x=a*32.8
  for k in range(5):box(x+k*.123,y,.526,.111,2.1,.067,'a4794d')
  for j in (-1,1):box(x+.25,y+j*.81,.126,.53,.113,.4,'464c47')
 for y in range(-145,-26,6):
  box(a*8.95,y,.039,.2,5.98,.195,'bdbbab')
 for i in range(52):
  y=-152+i*2.35
  for k in range(3):
   ball(a*U(7.93,8.48),y+U(-.84,.84),.86,U(.4,.58),U(.54,.92),U(.14,.4),pick(['657e35','657e32','567632']),4,6,.2)
# Inset joints in stone cladding, bronze window sills, door recesses
group('Colonnade | joints and sills')
for y in np.linspace(-122.15,-65.85,7)*1.24:
 for j in range(1,17):
  box(36.14,y,j*1.025,.022,1.514,.016,'888983')
  for a in [-1,1]:box(38.14,y+a*.761,j*1.025,4.04,.013,.016,'a6a69f')
for i in range(4,30):
 y=(-130.6+i*2.25)*1.24
 if abs(y+145.56)<5.5:continue
 for j in range(4):
  z=j*4.38
  box(44.64,y,z+.981,.59,1.64,.103,'b6b6ac')
  for k in [-1,1]:box(44.61,y+.733*k,z+.995,.159,.056,2.98,'5e6f73',27)
for y in [-134,-128,-122,-116,-110,-104,-98,-92,-86]:
 box(42.86,y,16.63,1.26,.31,.13,'bcbcb9')
 box(42.86,y,16.60,1.13,.23,.06,'fff7e4')
for y in [-143.2,-148.0]:
 box(44.01,y,6.55,.14,.066,.87,'a8bdbd',27)
# Small groups of students on paths
# Retain the terrain group numbering used for collision baking.
group('Vacant promenade')
random.seed(9016)
# Small waterline details
group('Timber quay and mooring')
for x in [-164,144,322]:
 y=survey(beach(x))-9
 for j in range(33):box(x,y+j*.56-9,.485,5.96,.537,.05,pick(['ad8662','a47e5b','916d53']))
 for a in [-1,1]:
  for j in range(5):
   cyl(x+a*3.1,y+j*4-8,-1.2,.192,2.21,'505350',0,8)
   cyl(x+a*3.1,y+j*4-8,.915,.22,.15,ivory,0,8)


# Guanghua Avenue. Planting and paving follow the reference views in both directions.
trees=[t for t in trees for x,y in [t[:2]] if not (abs(x)<48 and -27.5<y<236 or 8.75<abs(x)<29.3 and -165<y<-25 or abs(x)<8.75 and -31<y<-24 or 28<x<159 and -53<y<143 or -161<x<-23 and -18<y<-5 or abs(x)<159 and 125<y<139 or abs(x)<48 and 234<y<307)]
random.seed(1113)
group('Guanghua | cedar median')
def fir(x,y,z,H,R,tiers):
 rng=random.Random(round(x*697+y*211))
 tube((x,y,z),(x,y,z+H*.988),H*.017,'59483b',36,9,.02)
 for j in range(tiers):
  r=R*(1.-.826*j/(tiers-1))
  h=z+H*(.17+.79*j/(tiers-1))
  for k in range(9):
   a=k*tau/9+1.63*j+rng.uniform(-.22,.22)
   L=r*rng.uniform(.76,1.17);c,s=cos(a),sin(a)
   if k%3==0:
    tube((x,y,h),(x+c*L*.85,y+s*L*.85,h-L*.135),.033,'675343',36,4,.011)
   for o in (-1,1):
    u=V([-s,c,0])*L*.54
    v=V([c,s,o*.43-.11])*L*.82
    center=V([x,y,h])+v*.58
    photo([center-u+v,center+u+v,center+u-v,center-u-v],[(.502,.502),(.998,.502),(.998,.998),(.502,.998)],24)
    shade=.89+.18*j/tiers+rng.uniform(-.12,.08)
    for idx in range(-6,0):verts[idx]=(*verts[idx][:8],shade,24)
def cedar(x,y,H,R):
 sv0,sf0=len(verts),len(faces)
 tube((x,y,0),(x,y,H*.91),H*.015,'574d41',0,7,.061)
 tint=pick([['405239','506c40','668554','5c7447'],['445a42','596e4b','708760','586e49'],['445529','566c32','607944','688447']])
 for j in range(12):
  z=H*(.135+.068*j);r=R*(1-.072*j)*U(.92,1.1)
  ring=[]
  for k in range(28):
   angle=k*tau/28+j*.6
   rr=(.74 if x<15 or y>0 else 1.04)*r*(U(.96,1.17) if k%2 else U(.56,.89))
   ring.append((x+rr*cos(angle),y+rr*sin(angle),z+H*U(-.029,.028)))
  for k in range(28):
   face([ring[k-1],ring[k],(x,y,min(H,z+.217*H))],pick(tint),4)
   face([ring[k],ring[k-1],(x,y,z+.025*H)],tint[0],4)
  if x<15 or y>0:
   for k in range(12):
    t=k*tau/12+j*.87+U(-.166,.166);c=cos(t);sn=sin(t)
    reach=r*U(.87,1.21)
    def needle(u,v,w):
     return (x+reach*(u*c-v*sn),y+reach*(u*sn+v*c),z+r*w)
    slope=U(-.16,.05)
    root=needle(.12,0,.27)
    for i in range(4):
     u=.42+i*.166;w=.15*(1-u)+slope*u
     tip=needle(u+.14,0,w+.022)
     for a in [-1,1]:
      edge=needle(u+.098,a*U(.115,.29)*(1-i*.13),w+U(-.096,.034))
      face([root,edge,tip] if a==1 else [root,tip,edge],pick(tint[1:]),4)
     root=tip
 # Preserve the original placement RNG sequence while replacing the solid crown.
 verts.i=sv0;faces.i=sf0
 fir(x,y,0,H,R*.84,12)
for z,h,R,c,m in [(.047,.265,11.2,'bab5a9',15),(.31,.06,10.94,'778d44',4),(.372,.39,10.6,'4d6d31',4),(.763,.025,9.07,'738946',4)]:
 box(0,75,z,2*R,72,h,c,m)
 for a in [-1,1]:
  for j in range(40):
   def rim(i):
    t=i*pi/40
    return (R*cos(t),75+a*(36+R*sin(t)))
   p,q=rim(j),rim(j+1)
   if a<0:p,q=q,p
   face([(*p,z+h),(*q,z+h),(0,75+a*36,z+h)],c,m)
   face([(*p,z),(*q,z),(*q,z+h),(*p,z+h)],c,m)
for a in [-1,1]:
 for y in range(40,114,9):
  cedar(a*4.48+U(-.74,.74),y+U(-1.1,1.1),U(8.4,12.4),U(3.46,4.4))
 for y in range(38,115,4):
  ball(a*8.75,y,.85,1.15,1.5,U(.47,.89),pick(['5b7639','436131','678442']),4,8,.17)
 for y in range(37,116,9):tree(a*8,y,U(5,7.6))
for y in [34,53,71,89,107,116]:cedar(0,y,U(9.1,11.7),3.85)
group('Guanghua | crossings and cycle lanes')
for a in (-1,1):
 for y in [23.5,152.8,166.1]:
  for x in np.arange(11 if y<130 else .55,29,1.21):pad(x*a,y,.58,3.37,'e3e0cf',.151)
 for y in [28,150]:
  pad(18.2*a,y,13.6,.29,'dcdcd5',.123)
 for x in [11.85,25.48,29.1]:
  if a>0 and x>25:
   for y1,y2 in [(28.5,32),(42,71),(85,149.5)]:
    if y2-y1>=6:pad(x,(y1+y2)*.5,.14,y2-y1,'d3d1bf',.108)
  else:pad(a*x,89,.14,121,'d3d1bf',.108)
 for k in range(8):
  rib((a*11.85,29.35+k*1.31),(a*(4.8+.87*k),26.82+1.52*k),.116,.23,.014,'dfded6')
 for y in [50,105]:
  for x in [14.1,18.6,23.1]:
   pad(x*a,y,.29,3.2,'efeee9',.11)
   for b in [-1,1]:rib((x*a,y+a*1.63),(x*a+b*.68,y+.31*a),.112,.225,.015,'e1e1dc')
 for y in range(30,122,3):
  if a>0 and 72<=y<84:continue
  box(a*25.85,y,.056,.32,.4,.17,'315872')
  box(a*25.85,y,.22,.11,.106,.84,'f1f0eb')
  for h in [.3,.95]:box(a*25.85,y+1.5,h,.081,3.01,.086,'3168a0')
  for i in range(1,11):box(a*25.85,y+i*.272,.34,.046,.049,.61,'d7dbe2')
 for y in range(-26,127,7):
  if a<0 and -20<y<-3:continue
  if a>0 and y==79:
   tree(30.69,y,U(8.8,11.7));trees.pop();continue
  x=30.69*a
  pad(x,y,1.62,1.72,'767970',.122)
  pad(x,y,1.41,1.5,'68634d',.126)
  tree(x,y,U(8.8,11.7))
  cyl(x,y,0,.18,1.33,'d9d5c0',0,7)
 for y in range(9,122,24):
  if a>0 and y==81:continue
  x=a*29.91
  cyl(x,y,0,.11,8.55,'e9e7db',27,8)
  tube((x,y,7.83),(x-2.75*a,y,8.47),.083,'e5e3da',27,6)
  box(x-a*2.48,y,8.34,1.64,.51,.19,'ebe9de',27)
# Rounded turn at the western spur
pad(-32,-14.26,5.7,10.2,'b2a99c',.134,28)
pad(-54,-14.26,39,10.2,'a5a097',.131,28)
for a in [-1,1]:
 for k in range(18):
  def curb(i):return (-39.7+10.2*cos(i*pi/36),-14.26+a*(15.3-10.2*sin(i*pi/36)))
  p,q=curb(k),curb(k+1)
  rib(p,q,.144,.24,.17,'ddd9cd')
  face([(*p,.14),(*q,.14),(-29.5,-14.26,.14)],'b2a99c',28)
group('Teaching garden | brick walk')
pad(98,31,127,8.3,'aa9b87',.118,28)
pad(98,31,127,5.12,'a26955',.13,28)
for a in [-1,1]:
 pad(98,31+a*2.69,127,.28,'6c8181',.14,28)
 box(98,31+a*4.29,.022,127,.18,.25,'c4baaa')
 for x in range(38,158,7):pad(x,31,.14,8.3,'86786f',.143)
for y in [29,31,33]:pad(32.4,y,5.2,.14,'928375',.132)
pad(42,44,15,17,'b9ad98',.112,28)
pad(35.9,78,4,54,'b9ad98',.092,28)
for a in (-1,1):
 for i in range(21):
  x=48+5.4*i;y=31+a*5.6
  box(x,y,.03,5.36,1.36,.75,pick(['4d7029','607f36','6f8934']),4)
  tree(x,y+a*1.4,U(7,12))
  ball(x,y,1,1.35,.86,.93,'4c7127',4,8,.18)
for y in [41,51,105,111,118]:cedar(39,y,U(7.3,10.5),2.8)
for y in range(51,107,5):
 if 71<=y<=85:
  for _ in range(24):U(-.18,.18)
 else:ball(35.53,y,.66,1.1,1.72,.98,'567039',4,8,.18)
for i in range(53):tree(U(49,151),U(119,124),U(8,13))
for x in range(38,153,8):
 for y in range(-49,23,8):
  xx=x+U(-2,2);yy=y+U(-2,2)
  if U(0,1)<.16:cedar(xx,yy,U(8,15),U(3,4.5))
  else:tree(xx,yy,U(6,13.5))
for x in [38,44]:
 for y in range(-36,27,6):tree(x,y,U(7.5,12))
for i in range(60):
 def walkpt(k):return (34.8+2*k,-2+7*sin(k*.143))
 rib(walkpt(i),walkpt(i+1),.025,2.16,.083,'ad9e86',28)
for y in range(-3,125,6):
 tree(-37,y,U(9,14))
 if y>18:tree(-43,y,U(8,14))

for a in (-1,1):
 for y in range(-139,-33,9):
  if any(abs(t[0]-a*31)<2.5 and abs(t[1]-y)<4.7 for t in trees):continue
  x=a*30.68
  cyl(x,y,.11,.15,1.18,'d1d0bf',0,7)
  tree(x,y,U(7.6,11.5))
for j in range(39):
 x=37.4+j*3.09
 ball(x,23+.35*sin(j),.82,1.79,1.49,U(.91,1.64),pick(['52672d','5d803c','557336']),4,8,.15)
group('Ziyuan Square | granite paving and parterres')
pad(0,166.12,59,3.86,'c0b4a5',.118,28)
pad(0,201.5,50,67,'b5a499',.088,28)
for y in range(170,236,11):
 pad(0,y,49,.49,'857366',.111)
 pad(0,y+1,49,.13,'937f70',.11)
for x in [-13,-11.9,0,11.9,13]:pad(x,201.5,.18,67,'827971',.114)
for a in [-1,1]:
 for y in range(175,235,11):
  box(a*17.5,y,.113,4.7,8.93,.29,'aa9f90',15)
  box(a*17.5,y,.403,4.25,8.53,.47,'56762a',4)
  tree(a*17.5,y,U(6,9))
 for y in range(171,234,6):
  tree(a*45,y,U(7.5,10.2))
  tree(a*50,y,U(10,14))
 for i in range(28,90):
  def hedgept(k):return (a*(32.6+2.7*sin(k*.224)),141+k)
  rib(hedgept(i),hedgept(i+1),0,1.66,.81,'6b3934',4)
  if not i%9:ball(a*(32.6-3.4*sin(i*.224)),141+i,.74,2.51,2.24,1.21,'63822d',4,8,.11)
for _ in range(24):U(0,1)
for y in range(238,384,11):pad(0,y,100,.29,'988476',.156)
for a in [-1,1]:
 pad(18*a,309,.28,146,'897b6f',.159)
 for b in [-1,1]:box(a*6.04,255+4.45*b,.15,10.98,7.98,.34,'607d2c',4)
for w,d,z in [(10.91,7.77,.49),(7.46,10.55,.5)]:
 box(0,255,z,w,d,.21,'964957',4)
for i in range(68):
 ang=i*tau/68
 ball(3*cos(ang),255+2.62*sin(ang),.79,.42,.46,.34,'c06b74',4,6)


trees=[t for t in trees if not(25<abs(t[0])<39 and -313<t[1]<-211)]
for a in [-1,1]:
 for i in range(16):
  x=a*32;y=-275.2-i*1.99
  def rise(u):
   k=-306.216+4*sin(x*.057)
   return .044+.70*min(1,max(0,(-u-274.21)/(-k-274.21)))
  face([(x-3,y-1,rise(y-1)+.06),(x+3,y-1,rise(y-1)+.06),(x+3,y+1,rise(y+1)+.06),(x-3,y+1,rise(y+1)+.06)],'d5c7b5',28)
exec(compile(Path('extension.py').read_text('utf-8-sig'),'extension.py','exec'))
group('Trees')
verts0=verts;faces0=faces
verts=[];faces=[]

exec(compile(Path('arbor.py').read_text('utf-8-sig'),'arbor.py','exec'))
# Save as arrays for interactive rendering and Blender
np.savez('world-source.npz',v=verts0[:],f=faces0[:],labels=V([n for n,i in groups]),starts=V([i for n,i in groups]),tr=V(trees,'f4'),leaves=V(verts,'f4'),tips=V(faces,'i4'))
print(len(verts0),len(faces0),len(trees),len(faces))


