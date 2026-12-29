from math import *
from relief import terrain
import pygame as pg
from PIL import Image
import numpy as np
from pathlib import Path
# name, x, y, elevation, visibility priority (1=overview, 2=neighborhood, 3=detail)
LANDMARKS=[
('图书馆总馆',-6,406,69,1),('图书馆东馆',390,222,26.2,1),('体育馆',-293,642,33,1),('南门',0,-190,12,1),('创造太阳',0,0,17,1),('小黄山',632,376,58,1),('讲堂群',285,564,13,1),('18、19号公寓',-170,105,29,1),('研究生公寓',368,28,22,1),('工科楼群',-355,-120,22,1),('田径场',-114,609,1,1),('唐岛湾',124,-386,6,1),
('荟萃苑餐厅',-275,185,14,2),('玉兰苑餐厅',-182,461,16,2),('唐岛湾餐厅',222,57,12.7,2),('基础实验楼',40,484,24,2),('南教楼',94,82,27,2),('文理楼',96,-115,26,2),('逸夫实验楼',-111,-119,27,2),('工科楼 E 座',221,-147,85,2),('北门',285,654,7,2),('西北门',-207,725,6,2),('东门',462.7,-149,5,2),('训练馆',-352,566,20,2),('游泳馆',-355,700,7,2),('校医院',-443,464,17,2),('南堂',307,435,21,2),('求索园',159,330,14,2),('子元广场',0,272,22,2),('国际交流及会议中心',494,513,52,2),('学苑餐厅',390,-132,10,2),('留培楼',378,-175,56,2),('学生生活区',-355,270,22,1),('综合实验楼',-214,3,23,2),('海边栈桥',-164,-348,4,2),
('地球仪广场',158.5,330,11,3),('能源报国@石大',200,320,8,3),('物探81级景观石',175,187,8,3),('蕴',-217,-136,9,3),('惟真惟实',285,625,5,3),('田径场西健身区',-178,539,4,3),('玉兰苑西健身区',-259,433,4,3),('龙城御苑',588,-85,82,1),('华裕唐城',679,49,91,1),('康大凤凰国际',-35,957,81,1),('名嘉城',666,815,72,1),('海洋科技园',-936,188,79,1),('唐岛金湾',-943,-99,100,1),('琴岛之眼',-836,-288,68,1),('岔河',-518,461,3,2),('健身路径',383,-9,4,3),('时光隧道',161,196,9,3),('研一楼',358,-32,24,3),('研二楼',358,24,24,3),('研三楼',366,73,32,3),('东馆西入口',335,204,8,3),('便利店',286,25,4,3),('餐厅楼梯',262,34,6,3),('工科楼健身区',-334,36,3,3),('五人制球场健身区',68,603,3,3),('后勤服务大厅',-179.55,145,6,3)]
class Pilot:
 def __init__(self):
  self.flying=False;self.labels=True;self.vertical=set()
  from district_runtime import roof_limits
  self.ceiling=roof_limits(Path(__file__).parent/'data')
  self.velocity=np.zeros(3);self.speed=1
 def floor(self,x,y):
  ix=int(x+1250);iy=int(y+750)
  return max(terrain(x,y)+5,float(self.ceiling[iy,ix])+3,6)
 def flyto(self,x,y,h=140,heading=None,pitch=-30):
  self.x=x;self.y=y;self.flying=True;self.eye=max(h,self.floor(x,y))
  self.z=self.eye-1.65;self.vx=self.vy=self.vz=0.;self.on=False
  self.pitch=radians(pitch)
  if heading!=None:self.yaw=radians(heading)
  self.velocity[:]=0;self.vertical.clear()
 def launch(self,start=False):
  if start:self.flyto(82,-518,353,0,-28)
  else:self.flyto(self.x,self.y,self.z+104,None,-31)
 def land(self):
  x=max(-547,min(930,self.x));y=max(-311,min(749,self.y))
  for r in [0,1,2,4,7,10,13,17,23,30,39,49,60,76,95,120,150]:
   for j in range(1 if r==0 else 48):
    u=x+r*cos(j*pi/24);v=y+r*sin(j*pi/24)
    z=self.world.surface(u,v)
    if z<80 and z-terrain(u,v)<.39 and self.floor(u,v)<terrain(u,v)+7.2 and all(self.world.surface(u+a,v+b)<z+.28 for a,b in [(1,0),(-1,0),(0,1),(0,-1)]):
     self.x=u;self.y=v;self.eye=z+1.65;self.z=z;self.vx=self.vy=self.vz=0
     self.flying=False;self.pitch=.014;self.on=True;self.dist=0;return
  self.goto(0)
 def keyupdown(self,e):
  if e.key not in (pg.K_e,pg.K_q,pg.K_SPACE,pg.K_LCTRL,pg.K_RCTRL):return False
  if e.type==pg.KEYDOWN:self.vertical.add(e.key)
  else:self.vertical.discard(e.key)
  return True
 def cruise(self,dt,f,right,boost,keys):
  if keys is None:keys=pg.key.get_pressed()
  def held(*codes):return int(any(k in self.vertical or keys[k] for k in codes))
  climb=held(pg.K_e,pg.K_SPACE)-held(pg.K_q,pg.K_LCTRL,pg.K_RCTRL)
  a=self.yaw;v=np.array([f*sin(a)+right*cos(a),f*cos(a)-right*sin(a),climb*.82])
  rate=min(88,max(12,(self.eye-terrain(self.x,self.y))*.27))*self.speed*(2.45 if boost else 1)
  self.velocity+=(v*rate/max(1,hypot(f,right,climb))-self.velocity)*(1-exp(-dt*8.6))
  dx,dy,dz=self.velocity*dt;x=min(1190,max(-1180,self.x+dx));y=min(1280,max(-720,self.y+dy))
  self.eye=min(1580,max(self.floor(self.x,self.y),self.eye+dz,terrain(x,y)+5))
  if self.eye>=1579 and self.velocity[2]>0:self.velocity[2]=0
  if self.floor(x,y)<=self.eye+.53:self.x=x;self.y=y
  elif self.floor(x,self.y)<=self.eye+.53:self.x=x
  elif self.floor(self.x,y)<=self.eye+.53:self.y=y
  self.eye=max(self.floor(self.x,self.y),self.eye);self.z=self.eye-1.65
 def projection(self):
  a=self.yaw;c=cos(a);s=sin(a);p=sin(self.pitch);q=cos(self.pitch)
  for name,x,y,h,rank in LANDMARKS:
   u=x-self.x;v=y-self.y;z=h-self.eye;r=u*c-v*s;b=u*s+v*c
   depth=q*b+p*z
   if not 9<depth<1860 or (rank==2 and depth>740) or (self.eye>900 and name in ("康大凤凰国际","华裕唐城","龙城御苑","名嘉城","岔河","琴岛之眼","海洋科技园","唐岛金湾")):continue
   k=640/(.8391*depth);i=640+k*r;j=360-(q*z-p*b)*k
   if 80<i<1200 and 105<j<633:yield (depth,name,round(i),round(j))

