from PIL import Image,ImageDraw,ImageFont
from navigation import LANDMARKS
import json
from pathlib import Path
out=Path('publish')
im=Image.open('data/plan.png').crop((540,710,4880,3800)).convert('RGB')
d=ImageDraw.Draw(im)
def font(n):return ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n)
occupied=[]
def place(t,x,y,sz,bg,fg,mode=0):
 u=round((1390+x)*2-540);v=round((1430-y)*2-710)
 if not 30<u<im.width-30 or not 22<v<im.height-26:return
 for fz in [sz,sz-4,sz-6]:
  f=font(fz);w=f.getlength(t)/2+11;h=fz*.65+4
  for dx,dy in [(0,0),(0,-21),(0,22),(-19,0),(24,0),(0,-42),(0,42),(48,0),(-48,0)]:
   a=u+dx;b=v+dy;l,r=a-w,a+w;k,j=b-h,b+h
   if l<8 or r>im.width-8 or j>im.height-10 or k<8:continue
   if any(ol<r+7 and l<orr+7 and ok<j+7 and k<oj+7 for ol,ok,orr,oj in occupied):continue
   occupied.append((l,k,r,j))
   d.rounded_rectangle((l,k,r,j),8,bg)
   d.text((a,b-2),t,font=f,anchor='mm',fill=fg)
   return
 print('skip',t)
for t,x,y,z,r in LANDMARKS:
 if t=='后勤服务大厅':place('后勤服务大厅',-179,153,20,'#12665c','#fff8e5');continue
 if t=='餐厅楼梯':place('楼梯',253,22,21,'#915731','#fff8e5');continue
 if t=='便利店':place('便利店',293,26,22,'#12665c','#fff8e5');continue
 if t in ['学生生活区','工科楼群','研究生公寓','实验楼群','综合实验楼','18、19号公寓']:continue

 if t=='求索园':x=112;y=282
 if t=='图书馆总馆':t='图书馆总馆 · 行政中心'
 place(t,x,y,32 if r==1 else 28,'#184752' if r==1 else '#eff3dc','#fffdf0' if r==1 else '#154450')
for t,x,y,kind in json.loads(Path('data/places.json').read_text('utf8')):
 if t in ['行政中心','研1号楼','研2号楼','研3号楼']:continue
 if kind==0:place(t,x,y,25,'#c6ebe5','#1b6164')
 else:place(t,x,y,26,'#fff5d6','#80532b')
canvas=Image.new('RGB',(im.width,im.height+250),'#123e42');canvas.paste(im,(0,156))
d=ImageDraw.Draw(canvas)
d.text((68,76),'中国石油大学（华东）   /   唐岛湾校区',font=font(66),anchor='lm',fill='#fffbea')
d.text((im.width-56,80),'室外漫游示意图      校园中轴向上  ↑',font=font(42),anchor='rm',fill='#b9e4d3')
d.text((62,im.height+202),'模型示意图，校外建筑为近似位置。仅供游戏漫游参考。',font=font(32),anchor='lm',fill='#fffdf0')
d.text((im.width-52,im.height+200),'© OpenStreetMap contributors    /    ODbL 1.0    /    openstreetmap.org/copyright',font=font(31),anchor='rm',fill='#bfe5dc')
canvas.save(out/'唐岛湾·生活区精修版地图.png')
canvas.thumbnail((1100,855));canvas.save('mapreview.jpg',quality=93)

