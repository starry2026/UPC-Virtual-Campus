from math import *
from relief import terrain
from PIL import Image
from pathlib import Path
import numpy as np
# The two local lightmaps are bounded by the packer in bake_inside.py.
Image.MAX_IMAGE_PIXELS=8192*16128
D=Path(__file__).resolve().parent/'data'
# Name, position, horizontal heading (clockwise from campus north), pitch, landmark.
SPOTS=[
 ('南门',-11.58,-211.3,0,5,0,-190),
 ('文理楼',17,-145.5,90,16,43,-146),
 ('创造太阳',-2.25,-22,5,14,0,0),
 ('南教楼',3,16,44,17,48,59),
 ('子元广场',-1,199,0,10,0,236),
 ('图书馆总馆',-20,316,14,18,0,391),
 ('唐岛湾',26,-342,139,-3,0,-360),
 ('海边栈桥',-164,-336,177,-5,-164,-348),
 ('体育馆',-294,721,181,14,-293,641),
 ('田径场',-113,538,1,6,-115,603),
 ('北门广场',274.5,687,178,3,285,654),
 ('讲堂群',260,619,147,8,284,524),
 ('基础实验楼',20,532,166,12,25,486),
 ('图书馆东馆',282,204,90,3,335,204),
 ('小黄山',600,319,241,-9,600,319),
 ('唐岛湾餐厅',163,5,44,9,219,57),
 ('荟萃苑餐厅',-278,141,5,8,-280,239),
 ('玉兰苑餐厅',-178,393,330,12,-161,464),
 ('18、19号公寓',-259,105,90,10,-175,108),
 ('研究生公寓',436,1.7,270,3,380,-8),
 ('工科楼群',-370,-160,35,12,-369,-94),
 ('东门',487.6,-150,277,2,462.7,-149),
 ('游泳馆',-384,721,123,4,-351,701),
 ('训练馆',-378,529,34,9,-353,566),
 ('逸夫实验楼',-15,-137,277,19,-109,-115),
 ('工科楼 E 座',166,-46,148,20,221,-148),
 ('校医院',-408,467,295,16,-443,463),
 ('西北门',-191.7,747.7,219,3,-207,725),
 ('南堂',298,384,10,11,305,436),
 ('求索园',160,298,359,8,159,330),
 ('学苑餐厅',347,-90,175,7,381,-134),
 ('国际交流中心',397,486,81,16,494,510)]
