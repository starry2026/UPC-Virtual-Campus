"""Campus directory and the interactive per-floor plan. Coordinates are schematic."""
from math import ceil,pi,sin,cos
WHITE='#f7fbfa';GOLD='#ffdc96';MINT='#aaefda';LIGHT='#c3dcdc';INK='#103944'
def box(d):
 d.rectangle((0,0,1280,720),(3,16,26,167))
 d.rounded_rectangle((39,28,1241,692),22,(8,36,49,248),outline=(86,132,143,150))
TOPICS=[('all','全部'),('class','教室'),('dining','食堂'),('library','图书馆'),('dorm','公寓'),('lab','实验楼'),('gym','场馆'),('street','校外')]
def highlights(a):
 return a.data.get('highlights',[])+a.data.get('districtViews',[])
def topic(a,b):
 if 'fly' in b:return 'street'
 kind=a.bld[b['b']]['kind']
 return 'gym' if kind=='pool' else kind
def items(h):
 a=h.room
 if h.group==6:
  selected=getattr(h,'tour_filter','all')
  return [b for b in highlights(a) if selected=='all' or topic(a,b)==selected]
 return [a.bld[i]for i in a.data['order']if a.bld[i]['group']==h.group]
def directory(h,d,txt,button,active):
 box(d);a=h.room
 txt(80,76,'楼宇漫游',30,WHITE,1)
 txt(262,76,'精选空间     /     选择下方分类，直接到达室内或街区' if h.group==6 else '唐岛湾校区     /     '+str(len(a.bld))+' 处楼宇与附属空间',17,LIGHT)
 button(1040,54,155,44,'backrooms','返回   Esc')
 for x,j in enumerate([6,0,1,2,3,4,5]):
  name='精选空间' if j==6 else a.data['groups'][j]
  button(80+161*x,124,151,43,('group',j),name,j==h.group)
 options=items(h);pages=ceil(len(options)/12);page=h.roompage%pages
 for j,b in enumerate(options[page*12:page*12+12]):
  row=j%6;col=j//6;x=80+568*col;y=186+66*row
  if h.group==6:
   key=('spot',highlights(a).index(b));r=(x,y,x+552,y+57)
   d.rounded_rectangle(r,9,'#2b6670' if active==key else '#164050',outline=MINT if active==key else '#386270')
   txt(x+16,y+17,b['name'],17,WHITE,1)
   txt(x+16,y+40,'校外   ·   '+b['caption'] if 'fly' in b else a.bld[b['b']]['name']+'   '+(a.bld[b['b']]['floorNames'][b['f']] if 'floorNames' in a.bld[b['b']] else str(1+b['f'])+'F')+'   ·   '+b['caption'],13,LIGHT)
   txt(x+515,y+27,'→',24,MINT,0,'mm')
   h.buttons.append((r,key))
   continue
  i=b['id'];r=(x,y,x+552,y+57)
  key=('visit',i);at=('outside',i)
  focus=active in (key,at,('sleep',i));selected=a.active and i==a.b['id']
  color='#275c66'if focus else '#184251'
  d.rounded_rectangle(r,9,color,outline=MINT if selected else '#36606b')
  txt(x+17,y+17,b['name'],17 if len(b['name'])<14 else 15,WHITE,1)
  total=sum(len(a.plans[t]['rooms'])for t in b['levels'])
  s='  ·  '+str(total)+' 个可选位置' if total else ''
  if b['kind']=='dorm':s='  ·  '+str(sum(sum(r[4]=='dorm'for r in a.plans[t]['rooms'])for t in b['levels']))+' 间寝室'
  txt(x+17,y+41,str(b['floors'])+' 层  ·  '+str(len(b['doors']))+' 处入口'+s,13,LIGHT)
  if b['kind']=='dorm':
   button(x+296,y+9,81,39,('sleep',i),'寝室',False)
  button(x+384,y+9,71,39,at,'门口')
  button(x+462,y+9,80,39,key,'进入',True)
  h.buttons.append((r,key))
 if h.group==6:
  for j,(key,title) in enumerate(TOPICS):
   button(80+106*j,616,98,40,('filter',key),title,key==getattr(h,'tour_filter','all'))
 else:txt(80,636,'房型与楼层为漫游模拟布局。沿门直行即可进出，靠近楼门按 Enter 自动步入，室内按 Enter 查看楼层图。',15,LIGHT)
 if pages>1:
  button(951,616,58,40,'roomprev','←');txt(1074,636,str(page+1)+'  /  '+str(pages),16,WHITE,1,'mm')
  button(1138,616,58,40,'roomnext','→')
