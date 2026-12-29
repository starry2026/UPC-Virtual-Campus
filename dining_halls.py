"""Four continuous dining floorsets. All tables, queuing rails and islands
are freestanding pieces; there is no modular wall between the serving lines."""
from campus_spaces import *
from dining_detail import globes,divider,round_table,booth_set,advert

MENU={
 3:[('大众快餐','营养套餐','手工水饺','面点','特色炒菜','自选快餐'),('风味小吃','铁板饭','汤面','砂锅','地方小炒','石锅拌饭'),('夜宵','烤肉拌饭','香锅','果饮','风味面','小炒')],
 4:[('早餐面点','玉兰烘焙','家常菜','营养套餐','米线','粥铺'),('饺子','米粉','小炒','手擀面','烩面','烤盘饭'),('职工餐厅','自助取餐','时蔬','精品小炒','刀削面','煲仔饭')],
 9:[('早饭','盖浇饭','面食','麻辣香锅','特色小吃','汤粥'),('民族餐厅','牛肉面','风味炒饭','特色面点','手抓饭','汤面')],
 12:[('冷菜','热菜','面点','水果','饮品'),('熟食','汤品','凉菜','热菜','果饮')]}
PALETTE={3:('ae5935','b67855','42837e','ddb170'),4:('216763','bc8350','56886e','e1bb64'),9:('2b5a70','bc7751','417f8b','d7ae69'),12:('855638','c49163','926340','d8c6a4')}
def seat(k,x,y,s,c,kind=0):
 # bentwood chair with X-back, or dining banquette
 k.b(x,y,.409,.431,.43,.061,c,WOOD)
 for h in (-1,1):
  k.b(x+h*.168,y+s*.17,.017,.034,.038,.816,c,METAL)
  k.b(x+h*.172,y-s*.156,.014,.035,.035,.412,c,METAL)
 k.b(x,y+s*.17,.794,.456,.051,.073,c,WOOD)
 for j in (-1,1):k.b(x,y+s*.16,.468,.033,.032,.473,c,WOOD,j*pi/2,.774)
 k.inc('seats')
def meal(k,x,y,seed):
 k.b(x,y,.772,.369,.286,.023,'628b8c' if seed%2 else '87979b',PAINT)
 for j in (-1,1):
  k.post(x+j*.083,y,.793,.071,.037,'eee7ce',TILE)
  k.post(x+j*.083,y,.828,.063,.019,'f1eeda' if j<0 else ('a65a36','b1803c','739448')[seed%3],RUG)
 for i in range(2):k.b(x,y-.104+.014*i,.793,.212,.007,.009,'6d482e',WOOD)
 k.post(x+.24,y+.078,.77,.04,.134,'c4c0a6',STEEL)
def dining_set(group,seed,kind):
 k=Kit('餐桌 · '+kind);accent,wood,c1,c2=PALETTE[group]
 c=('f2e8d3',c1,'829776',c2,'515754')[seed%5]
 if group==3:c=('f0e5d3','64a99a','78a9bd','dbb34e','525759')[seed%5]
 table(k,0,0,1.458,.769,.77,wood if seed%3 else 'd6b17f')
 for s in (-1,1):
  if kind=='卡座' and s>0:
   k.b(0,.748,.0,1.614,.579,.399,wood,WOOD)
   k.b(0,.708,.394,1.628,.617,.097,c1,CLOTH)
   k.b(0,.961,.476,1.63,.144,.614,c1,CLOTH)
   for i in range(6):k.b((i-2.5)*.267,.872,.514,.251,.053,.541,c1,CLOTH)
   k.b(0,.968,1.082,1.655,.171,.048,wood,WOOD);k.inc('seats',2)
  else:
   for a in (-1,1):seat(k,a*.366,s*.665,s,c if a*s>0 or group!=3 else ('83aeaa','e8ca63','e8e1d2','6589a7','88be8c')[seed%5])
 if seed%3==0:meal(k,-.309,-.04,seed)
 if seed%3==1:
  k.b(.044,0,.771,.164,.111,.095,'e0d9c9',TILE)
  k.b(.044,0,.858,.021,.078,.066,'fcfaf2',CLOTH,.42)
 k.stop(0,0,1.598,2.061 if kind=='卡座' else 1.761)
 return k
