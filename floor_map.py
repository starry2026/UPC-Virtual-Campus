"""Interactive metric floor plans for the desktop viewer."""
from math import *
WHITE='#f7fbfa';GOLD='#ffdc96';MINT='#aaefda';LIGHT='#c3dcdc';INK='#103944'
def draw_map(h,d,txt,button,active):
 a=h.room;p=a.plan;current=a.current()
 l,b,r,t=p.get('bounds',(-p['L']/2,-p['D']/2,p['L']/2,p['D']/2))
 scale=min(646/(r-l),335/(t-b))
 def at(x,y):return 426+(x-(l+r)/2)*scale,390-(y-(t+b)/2)*scale
 d.rounded_rectangle((81,193,771,590),12,'#0d2c3a',outline='#3f6572')
 pts=[at(*v)for v in p['outline']]
 d.polygon(pts,fill='#244b5a')
 def rect(v,fill):
  u,v0,x,y=v[:4];u,v0,x,y=max(l,u),max(b,v0),min(x,r),min(y,t)
  if u<x and v0<y:d.rectangle((*at(u,y),*at(x,v0)),fill)
 for item in p['blocks']:
  u,v,x,y=item
  if (x-u)*(y-v)>79:rect(item,'#112f3d')
  elif max(x-u,y-v)>1.75:rect(item,'#597e86')
  else:rect(item,'#486a76')
 for loop in p.get('courtyards',[]):d.polygon([at(*point)for point in loop],fill='#0d2c3a',outline='#7496a1')
 d.line(pts+[pts[0]],'#89b6bf',2)
 dist=10 if scale<8 else 5
 d.line((103,569,103+dist*scale,569),MINT,2)
 txt(111+dist*scale,568,str(dist)+' m',12,MINT)
 txt(753,569,'平面示意   ·   尺寸为模型估算',13,LIGHT,0,'rm')
 if p['stair']:
  core,s,_,_,w,dep=p['stair'];y0=p['hall']*s
  u,v=at(core,y0+dep*.5*s)
  d.rounded_rectangle((u-11,v-10,u+11,v+10),4,'#97633c')
  for j in range(3):d.line((u-6+j*4,v+5-j*4,u-2+j*4,v+5-j*4,u-2+j*4,v+1-j*4),WHITE,2)
  h.buttons.append(((u-13,v-12,u+13,v+12),'stairs'))
 for e,x,y,n,m in p['exits']:
  u,v=at(x,y);u-=8*n;v+=8*m
  cell=(u-13,v-10,u+13,v+10)
  d.rounded_rectangle(cell,4,'#4e9a80')
  txt(u,v,'出',13,WHITE,1,'mm')
  h.buttons.append((cell,('exit',e)))
 total=len(p['rooms']);cols=2 if total>7 else 1
 width=201 if cols==2 else 405
 rows=ceil(total/cols)
 dy=min(49.,325./rows)
 txt(796,203,p['story'],17,WHITE,1)
 for i,(row,ar) in enumerate(zip(p['rooms'],p['areas'])):
  n=row[0];key=('room',n);select=current==row;hot=active==key
  x,y=at(*ar[4:6]);label=p['titles'][str(n)]
  if p.get('sectors'):
   cx,cy,c,s,w,z,_=p['sectors'][str(n)]
   poly=[at(cx+c*u-s*v,cy+s*u+c*v)for u,v in ((-w,z),(w,z),(w,-z),(-w,-z))]
   x,y=at(cx,cy)
  else:
   u,v,w,z=ar[:4];poly=[at(u,v),at(w,v),at(w,z),at(u,z)]
   if p.get('court') or a.b['kind']=='class':x,y=at((u+w)/2,(v+z)/2)
   elif a.b['kind']=='dining' and row[4]!='return':x,y=at((u+w)/2,(v+z)/2)
  if str(n) in p.get('zoneShapes',{}):poly=[at(*pt)for pt in p['zoneShapes'][str(n)]]
  if hot or select:d.line(poly+[poly[0]],GOLD if select else MINT,2)
  col='#1d7980'if not (select or hot)else GOLD if select else MINT
  d.ellipse((x-10,y-10,x+10,y+10),col,WHITE if not select else INK,1)
  txt(x,y,str(n),12,INK if hot or select else WHITE,1,'mm')
  h.buttons.append(((x-11,y-11,x+11,y+11),key))
  if p.get('court'):label=label.replace(' · 独卫','').replace('人间 · ','人 ').replace('人间','人')
  tx=795+(i//rows)*(width+5);ty=228+(i%rows)*dy
  cell=(tx,ty,tx+width-2,ty+dy-5)
  d.rounded_rectangle(cell,7,'#35737c'if hot else '#19434f',outline=GOLD if select else '#37616b')
  txt(tx+10,ty+(dy-5)/2,str(n).zfill(2),13,GOLD if select else MINT,1)
  txt(tx+38,ty+(dy-5)/2,label,12 if p.get('court') else 13 if cols>1 and len(label)>11 else 15,WHITE,1)
  h.buttons.append((cell,key))
 txt(795,568,'金色箭头为当前位置。选择编号或名称即可到达。',14,LIGHT)
 return at(a.x,a.y)

