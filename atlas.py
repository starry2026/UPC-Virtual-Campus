from PIL import Image,ImageDraw,ImageFont
from navigation import LANDMARKS
from walk import D,SPOTS
from math import sin,cos
from functools import lru_cache
import json
@lru_cache(128)
def label(t,sz,bg,fg):
 f=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',sz)
 w=int(f.getlength(t)+14);h=sz+8
 im=Image.new('RGBA',(w,h))
 d=ImageDraw.Draw(im)
 d.rounded_rectangle((0,0,w-1,h-1),5,bg)
 d.text((w//2,h//2-1),t,fg,font=f,anchor='mm')
 return im
def clear(box,avoid,gap=3):
 l,t,r,b=box
 return all(x>r+gap or y>b+gap or u<l-gap or v<t-gap for x,y,u,v in avoid)
def airlabels(im,p):
 avoid=[];d=ImageDraw.Draw(im)
 for depth,name,x,y in sorted(p.projection()):
  if len(avoid)>=14:break
  text=label(name,15 if depth<360 else 14,(10,48,58,211),(255,254,239,255))
  left=x-text.width//2;top=y-25-text.height
  box=(left,top,left+text.width,y)
  if not clear(box,avoid,12):continue
  avoid.append(box)
  d.line((x,y-25,x,y),fill='#fffde7',width=2);d.ellipse((x-4,y-4,x+4,y+4),'#ffe39c','#184d52')
  im.alpha_composite(text,(left,top))
class Atlas:
 def __init__(self):
  self.im=Image.open(D/'plan.png');self.im.load()
  self.more=json.loads((D/'places.json').read_text('utf8'))
  self.reset();self.drag=None
 def reset(self):
  self.x=174;self.y=185;self.k=.485;self.drag=None
 def project(self,x,y):return (round(817+(x-self.x)*self.k),round(349+(self.y-y)*self.k))
 def inverse(self,x,y):return self.x+(x-817)/self.k,self.y+(349-y)/self.k
 def clamp(self):
  self.x=max(-1390+410/self.k,min(1410-410/self.k,self.x))
  self.y=max(-790+296/self.k,min(1430-296/self.k,self.y))
 def zoom(self,dz,pt=(817,349)):
  a,b=self.inverse(*pt);self.k=min(3.4,max(.299,self.k*1.37**dz))
  c,e=self.inverse(*pt);self.x+=a-c;self.y+=b-e;self.clamp()
 def pan(self,dx,dy):
  self.x-=dx/self.k;self.y+=dy/self.k;self.clamp()
 def inside(self,xy):return 407<=xy[0]<=1227 and 53<=xy[1]<=645
 def draw(self,im,p,page,active,buttons):
  x,y=self.inverse(407,53);X,Y=self.inverse(1227,645)
  box=((x+1390)*2,(1430-y)*2,(X+1390)*2,(1430-Y)*2)
  tile=self.im.transform((820,592),Image.Transform.EXTENT,box,resample=Image.Resampling.BILINEAR)
  im.paste(tile,(407,53));d=ImageDraw.Draw(im)
  avoid=[(414,59,584,94),(1074,592,1227,645)]
  rgb='#183f4b'
  u,v=self.project(p.x,p.y)
  points=[]
  for j in range(8):
   i=page*8+j;name,_,_,_,_,a,b=SPOTS[i]
   x,y=self.project(a,b)
   if not 423<x<1211 or not 69<y<629:continue
   if abs(u-x)<17 and abs(v-y)<20:x+=20
   rect=(x-13,y-13,x+13,y+13);buttons.append((rect,i))
   avoid.append(rect);points.append((i,x,y,name))
  if 417<u<1217 and 64<v<635:
   avoid.append((u-11,v-11,u+11,v+11))
   d.ellipse((u-8,v-8,u+8,v+8),'white',rgb,1)
   def vertex(t,r):return (u+sin(t+p.yaw)*r,v-cos(t+p.yaw)*r)
   d.polygon([vertex(0,14),vertex(2.2,8),vertex(3.1416,3),vertex(-2.2,8)],'#f46338',rgb)
  def put(name,x,y,co,fg,sz=13,mode=0):
   tag=label(name,sz,co,fg)
   w=tag.width;h=tag.height
   pos=[(x-w//2,y-h//2),(x+16,y-h//2),(x-w-16,y-h//2),(x-w//2,y+16),(x-w//2,y-h-16)]
   for l,t in (pos[1:] if mode else pos[:1]):
    r=l+w;b=t+h
    if l<412 or r>1221 or t<57 or b>638 or not clear((l,t,r,b),avoid,1):continue
    im.alpha_composite(tag,(int(l),int(t)));avoid.append((l,t,r,b));return(l,t,r,b)
  for i,x,y,name in sorted(points,key=lambda r:r[0]!=active):
   hot=i==active;co='#fbd28d' if hot else rgb
   d.ellipse((x-13,y-13,x+13,y+13),co,'white',2)
   tg=label(str(i%8+1),13,(0,0,0,0),rgb if hot else 'white')
   im.alpha_composite(tg,(x-tg.width//2,y-tg.height//2))
   hit=put(name,x,y,co,rgb if hot else '#fcf8e7',13,1)
   if hit:buttons.append((hit,i))
  for name,x,y,z,rank in sorted(LANDMARKS,key=lambda t:t[-1]):
   if any(r[3]==name for r in points) or (rank==2 and self.k<.38):continue
   if name in ['学生生活区','工科楼群','研究生公寓','实验楼群'] and self.k>1.12:continue
   hit=put(name,*self.project(x,y),(255,253,239,232),rgb,13 if rank==1 else 12)
   if hit:buttons.append((hit,('fly',x,y)))
  for name,x,y,typ in self.more:
   if typ==1 and self.k<.83:continue
   if typ==2 and self.k<1.3:continue
   if typ==0:put(name,*self.project(x,y),(213,238,231,235),'#256660',12)
   else:put(name,*self.project(x,y),(255,242,214,237),'#764722',12)
  d.rounded_rectangle((420,65,578,91),7,rgb)
  title=label('校北 ↑    '+str(round(100*self.k/.485))+'%    '+('飞行' if p.flying else '步行'),13,rgb,'white')
  im.alpha_composite(title,(427,67))
  span=200 if self.k<.74 else 100 if self.k<1.5 else 50
  d.line((1201-span*self.k,625,1201,625),rgb,3)
  im.alpha_composite(label(str(span)+' m',12,'#fcf8e7',rgb),(1145,599))