def floorplan(h,d,txt,button,active):
 a=h.room;p=a.plan
 box(d)
 b=a.b;floor=a.floor+1+b.get('offset',0)
 txt(80,79,b['name'],27,WHITE,1)
 txt(80,123,(b['floorNames'][a.floor] if 'floorNames' in b else '第 '+str(floor)+' 层')+'    /    示意平面图',19,MINT,1)
 txt(80,161,'可点击分区直达。绿色的「出」标记通向室外，棕色标记通向楼梯。' if p.get('open') else '选择房间即可抵达门内。带箭头的圆点是当前位置。',15,LIGHT)
 button(816,56,159,43,'rooms','楼宇目录   /')
 button(992,56,197,43,'backrooms','继续漫游    Esc',True)
 if b['floors']>1:
  button(912,123,129,40,'downfloor','下一层  ↓')
  button(1058,123,131,40,'upfloor','上一层  ↑')
 l=90;r=1190;w=r-l;t=212;y=369;v=526
 if not p.get('open'):d.rounded_rectangle((l-5,t-5,r+5,v+5),12,'#0e2d39',outline='#68888f')
 sx=w/p['L'];sy=(v-t)/p['D']
 if p.get('open'):
  from floor_map import draw_map
  X,Y=draw_map(h,d,txt,button,active)
 elif p['hall']:
  d.rectangle((l,y-40,r,y+40),'#305362')
  txt(640,y,'走    廊',16,'#a8c7cd',1,'mm')
  n=round(p['L']/p['W']);dx=(w-2)/n
  for s in(-1,1):
   t0,t1=(t,y-42) if s==1 else(y+42,v)
   for j in range(n):
    x=l+1+dx*j;cx=(j+.5)*p['W']-p['L']/2
    cell=(x+1,t0,x+dx-1,t1)
    room=next((row for row in p['rooms'] if row[3]==s and abs(row[1]-cx)<.17),None)
    if room:
     key=('room',room[0]);special=room[4]in ('wash','shower','food','office','reading','meeting')
     name=str(floor*100+room[0]);col='#24626b' if not special else '#546287'
     focus=room==a.current()
    elif abs(p['stair'][0]-cx)<.17 and p['stair'][1]==s:
     key='stairs';name='楼梯';col='#855f38';focus=a.flight!=None
    else:
     gate=next((e[0]for e in p['exits']if abs(e[1]-cx)<.17 and e[4]==s),None)
     key=('exit',gate) if gate!=None else ('hall',j,s)
     name='出口'if gate!=None else '前台';col='#397256'if gate!=None else '#44758a';focus=False
    h.buttons.append((cell,key))
    d.rounded_rectangle(cell,3,'#347f8c' if key==active else col,outline=GOLD if focus or key==active else None,width=2)
    pad=14 if dx<60 else 17
    if len(name)>=4 and dx<41:pad=11
    if not room and dx<46:pad=12
    txt(x+dx*.5,(t0+t1)*.5-(13 if dx>64 and room else 0),name,pad,WHITE,1,'mm')
    if room and (dx>64 or room[4]=='dorm'):
     txt(x+dx*.5,(t0+t1)*.5+(16 if dx>64 else 26),a.title(room).split(' · ')[0],12 if dx>42 else 10,LIGHT,0,'mm')
    yy=t1 if s>0 else t0
    d.line((x+dx*.37,yy,x+dx*.63,yy),MINT,3)
  for e,x0,y0,nx,ny in p['exits']:
   if nx:
    x=l+31 if nx<0 else r-31
    h.buttons.append(((x-31,y-28,x+31,y+28),('exit',e)))
    txt(x,y,'出口',14,MINT,1,'mm')
  X=640+a.x*sx;Y=y-min(1.,abs(a.y)/p['hall'])*40*(1 if a.y>=0 else -1)
  if abs(a.y)>p['hall']:Y-=117*(abs(a.y)-p['hall'])/(p['D']/2-p['hall'])*(1 if a.y>=0 else -1)
 else:
  d.rounded_rectangle((l,t,r,v),8,'#214d5e')
  txt(640,266,a.data['labels'].get(b['kind'],'大厅'),23,WHITE,1,'mm')
  X=640+a.x*sx;Y=y-a.y*sy
  for e,x0,y0,nx,ny in p['exits']:
   u=640+x0*sx-46*nx;v0=y-y0*sy+24*ny
   button(u-41,v0-19,82,38,('exit',e),'出口')
 d.ellipse((X-9,Y-9,X+9,Y+9),GOLD,INK,2)
 ang=a.yaw
 d.polygon([(X+sin(ang+u)*s,Y-cos(ang+u)*s)for u,s in ((-.48,10),(0,19),(.48,10))],GOLD)
 t='当前    '+a.info()[1]
 if isinstance(active,tuple)and active[0]=='room':
  dest=next((v for v in p['rooms'] if v[0]==active[1]),None)
  if dest:t='前往    '+a.display(dest)
 if not p.get('open'):txt(83,572,t,18,GOLD,1)
 if p['rooms']:txt(82,642,'[  ]   切换位置      PgUp / PgDn   切换楼层      也可以沿楼梯步行上下楼',16,LIGHT)
 else:txt(82,642,'WASD  移动    鼠标  环顾    H  隐藏界面',16,LIGHT)
 button(992,618,199,43,'leave','步行出楼    ←')
def interior_hud(h,d,txt,status):
 a=h.room
 name,desc=a.info();top=name+'    ·    '+desc
 width=54+sum(17 if ord(c)>255 else 10 for c in top)
 d.rounded_rectangle((23,23,23+width,73),12,(4,32,43,212))
 txt(45,48,top,17,WHITE,1)
 if status:
  d.rounded_rectangle((23,83,339,122),10,(4,32,43,201))
  txt(43,102,status,15,GOLD,1)
 d.rounded_rectangle((1001,23,1257,73),12,(4,32,43,212))
 txt(1129,48,'Enter   楼层图     /   楼宇目录',15,MINT,1,'mm')
 d.ellipse((638,358,642,362),WHITE,INK)
 if a.plan['rooms']:
  hint='WASD  移动       [  ]  换位置       '+('PgUp / PgDn  换层       ' if a.b['floors']>1 else '')+'Backspace  步行出楼       H  隐藏'
 else:
  hint='WASD  移动       鼠标  转向       Backspace  步行出楼       H  隐藏'
  if a.b['floors']>1:hint='WASD  移动       PgUp / PgDn  换层       Backspace  步行出楼       H  隐藏'
 d.rounded_rectangle((267,650,1013,695),12,(4,32,44,200))
 txt(640,672,hint,16,WHITE,0,'mm')

