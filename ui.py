from orbits import NAMES,WEATHER,DEFAULT
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from math import sin,cos,pi
import os
from pathlib import Path
from atlas import Atlas,airlabels
from roomui import directory,floorplan,interior_hud
from walk import SPOTS,D
fontdir=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
@lru_cache(None)
def font(sz,f):
 files=['msyh.ttc','msyhbd.ttc','STXINGKA.TTF','STZHONGS.TTF']
 path=fontdir/files[f]
 return ImageFont.truetype(str(path if path.exists() else fontdir/'msyh.ttc'),sz)
white='#fffdf5';mint='#abefd8';gold='#fed589';ink='#0d3641';muted='#cde4e5'
def inside(r,p):return r[0]<=p[0]<=r[2] and r[1]<=p[1]<=r[3]
def mappt(x,y):return 440+(x+600)*.47,80+(790-y)*.47
class Interface:
 def __init__(self,size):
  self.size=size;self.quality=2;self.env=DEFAULT;self.weather=0;self.last=None;self.buttons=[]
  self.page=0;self.atlas=Atlas()
  self.gradient=Image.new('RGBA',(1280,720))
  g=ImageDraw.Draw(self.gradient)
  for x in range(1280):
   a=min(1,max(0,1-x/832))
   g.line((x,0,x,720),(4,30,43,round(240*(a**.93))))
 def action(self,pos):
  for r,k in self.buttons:
   if inside(r,pos):return k
 def get(self,mode,p,mouse,mute,sens,hint,status=""):
  active=self.action(mouse) if mode!='play' else None
  key=(mode,p.location(),len(p.visits),mute,round(sens*10000),active,hint,int((p.yaw+pi/8)*4/pi)%8,round(p.x),round(p.y)) if mode=='map' else (mode,p.location(),len(p.visits),mute,round(sens*10000),active,hint,int((p.yaw+pi/8)*4/pi)%8)
  a=self.room
  key=(self.page,status,p.flying,p.labels,self.group,getattr(self,'tour_filter','all'),self.roompage,a.active,a.info(),a.nearest['id']if a.nearest else -1)+key
  if p.flying and mode=='play':key=(round(p.eye,1),round(p.x,2),round(p.y,2),round(p.pitch,4),round(p.yaw,4),p.speed)+key
  if self.last==key:return
  self.last=key;self.buttons=[]
  im=Image.new('RGBA',(1280,720));d=ImageDraw.Draw(im)
  def txt(x,y,t,sz=18,col=white,f=0,anchor='lm'):
   d.text((x,y),t,font=font(sz,f),fill=col,anchor=anchor)
  def button(x,y,w,h,k,label,main=False):
   r=(x,y,x+w,y+h);self.buttons.append((r,k))
   hot=inside(r,mouse)
   bg=(gold if hot else mint) if main else ((33,88,98,253) if hot else (8,42,55,245))
   d.rounded_rectangle(r,10,bg,outline=None if main else (157,198,204,166))
   txt(x+w/2,y+h/2-1,label,18,ink if main else white,1 if main else 0,'mm')
  def logo(x,y):
   d.ellipse((x+6,y-14,x+22,y+2),gold)
   for j in (5,10):d.line([(x+i,y+j+1.7*sin(i*.36)) for i in range(30)],mint,2)
  if mode=='rooms':directory(self,d,txt,button,active)
  elif mode=='floorplan':floorplan(self,d,txt,button,active)
  elif mode in ('start','pause'):
   im.alpha_composite(self.gradient)
   logo(74,68);txt(121,67,'中国石油大学（华东）',20,white,1)
   txt(73,177,'T A N G D A O   B A Y     /     Q I N G D A O',14,mint,1)
   txt(60,248,'唐岛湾漫游' if mode=='start' else '漫游暂停',78,white,2)
   txt(76,305,'空间重构版    /    东西环廊    ·    三层中庭    ·    校园生活' if mode=='start' else '当前地点   /   '+(a.info()[0] if a.active else p.location()),18,white)
   button(76,330,205,44,'rooms','楼宇目录    /',True)
   if a.active:
    button(294,330,145,44,'floorplan','本层平面图')
    button(452,330,129,44,'leave','步行出楼')
   else:
    button(294,330,287,44,'highlights','精选空间    Y')
   button(76,385,205,55,'go','进入校园    →' if mode=='start' else '继续漫游    →',True)
   button(294,385,145,55,'flight','返回地面  F' if p.flying else '空中漫游  F')
   button(452,385,129,55,'map','校园地图')
   txt(77,474,'天气    9',16,white,1)
   for j,name in enumerate(WEATHER):
    button(174+139*j,455,129,38,('weather',j),name,self.weather==j)
   txt(77,510,'WASD 或方向键  移动     鼠标  转向     Shift  跑步     空格  跳跃',16,white)
   txt(77,533,'M  地图    F  飞行    Q / E  降升    L  楼名    H  界面    F11  全屏    Esc  暂停',16,muted)
   txt(77,554,'X 天空   9 天气   0 凤华路   C 观星   Z 实验室   G 楼门   U 公寓   K 摩天轮',13,mint)
   txt(77,593,'鼠标灵敏度',15,muted)
   button(174,576,36,34,'slower','−')
   txt(244,593,str(round(sens*50000))+'%',16,white,1,'mm')
   button(284,576,36,34,'faster','+')
   button(330,573,251,40,'sky','X   '+NAMES[self.env]+'   ›')
   button(76,629,130,43,'mute','声音已关' if mute else '声音已开')
   button(219,629,130,43,'quit','退出游戏')
   if self.quality:button(362,629,219,43,'quality','Shift+Y   '+('精细反射' if self.quality==2 else '流畅'))
   else:txt(367,650,'画质  ·  兼容模式',18,mint)
  elif mode=='map':
   d.rectangle((0,0,1280,720),(3,22,32,153))
   d.rounded_rectangle((31,30,1248,690),23,(10,44,55,253))
   txt(69,83,'唐岛湾校区',29,white,1)
   txt(370,87,'足迹  '+str(len(p.visits))+' / 32',15,gold,1,'rm')
   txt(71,143,['01   中轴与海岸','02   教学与文体','03   生活与场馆','04   楼馆与园林'][self.page],18,mint,1)
   txt(370,145,'数字键 1 – 8',14,muted,0,'rm')
   for j in range(8):
    i=self.page*8+j;name=SPOTS[i][0]
    y0=181+j*46;rect=(64,y0,376,y0+39)
    self.buttons.append((rect,i))
    if i==active:d.rounded_rectangle(rect,7,'#26616b')
    co=gold if i==active else (mint if i in p.visits else white)
    d.rounded_rectangle((74,y0+7,100,y0+32),5,co)
    txt(87,y0+19,str(j+1),15,ink,1,'mm');txt(117,y0+18,name,18,co)
    if i in p.visits:txt(363,y0+19,'已到访',13,mint,0,'rm')
   self.atlas.draw(im,p,self.page,active,self.buttons)
   txt(407,665,'滚轮缩放    拖动平移    右键飞往此处    点击编号步行抵达',14,muted)
   txt(1225,665,'示意图    © OpenStreetMap contributors · ODbL',12,muted,0,'rm')
   button(71,565,63,38,'prev','←')
   txt(221,585,'地点    '+str(self.page+1)+' / 4',16,white,0,'mm')
   button(306,565,63,38,'next','→')
   button(71,620,112,42,'back','返回  Esc')
   button(194,620,40,42,'minus','−')
   button(242,620,40,42,'plus','+')
   button(291,620,78,42,'center','全校')
  elif a.active:interior_hud(self,d,txt,status)
  elif p.flying:
   if p.labels:airlabels(im,p)
   if status:
    d.rounded_rectangle((25,87,294,124),10,(4,30,43,229))
    txt(42,105,status,16,white,1)
   d.rounded_rectangle((25,23,320,77),12,(4,35,49,220))
   logo(40,52);txt(82,49,'自由飞行',19,white,1)
   txt(177,49,str(round(p.eye))+' m',17,mint,1)
   txt(300,49,'× %.2g'%p.speed,16,gold,1,'rm')
   d.rounded_rectangle((1001,23,1255,77),12,(4,35,49,220))
   txt(1019,49,'M  地图     L  楼名     F  降落',16,white,1)
   d.ellipse((637,357,643,363),white,ink)
   d.rounded_rectangle((226,654,1054,697),10,(4,35,49,206))
   txt(640,675,'WASD  移动     E  上升     Q  下降     Shift  加速     滚轮  调速     X  天空     9  天气     C  观星     H  隐藏',16,white,0,'mm')
  else:
   d.rounded_rectangle((24,22,247,80),14,(5,33,44,207))
   logo(41,52);txt(83,50,p.location(),16 if len(p.location())>5 else 20,white,1)
   txt(228,51,['北','东北','东','东南','南','西南','西','西北'][key[-1]],15,mint,1,'rm')
   d.rounded_rectangle((1073,22,1256,70),13,(5,33,44,207))
   txt(1090,46,'M  地图',16,white,1);txt(1238,46,'足迹  '+str(len(p.visits))+'/32',15,mint,0,'rm')
   d.ellipse((637,357,643,363),(249,254,249,213),(9,35,39,190),1)
   if status:
    d.rounded_rectangle((24,88,24+max(77,len(status)*16+24),123),10,(5,33,44,205))
    txt(38,105,status,15,gold if len(status)>2 else mint,1)
   if a.nearest:
    d.rounded_rectangle((300,636,980,692),12,(4,32,44,233))
    txt(640,663,'Enter   进入 '+a.nearest['title']+'     ·     /  楼宇目录',18,mint,1,'mm')
   elif p.location()=='滨海大道':
    d.rounded_rectangle((401,639,879,690),12,(4,32,44,209))
    txt(640,663,'沿斑马线走过护栏缺口，就能到海边。',17,white,0,'mm')
   elif hint:
    d.rounded_rectangle((267,639,1013,690),12,(4,32,44,209))
    txt(640,663,'WASD 移动   鼠标转向   Y 精选   / 楼宇目录   Enter 进楼   F 飞行   X 天空   9 天气   Esc 暂停',17,white,0,'mm')
  if self.size!=im.size:im=im.resize(self.size,Image.Resampling.BILINEAR)
  return im.tobytes()