def service(group,label,hue):
 k=Kit('档口 · '+label);c,wood,_,_=PALETTE[group];w=3.91
 # Continuous servery worktop, rice trays, pickup ledge, terminal, hood and header.
 k.b(0,.957,0,w,1.18,2.936,'e5e2d9',TILE)
 k.b(0,.218,.809,w,.447,.059,'b9c3c0',STEEL)
 k.b(0,.244,1.742,w,.521,.131,'6e8383',STEEL)
 for s in (-1,1):
  k.b(s*1.911,-.206,.008,.101,1.355,2.874,'c1cbc9',METAL)
  k.b(s*1.677,-.16,.856,.34,.514,.338,'939f9c',STEEL)
  k.b(s*1.677,-.23,1.197,.365,.522,.035,'dce0df',METAL)
 k.b(0,-.982,0,w,.823,.871,wood,WOOD)
 k.b(0,-1.418,.039,w,.047,.151,'666155',METAL)
 for j in range(13):k.b((j-6)*.293,-1.412,.212,.029,.032,.589,'dfbb86',WOOD)
 k.b(0,-.986,.855,w+.04,.989,.097,'e7e6dc',STONE)
 k.b(0,-1.449,1.288,w,.025,.381,'b1c8bd',GLAZE)
 for j in (-1,1):k.post(j*1.834,-1.413,.944,.023,.902,EDGE,STEEL)
 k.b(0,-1.317,1.723,w,.316,.063,EDGE,STEEL)
 k.b(0,-1.314,1.698,w-.164,.079,.029,'ffdf98',LIGHT)
 for j in range(6):
  x=(j-2.5)*.501
  k.b(x,-.962,.954,.466,.414,.075,'b6c2c0',STEEL)
  k.b(x,-.965,1.03,.405,.369,.019,('88a24d','bc7542','deae4d','668640','d4774a','e1d4a4')[(j+hue)%6],RUG)
  k.bar((x,-1,1.054),(x+.073,-.653,1.135),.019,'b0b0b0')
 for j in (-1,1):
  k.post(1.661*j,-1.229,.938,.024,.381,FRAME)
  k.b(1.661*j,-1.267,1.303,.245,.087,.184,INK,METAL,pitch=-.26)
  k.b(1.661*j,-1.319,1.345,.189,.019,.125,'5eacb4',SCREEN,pitch=-.26)
 k.b(0,-.726,2.128,w,1.601,.831,c,PAINT)
 k.b(0,-1.542,2.168,w-.094,.023,.69,'273635' if hue%3==0 else c,PAINT)
 k.sign(0,-1.563,2.53,min(2.45,len(label)*.411),.421,label,CHALK)
 k.b(0,-1.565,2.084,w-.036,.037,.052,'ffde89',LIGHT)
 advert(k,group,hue,c)
 k.stop(0,-.006,w,2.923);k.inc('windows')
 return k

def buffet(group,seed):
 k=Kit('取餐岛 · 弧端');wood=PALETTE[group][1]
 k.b(0,0,0,5.478,1.561,.927,wood,WOOD)
 k.b(0,0,.913,5.501,1.78,.11,'e7d4b2',STONE)
 for s in (-1,1):
  k.post(2.73*s,0,0,.781,.918,wood,WOOD)
  k.post(2.73*s,0,.915,.889,.109,'e7d4b2',STONE)
  for j in range(5):k.post(2.955*s,0,1.024+j*.024,.151,.028,'f7f6f1',TILE)
  for i in range(6):
   x=(i-2.5)*.833
   k.b(x,s*.417,1.023,.723,.586,.083,'bdc4bb',STEEL)
   k.b(x,s*.417,1.105,.648,.492,.027,('c58540','6f974a','9f5338','e5d197')[(i+seed)%4],RUG)
   if (i+seed)%3==0:
    k.post(x,s*.414,1.128,.263,.148,'cdd5d4',STEEL)
    k.b(x,s*.414,1.269,.136,.031,.061,INK,METAL)
   else:
    for j in range(5):k.post(x+.105*(j-2),s*.441+.113*sin(3.8*j),1.128,.068,.042,('e8c474','9cab68','c56841')[(j+i)%3],CLOTH)
   k.b(x,.793*s,.181,.421,.014,.49,'574535',PAINT)
   for u in range(5):k.post(x,.766*s,.195+.041*u,.164,.031,'e5e2d5',TILE)
  k.post(2.384*s,.017,1.024,.034,.847,FRAME)
  k.b(0,s*.318,1.682,4.94,.636,.031,'a5b9b5',GLAZE,pitch=-.254*s)
 k.b(0,0,1.825,5.112,.268,.081,wood,WOOD)
 k.stop(0,0,7.18,1.78);k.inc('islands')
 return k