def shore(x):return -343.216-18*cos(x*.025)-5*sin(.057*x)-2.6*cos(.133*x)
import json
ENTRANCES=json.loads((D/'doorviews.json').read_text('utf8'))
class World:
 def __init__(self):
  im=Image.open(D/'collision.png')
  from district_runtime import district_obstacles
  district_obstacles(D,im)
  self.grid=np.empty((im.height,im.width),'u1')
  for j in range(0,im.height,256):self.grid[j:j+256]=np.asarray(im.crop((0,j,im.width,min(j+256,im.height))))
 def ground(self,x,y):
  if not(-569<x<954 and -389<y<775):return 99.
  for u,d,w in ((y-78,38.23-x,11.45),(x+58,303.53-y,13.6),(x+10,391.73-y,15)):
   if abs(u)<w/2 and 0<d<3.42:return .15+.105*min(4,1+int((3.42-d)/.39))
  if 183.26<x<187.0 and abs(y-34.8)<3.83:return .133+.06*min(3,max(0,1+floor((x-184.13)/.42)))
  if 183.3<x<258 and 19.98<y<27.24:return .133
  if 258<x<266 and 27.86<y<39.75:
   if y>=36.24:return 2.86
   if y>=30.8:
    j=min(15,int((y-30.8)/.34))
    return .14+.17*(1+j if x>=262 else 32-j)
   return .14 if x>262 else 5.58
  if 258<x<268 and 20<y<30.8:return .14
  if 275<x<454 and -20<y<11:
   blend=max(0.,min(1.,(x-275)/8,(454-x)/8,(y+20)/3,(11-y)/2))
   return terrain(x,y)+.015+.113*blend
  if -281.54<x<-266.19 and 167.45<=y<183.87:
   n=min(21,1+int((y-167.45)/.34))
   if x>-273.8 and y>=175.87:n+=min(21,1+int((y-175.87)/.34))
   return .05+.185*n
  r=hypot(x-158.5,y-330.12)
  if r<8.49:return terrain(x,y)+.191+.095*min(4,1+int((8.48-r)/.43))
  if y>520 and x<-218:
   for u,v,R in ((-292.5,642,43),(-352,566,21.3)):
    a,b=sorted((abs(u-x),abs(v-y)))
    if a<.415*R and R-.3<b<R+9.88:return .041+.25*(R/44)*min(18,1+int((R+9.88-b)/.52))
  if abs(x)<2.85 and abs(y-272)<1.8:
   return .245+.105*int(abs(x)<2.58 and abs(y-272)<1.56)+.105*int(abs(x)<2.31 and abs(y-272)<1.32)
  if 286<x<343 and abs(y-204)<16:
   if 334.5<x<343 and abs(y-204)<10.3:return 3.811
   if x<335:return terrain(x,y)+.19
  if (x>78 and y>115) or (257<x<519 and y>104):return terrain(x,y)+.116
  if y<-270:
   b=shore(x)
   for q in (-164,144,322):
    dy=y-shore(q)
    if (abs(x-q)<2.83 and -18.35<dy<.45) or (abs(x-q)<9.79 and -20.27<dy<-15.65):
     return .54
   if y<b+.21:return 99.
   k=-306.216+4*sin(x*.057)
   return .38+.36*max(0,min(1,(y-b-7)/(k-b-7))) if y<=k else .04+.70*max(0,min(1,(-y-274.21)/(-k-274.21)))
  if 31.79<x<44.35 and abs(y+145.56)<4.89:
   return .146+.165*(min(16,max(0,floor((x-31.97)/.328)+1))+min(16,max(0,floor((x-38.86)/.328)+1)))
  if abs(x)<13 and abs(y)<16:
   r=hypot(x,y if y>0 else y/1.24)
   if abs(x)<7.49 and abs(y)<2.66:return 99.
   if r<12.65:
    return max(.141,min(.987,.141*(1+int((12.65-r)/.407))),1.4 if 9.95<r<12.45 and .207<atan2(abs(y if y>0 else y/1.24),abs(x))<.94 else 0.)
  if -218<y<-174 and abs(x)<48:return .17
  if 28.9<x<48 and -166<y<-67:return .136
  if abs(x)<30 and -22.4<y<21:return .046
  if abs(x)<46 and 155.7<=y<164.3:return .122
  if abs(x)<30 and 126<y<155.7:return .049
  if abs(x)<25 and 168<=y<235:return .09
  if abs(x)<77 and 235<=y<386:return .14
  if abs(x)<181 and -268<y<145:return .054
  return .015
 def surface(self,x,y):
  # The upstairs door is the only walkable threshold into the dining hall.
  if 187.0<x<=258.08 and 27.3<y<85.7:
   if x>256.6 and 28.32<y<30.31:return 5.58
   if x<187.63 or x>256.68 or y<27.89 or y>85.11:return 99.
   if abs(x-201.68)<.44 and not (30.98<y<35.32 or 48.95<y<52.45):return 99.
   if any(abs(x-u)<.61 for u in (193,201.6,210,219,228,237,246,254)) and any(abs(y-v)<.61 for v in (37,49,61,73,83)):return 99.
   if 250.1<x<251.91 and 38.4<y<78.1:return 99.
   if any(abs(x-u)<1.38 for u in (190,205,215,224,233,242)) and any(abs(y-v)<1.48 for v in range(40,80,5)):return 99.
   return 5.58
  z=self.ground(x,y)
  if z>90:return z
  i=round((x+610)*8);j=round((y+390)*8)
  a=int(self.grid[j-2:j+3,i-2:i+3].max())
  return 99 if a==255 else max(z,a*.01)
