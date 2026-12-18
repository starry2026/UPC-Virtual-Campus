from PIL import Image, ImageDraw, ImageFont
from walk import shore
import numpy as np,json,math
from navigation import LANDMARKS
fp=json.load(open('footprints.json',encoding='utf8'))
s=2
im=Image.new('RGB',(2800*s,2220*s),'#e6e8df')
d=ImageDraw.Draw(im)
def xy(x,y):return(round((x+1390)*s),round((1430-y)*s))
def poly(b,c,co=None):d.polygon([xy(*p) for p in b],c,co,width=1)
def path(b,w,c):d.line([xy(*p)for p in b],fill=c,width=round(w*s),joint='curve')
def area(x,y,X,Y,c):d.rectangle([xy(x,Y),xy(X,y)],c)
poly(fp['bounds'],'#bfd8b7','#568973')
poly(fp['water'],'#82bdcb')
coast=[(x,shore(x)) for x in range(-1390,1411,3)]
poly([*coast,(1410,-820),(-1390,-820)],'#84c2ce')
path(coast,6,'#fdf5e0')
poly([(-1116,-276),(-687,-276)]+[(x,shore(x)+10)for x in range(-687,-1117,-3)],'#ded6c7')
d.ellipse([xy(-852,-288),xy(-820,-320)],'#97c4c6','#5c7378',width=3)
for x in [-164,144,322]:area(x-4,shore(x)-21,x+4,shore(x)+3,'#95775f')
for x,y,_,h,*_ in np.load('data/world.npz')['trees']:
 r=min(4,h*.29)
 d.ellipse([xy(x-r,y+r),xy(x+r,y-r)],'#90ba93')
for x,y,X,Y in [(-25,168,25,235),(-65,235,60,388),(230,583,343,650),(-42,-210,42,-178)]:area(x,y,X,Y,'#eddcc3')
for b,w in fp['lanes']:path(b,max(3,w+.9),'#fffef8' if w>5 else '#e9f1da')
for x in [-19,19]:path([(x,-208),(x,156)],12,'#fffef4')
for y in [-252,-228]:path([(-1390,y),(1410,y)],22,'#fffdf1')
for b in fp['sports']:poly(b,'#dd9673','#fff2d9')
for _,kind,x,y,w,h in fp['courts']:
 area(x-w/2,y-h/2,x+w/2,y+h/2,'#509d8b' if kind=='篮球' else '#79aea6' if kind=='排球' else '#5a8aa8')
 path([(x-w/2,y),(x+w/2,y)] if w<h else [(x,y-h/2),(x,y+h/2)],.55,'#fffbec')
for b in fp['parking']:poly(b,'#9cabb1','#e6ebe8')
for name,x,y,X,Y in fp['training']:area(x,y,X,Y,'#558d87')
for x,y,k in fp['machines']:area(x-.5,y-.5,x+.5,y+.5,'#fadd92')
for a,b in fp['fence']:path([a,b],.78,'#3f6961')
for x,y,X,Y in fp['stairs']:area(x,y,X,Y,'#ada899')
d.rounded_rectangle([xy(-150,687),xy(-78,531)],36*s,'#72a982','#f3f4db',2*s)
for n,b,h in fp['city']:poly(b,'#cec7be','#adaba8')
for b in fp['buildings']:
 x,y=np.mean(b,axis=0);c='#f5f2e5'
 if (x<-103 and 55<y<500 and not -310<x<-240) or (x>280 and -54<y<115):c='#fbdfbe'
 if y>525 and x<0:c='#afced0'
 if x>296 and 165<y<309:c='#e4f4c7'
 poly([(u+3,v-5)for u,v in b],'#7ca08b')
 poly(b,c,'#849993')
area(-43,-195,-17,-185,'#927159');area(17,-195,43,-185,'#927159')
for i in range(2):area(-16+i*21,-1,-4+i*21,12,'#ca9361')
# Add cartographic details where the original mesh consists of several wings.
area(64,66,125,91,'#c3dabc');area(64,-141,129,-89,'#c3dabc')
path([(0,24),(0,123)],17,'#85bb7d')
path([(274,204),(315,204),(335,204)],9,'#fffdfa')
for u in (297,309):path([(u,198),(u,210)],1.5,'#709376')
path([(328,201),(333,204),(328,207)],1.5,'#087679')
im.save('data/plan.png')
print('map',im.size)
from survey import blocks
more=[('长江西路',50,734,0),('漓江西路',-234,-248,0),('江山南路',-571,233,0),('珠江路',485,-70,0),('光华大道',0,83,0),('华东路',-285,160,0),('北油路',-51,512,0),('凤华路',-89,284,0),('荟萃路',-230,332,0),('黄河路',-485,148,0),('芳华路',-345,107,0),('黄山路',285,-205,0),('致远路',-193,-44,0),('博萃西路',159,470,0),('博翠东路',421,486,0),('海上嘉年华',-933,-304,0),('篮球场 ×8',-413,4,1),('篮球场 ×3',313,-71,1),('篮球场 ×4',-205,557,1),('排球场 ×6',-185,640,1),('基础实验楼 D 区',97,424,1),('行政中心',29,413,2),('体测中心',-41,609,2),('轮滑场',22,666,1),('网球场',192,625,1),('篮球场 ×15',98,619,1),('足球场',27,600,1)]
for i,(name,b,t) in enumerate(blocks):
 if i in (1,71,*range(17,34),*range(41,48),36,37,62,63):
  from shapely.geometry import Point
  p={1:Point(-167,78),71:Point(-169,132),41:Point(366,73),42:Point(358,23),43:Point(360,-32),27:Point(-119,362),28:Point(-118,282),31:Point(-119,202)}.get(i,b.representative_point())
  more.append(({36:'综合实验楼西区',37:'综合实验楼东区'}.get(i,name.replace('号学生公寓','号公寓').replace('研究生公寓','研').replace('工科楼','工科楼 ')),round(p.x),round(p.y),1 if i>40 else 2))
open('data/places.json','w',encoding='utf8').write(json.dumps(more,ensure_ascii=False))