def recycle(group):
 k=Kit('餐盘回收');c=PALETTE[group][0]
 k.b(0,0,0,2.418,.788,.949,'9ca7aa',STEEL)
 for i,label in enumerate(('餐具','餐盘','残食')):
  x=(i-1)*.796
  k.b(x,0,.945,.619,.493,.016,'333e40',METAL)
  k.tag(x,-.407,.564,.521,.206,label,c)
  k.b(x,0,1.269,.703,.059,.038,EDGE,METAL)
 for s in (-1,1):k.post(1.149*s,.284,.948,.033,1.07,FRAME)
 k.tag(0,.281,1.886,2.416,.336,'餐具回收',c)
 k.stop(0,0,2.417,.788);k.inc('returns')
 return k

def event_stage(H):
 k=Kit('荟萃 · 舞台')
 k.b(0,0,0,10.59,4.71,.32,'b57345',WOODFLOOR)
 k.b(0,2.18,.315,10.61,.329,H-.48,'273436',PAINT)
 k.b(0,1.981,.73,6.98,.116,2.48,'316068',SCREEN)
 k.sign(0,1.908,2.292,4.473,.532,'荟萃  ·  青春舞台','ffe6b6')
 k.sign(0,1.904,1.518,3.675,.193,'TANGDAOWAN    CAMPUS',CHALK)
 for s in (-1,1):
  for i in range(8):k.b(s*(3.627+.216*i),1.821+.034*(i%2),.32,.241,.183,H-.49,('9f3d39','833434')[i%2],CLOTH)
  k.b(4.427*s,.47,.32,.683,.608,1.443,'273338',METAL)
  for z in (.709,1.366):k.b(4.427*s,.156,z-.027,.495,.495,.054,'191f22',METAL,pitch=pi/2,cyl=1)
  light(k,s*2.88,-.952,H-.129,2.236,.232)
 k.post(0,-.664,.319,.042,1.312,INK);k.bar((-.11,-.39,1.712),(.02,-.804,1.634),.055,INK)
 k.b(0,-2.49,0,10.6,.314,.161,'bb864a',WOOD)
 k.stop(0,0,10.6,5.214);return k

def lantern(k,x,y,H):
 k.post(x,y,2.61,.018,H-2.69,'423b35')
 k.post(x,y,2.494,.219,.145,'364546')
 k.post(x,y,2.463,.188,.047,'ffda99',LIGHT)