from navigation import Pilot
from passage import pathground,EYE
class Player(Pilot):
 def __init__(self,world):
  super().__init__()
  self.world=world;self.threshold=None
  self.visits=set()
  self.goto(0)
 def goto(self,i):
  self.viewName=None;self.threshold=None
  self.flying=False;self.vertical.clear();self.velocity[:]=0
  name,x,y,yaw,pitch,*_=SPOTS[i]
  for r in [0,1,2,3,4,5,7,9,13,17]:
   for k in range(12):
    u=x+r*cos(pi*k/6);v=y+r*sin(pi*k/6)
    z=self.world.surface(u,v)
    if z<83 and z-terrain(u,v)<.6:
     self.x=u;self.y=v;self.z=z;self.eye=z+1.65
     self.vx=self.vy=self.vz=0.;self.yaw=radians(yaw);self.pitch=radians(pitch);self.on=True
     self.dist=0;self.visits.add(i);return
  raise ValueError(name)
 def viewpoint(self,x,y,h,heading,pitch):
  self.viewName=None;self.threshold=None
  self.flyto(x,y,h,heading,pitch)
  if h<3:
   z=self.world.surface(x,y)
   if z<80:
    self.z=z;self.eye=z+1.65;self.flying=False;self.on=True;self.dist=0
 def turn(self,dx,dy,sens=.002):
  self.yaw=(self.yaw+dx*sens)%tau;self.pitch=max(-1.565,min(1.54,self.pitch-dy*sens))
 def step(self,dt,f,r,run,jump):
  speed=(6.65 if run else 3.35)/max(1.,hypot(f,r))
  c,s=cos(self.yaw),sin(self.yaw)
  factor=1-exp(-dt*(15 if self.on else 6))
  self.vx+=((r*c+f*s)*speed-self.vx)*factor;self.vy+=((f*c-r*s)*speed-self.vy)*factor
  if jump and self.on:self.vz=5.6;self.on=False
  parts=max(1,ceil(dt*118));h=dt/parts
  x0=self.x;y0=self.y
  for _ in range(parts):
   limit=self.z+(.285 if self.on else .056)
   p=self.x+self.vx*h
   if pathground(self.world,self.threshold,p,self.y)<=limit:self.x=p
   else:self.vx=0
   q=self.y+self.vy*h
   if pathground(self.world,self.threshold,self.x,q)<=limit:self.y=q
   else:self.vy=0
   z=pathground(self.world,self.threshold,self.x,self.y)
   if z>86.:z=self.z
   self.vz-=15.8*h;self.z+=self.vz*h
   if self.z<=z or (self.on and self.z-z<.285):
    self.z=z;self.vz=0;self.on=True
   else:self.on=False
   dy0=(self.z+EYE-self.eye)*(1-exp(-h*(18 if self.on else 53)))
   self.eye+=max(-2.92*h,min(2.92*h,dy0)) if self.threshold and self.on else dy0
  if self.on:self.dist+=hypot(self.x-x0,self.y-y0)
  for i,(_,x,y,_,_,a,b) in enumerate(SPOTS):
   if min(hypot(self.x-x,self.y-y),hypot(self.x-a,self.y-b))<19:self.visits.add(i)
 def location(self):
  x,y=self.x,self.y
  label,u0,v0=self.viewName or ('',0,0)
  if label and hypot(x-u0,y-v0)<2.8 and not self.flying:return label
  if 335<x<343 and abs(y-204)<10.3:return '图书馆东馆 · 门厅'
  if 315<x<=335 and abs(y-204)<16:return '图书馆东馆 · 入口内院'
  if 287<x<=315 and abs(y-204)<9:return '图书馆东馆 · 西入口拱廊'
  if 187<x<258.1 and 27.3<y<85.7 and self.z>5:return '唐岛湾餐厅 · 二层西侧民族餐厅' if x<202 else '唐岛湾餐厅 · 二层就餐区'
  if abs(y-78)<5.75 and 34.7<x<39:return '南教楼 · 西门'
  if abs(x+58)<6.8 and 300<y<304:return '图书馆总馆 · 南门'
  if abs(x+10)<7.5 and 388<y<392:return '图书馆总馆 · 广场入口'
  if 183.26<x<187 and abs(y-34.8)<3.83:return '唐岛湾餐厅 · 西门'
  if 183.3<x<258 and 19.98<y<27.24:return '唐岛湾餐厅 · 南廊'
  if abs(x-285)<23 and abs(y-654)<9:return '北门'
  for title0,px0,py0,*_ in ENTRANCES:
   if hypot(x-px0,y-py0)<5.35:return title0
  if 258<x<266 and 27.86<y<39.75:return '唐岛湾餐厅 · 二层' if x<262 and y<31 else '唐岛湾餐厅 · 东南楼梯'
  if 278<x<290 and 16<y<35:return '研二楼 · 便利店'
  for i in range(len(SPOTS)):
   name,u,v,*_=SPOTS[i]
   if hypot(u-x,v-y)<10:return name
  if hypot(x-462.7,y+149)<16:return '东门'
  if 446<x<462 and -202<y<105:return '黄山路'
  if -282<x<-266 and 167.4<y<184:return '荟萃苑 · 三楼' if y>182 and x>-273.8 else '荟萃苑 · 二楼' if y>=174.5 and (x<-273.8 or y<176) else '荟萃苑 · 外楼梯'
  if hypot(x-200,y-320)<12:return '能源报国@石大'
  if hypot(x+217,y+136)<9:return '蕴 · 工科楼 A 座'
  if hypot(x-158.5,y-330.12)<18:return '地球仪广场'
  if hypot(x-175,y-187)<10:return '物探81级景观石'
  if y<-290:return '滨海栈桥' if any(abs(x-u)<11 and y<shore(u)+3 for u in (-164,144,322)) else '唐岛湾'
  if y<-214:return '滨海大道'
  if y<-171 and abs(x)<62:return '南门'
  if hypot(x,y)<29:return '创造太阳'
  if y>=302 and y<430 and abs(x)<69:return '图书馆总馆'
  if 380<y<524 and -73<x<160:return '基础实验楼'
  if y>420 and 170<x<408:return '讲堂群' if y<590 else '北门广场'
  if hypot(x-159,y-330)<64:return '求索园'
  if 141<y<400 and 286<x<491:return '东馆花园'
  if y>138 and x>=491:return '小黄山'
  if hypot(x+207,y-725)<23:return '西北门'
  if -203<x<-167 and 602<y<676:return '体育馆东侧排球场'
  if x<-79 and y>515:return '体育场馆区'
  if y>515:return '运动区'
  if x<-100 and 50<y<514:return '学生生活区'
  if hypot(x+313,y+136.16)<9:return '工科楼 B 座 · 抽油机'
  if x<-181 and y<55:return '工科楼群'
  if 154<y<167 and abs(x)<46:return '华东路 · 子元广场南侧'
  if 168<=y<302 and abs(x)<54:return '子元广场'
  if x>29 and y< -45 and x<153:return '文理楼'
  if x>29 and x<155 and 20<y<126:return '南教楼'
  if -174<x<-30 and -170<y< -18:return '逸夫实验楼'
  if 290<x<444 and -20<y<11:return '研究生公寓 · 健身区'
  if 185<x<260 and 22<y<87:return '唐岛湾餐厅'
  if x>280 and -48<y<122:return '研究生公寓'
  if abs(x)<34:return '光华大道'
  return '唐岛湾校区'