def refectory(api,j):
 b=api.b;bid=b['id'];H=b['h'];accent,wood,c1,c2=PALETTE[bid]
 if bid==4:b['base'][:2]=[-166.7,453.72]
 X,Y={3:([60.52,60.57,54.53][j],30.907),4:(45.97,32.),9:(35.49,29.),12:(51.11,12.448)}[bid]
 A=2.12;core=47.84 if bid==3 else X-6.54
 f=Floor(api,j,2*X,2*Y,A,core);k=f.shell;p=f.p
 f.standard_exits();f.perimeter(style=0);f.slabs(c='d8d0bf' if bid!=9 else 'c6c7bb')
 names={3:('大众餐厅','风味餐厅','夜宵与活动舞台'),4:('早餐与大众餐厅','风味与休读','西侧教工餐厅 · 东侧学生餐厅'),9:('大众与风味','民族餐厅'),12:('自助取餐','自助就餐')}
 p['story']=names[bid][j]
 # Preserve an unobstructed cross aisle from each long-wall entrance to y=0.
 gates=[(x,m) for _,x,_,n,m in p['exits'] if m]
 def clear(x,h,s):
  return abs(x)+h<X-3.34 and not any(abs(x-u)<h+1.79 and s==m for u,m in gates)
 for s in (-1,1):
  k.b(0,1.441*s,.002,2*X-.234,.075,.006,'968270',STONE)
  k.b(0,1.596*s,.003,2*X-.234,.024,.006,'b68e54',METAL)
 # Structural columns, piers and trusses. The dining furniture sits in the bays.
 nx=max(5,int((2*X-8.)/8.68));bay=(2*X-8)/nx
 for u in range(nx+1):
  x=-X+4+u*bay
  if abs(core-x)<3.43:continue
  k.b(x,0,H-.446,.49,2*Y-.2,.313,'e8e5db',PLASTER)
  for s in (-1,1):
   for yy in ([2.382,11.583,20.98] if Y>20 else [2.382]):
    if yy>Y-4 or not clear(x,.417,s):continue
    pillar(k,x,yy*s,H,'ede2cf',wood,bid==3)
    if (u+1)%3==0 and yy<3:k.b(x,yy*s,1.189,.634,.641,.151,accent,METAL,cyl=int(bid==3))
 for i in range(nx):
  x=-X+4+(i+.5)*bay
  light(k,x,0,H-.151,2.716,.34)
  if i%3==1:way(k,x,.05,H,'取餐区   ↑    就餐区',accent,0,3.24,2.82)
  for s in (-1,1):
   if s==1 and abs(x-core)<3.61:continue
   for v in range(ceil((Y-3)/5.25)):
    yy=3.145+5.25*v
    if yy>Y-1:continue
    for a in (-1,1):light(k,x+a*bay*.229,s*yy,H-.151,2.353,.281)
    if (i+v)%4==2:
     k.b(x,yy*s,H-.191,1.065,1.065,.056,'bfc5be',METAL)
     for h in range(7):k.b(x,(yy+.101*(h-3))*s,H-.204,.77,.048,.021,'616b69',METAL)
 if bid==3:
  # Dark open ceiling grids, cream ring beams and a row of globe pendants.
  for s in (-1,1):
   for t in range(int((Y-3)*1.93)):k.b(0,s*(2.569+.51*t),H-.237,X*2-.236,.039,.077,'767366',METAL)
  for i in range(int(2*X/.54)):k.b(-X+.23+i*.54,0,H-.23,.043,2*Y-.45,.08,'79776c',METAL)
  for i in range(32):
   a=tau*i/32
   k.b(16.3*cos(a),10.3*sin(a),H-.494,hypot(16.3*sin(a),10.3*cos(a))*.206,1.36,.311,'fff1d9',PLASTER,atan2(10.3*cos(a),-16.3*sin(a)))
 if bid==4:
  for xx in (-X*.58,X*.51):
   slats(k,xx,0,H-.295,5.2,Y*2-.38,24,wood)
 if bid==9:
  for s in (-1,1):
   for i in range(nx):
    x=-X+4+(i+.5)*bay
    coffer(k,x,11.48*s,H,7.13,9.37)
 # Continuous kitchen edge, broken only at the requested exits. Serving windows are numbered.
 menu=MENU[bid][j];num=0
 if bid!=12:
  span=3.948;n=int((2*X-10)/span)
  for i in range(n):
   x=(i-(n-1)/2)*span
   if not clear(x,1.96,1):continue
   label=menu[min(len(menu)-1,int(i*len(menu)/n))] if bid==4 and j==2 else menu[(i+j)%len(menu)]
   f.add(service,bid,label,i%3,x=x,y=Y-3.39)
   num+=1;k.tag(x-1.604,Y-4.989,2.521,.439,.366,str(num).zfill(2),'f5dea6',INK)
   k.b(x,Y-7.48,.008,.103,2.62,.006,'c09e69',RUG)
   if i%2:
    for u in (-1,1):k.post(x-1.78,Y-7.13+u*.981,.002,.041,.892,FRAME)
    k.b(x-1.78,Y-7.13,.837,.043,1.962,.065,accent,CLOTH);k.stop(x-1.78,Y-7.13,.078,2.062)
  for i in range(3):
   xx=(i-1)*(2*X-10)/3
   if clear(xx,1.,1):way(k,xx,Y-10.244,H,'排队取餐    ORDER',accent,w=3.76)
 if bid==12:
  for i,x in enumerate((-38,-24,-10,4,18,32)):
   if not clear(x,3.64,1):continue
   f.add(buffet,bid,i%3,x=x,y=6.69)
   way(k,x,6.61,H,menu[i%5]+'    自助取餐',accent,w=3.5)
   slats(k,x,6.65,H-.296,7.46,2.52,22,wood)
 # Rooms on the floor map are actual destinations in the same continuous hall.
 stage=bid==3 and j==2
 if stage:f.add(event_stage,H,x=0,y=-Y+2.57,r=pi)
 for s in (-1,1):
  for i in range(nx):
   x=-X+4+(i+.5)*bay
   if s>0 and abs(x-core)<bay/2+2.97:continue
   if s==1 and bid==12:continue
   ys=[4.763,8.164,13.964,17.35,23.233,26.725]
   for row,yy in enumerate(ys):
    if yy>Y-(11.4 if s>0 else 2.33):continue
    if s<0 and stage and abs(x)<10.55 and yy>19.2:continue
    if s==-1 and bid==4 and j and i==nx-2 and yy>12.3:continue
    if s==-1 and i%3==0 and row in (2,5) and yy+1.86<Y:
     if clear(x,3.659,s):
      f.add(buffet,bid,(j+i)%3,x=x,y=yy*s)
      for a in (-1,0,1):lantern(k,x+a*1.941,yy*s,H)
     continue
    full=clear(x,3.512,s)
    if full and s<0 and bid==9 and row in (1,3) and (i+j)%2:
     for a in (-1,1):
      f.add(round_table,(j+i)%3,wood,c1,c2,x=x+1.924*a,y=yy*s)
      f.add(globes,H,1.693,2,1,x=x+1.924*a,y=yy*s)
     continue
    if full and s<0 and ((bid==12 and row==1) or (bid==4 and row==5 and i%2)):
     f.add(booth_set,j,wood,c1,c2,x=x,y=yy*s,r=pi)
     f.add(globes,H,6.281,5,1,x=x,y=yy*s)
     continue
    if full and row in (1,4) and (i+j)%3==0:
     f.add(divider,H,6.572,wood,'7c9648',x=x,y=s*(yy+1.29))
    if full and bid==3 and row in (0,2,3,5) and yy+1.492<Y:
     f.add(globes,H,6.761,4 if i%2 else 5,i%3,x=x,y=s*yy)
    if full and bid==4 and row in (0,3)and i%2:
     f.add(globes,H,6.167,3,1,x=x,y=s*yy)
    for j1 in (-1,0,1):
     xx=x+j1*2.534
     if not clear(xx,.891,s):continue
     booth=row in (1,4) and (i+j)%3==0
     f.add(dining_set,bid,(i*7+row+j+j1)%5,'卡座' if booth else '餐桌',x=xx,y=s*yy,r=pi if s<0 else 0)
     if booth:lantern(k,xx,s*yy,H)
  # Recycling and water fill flank the public aisle, away from the entry lines.
  xx=(-X+6.1) if s>0 else X-6.217
  if clear(xx,1.336,s):
   f.add(recycle,bid,x=xx,y=s*2.606,r=0 if s>0 else pi)
   water(k,xx+(1.995 if s>0 else -1.995),s*2.53,0 if s>0 else pi)
 if bid==4 and j:
  xx=X-4-1.5*bay
  for v in (14.52,18.86,23.17,27.514):
   for x in (xx-2.007,xx+2.007):
    table(k,x,-v,2.78,.935,.762,'cea474')
    bench(k,x,-v-.858,4,pi);k.inc('seats',4)
    k.b(x,-v+.26,.773,2.369,.162,.184,wood,WOOD)
    for h in range(8):k.b(x-1+h*.267,-v+.231,.948,.029,.113,.24,(accent,c2,c1)[h%3],CLOTH)
  way(k,xx,-13.2,H,'休 读 区   READ',accent,w=3.031)
 if stage:way(k,0,-20.94,H,'活动区',accent,w=2.45)
 for i,(title,kind,s) in enumerate([(p['story'].split(' · ')[0],'dining',-1),('取餐岛' if bid==12 else '窗口与排队区','buffet' if bid==12 else 'food',1)]):
  xx=-X+4+(max(1,round(nx*.337))-.5)*bay-1.742 if s<0 else (-12.57 if bid==12 else -X*.19)
  yy=-.746 if s<0 else .898 if bid==12 else Y-9.463
  area=(-X,-Y,0,0) if s<0 else (-X,0,0,Y)
  f.zone(title,kind,area,(xx,yy,2.187 if s<0 else .28,-.105))
 f.zone('活动舞台' if stage else '休读区' if bid==4 and j else '临窗就餐','stage' if stage else 'rest' if bid==4 and j else 'dining',(0,-Y,X,0),(.24 if stage else X-4-1.5*bay if bid==4 and j else .5*(bay if nx%2==0 else bay*2)-1.567,-18.836 if stage else -10.116 if bid==4 and j else -.726,pi if stage or bid==4 and j else 2.27,-.114))
 f.zone('回收与直饮水','return',(-X,0,-X+10,4.035),(-X+5.243,.16,.296,-.189))
 f.zone('民族餐厅' if bid==9 and j else '自助餐台' if bid==12 else '学生餐厅' if bid==4 and j==2 else '风味厨房','food' if bid!=12 else 'buffet',(0,0,X,Y),(15.732 if bid==12 else X*.24,.763 if bid==12 else Y-9.563,.339 if bid==12 else .619,-.098))
 return f

