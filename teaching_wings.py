"""University-scale tiered, media and discussion rooms. All dimensions in metres.
A kit's x-axis runs from the teaching wall to the rear exit. The circulation
spine follows the court. Sidewall doors at both ends connect to that spine.
"""
from campus_spaces import *

def partitions(k,L,D,H,theme):
 # Two clear openings, high transom and acoustic facing on the rear wall.
 X=L/2;left=-X
 for u in (-X+2.27,X-1.431):
  m=(left+u-.847)/2;w=u-.847-left
  k.b(m,0,0,w,.17,H-.136,'e6e3d9',WALL)
  k.stop(m,0,w,.173)
  k.b(m,-.106,.042,w,.034,.116,'716d65',STONE)
  k.b(m,-.107,1.063,w,.034,.052,theme,WOOD)
  k.b(m,-.102,2.426,w,.031,.364,'92a5a7',GLASS)
  for s in (-1,1):k.b(u+s*.831,0,0,.08,.219,2.491,theme,WOOD)
  k.b(u,0,2.452,1.761,.201,H-2.569,WALLC,WALL)
  k.b(u,0,2.209,1.684,.166,.069,theme,WOOD)
  k.b(u,0,2.281,1.671,.055,.173,'8ea2a4',GLASS)
  k.b(u,0,.005,1.653,.191,.015,'a3a69b',STONE)
  left=u+.847
 k.b((left+X)/2,0,0,X-left,.167,H-.124,WALLC,WALL)
 k.stop((left+X)/2,0,X-left,.171)
 wallSides(k,L,D,H,'f2eee5')
 for u in (-1,1):
  for j in range(3):
   k.b(u*(X-.126),D*(.207+j*.293),H-.591,.137,.377,.431,'282f34',METAL)
   k.b(u*(X-.216),D*(.207+j*.293),H-.571,.026,.328,.384,'3e4449',CLOTH)
 n=max(3,round(L/3.42))
 for j in range(n):
  x=(j+.5)*L/n-X
  for s in (-1,1):
   for h in range(4):
    k.b(x+s*(L/n/2-.131-h*.109),D-.216+.033*(-1)**h,.413,.142,.08,H-.813,('899dab','6e869a','81919e','627888')[h],CLOTH)
  k.b(x,D-.224,H-.394,L/n,.326,.144,IVORY,PLASTER)
 k.b(X-.091,D/2,.054,.062,D-.13,1.218,'d4ad82',WOOD)
 for j in range(round(D/.4)):
  k.b(X-.139,.173+j*.398,.141,.044,.027,1.061,'ae8c68',WOOD)

def teaching_wall(k,L,D,H,mode):
 w=D-.41;r=pi/2;large=mode=='report';seminar=mode=='studio'
 a=Kit()
 if large:
  a.b(0,0,.014,w,.132,H-.139,'5a6065',WALL)
  for z,h in ((0,.863),(H-.621,.465)):
   a.b(0,-.126,z,w,.176,h,'ca9b67',WOOD)
   for i in range(int(w/.133)):a.b(-w/2+.1+i*.133,-.225,z,.069,.048,h,'e0b982',WOOD)
  for s in (-1,1):
   a.b(s*w*.435,-.119,0,w*.13,.18,H-.175,'b88b58',WOOD)
   a.b(s*w*.418,-.233,1.448,.518,.136,.812,'242d31',METAL)
  sw=min(8.92,w*.583);h=min(2.424,H-.986)
  a.b(0,-.142,.921,sw+.166,.153,h+.137,'20272a',METAL)
  a.b(0,-.23,.986,sw,.042,h,'285888',SCREEN)
  for i in range(40):
   x=-sw/2+(i+.5)*sw/40
   a.b(x,-.259,1.021,sw/40+.004,.012,.21+.087*sin(i*.316)+.078*cos(i*.322),'488ab6',PAINT)
  a.sign(-sw*.353,-.271,1.009+h*.871,sw*.219,.137,'中国石油大学（华东）',CHALK)
  a.sign(0,-.269,1.019+h*.534,sw*.63,.492,'能源科技与未来',CHALK)
  a.sign(0,-.273,1.003+h*.306,sw*.371,.192,'南教楼    ·    100 报告厅','efdeae')
 else:
  # Twin sliding chalkboards and a retractable front projector screen.
  bw=min(D-2.68,10.74)
  a.b(0,0,.847,bw+.271,.091,1.891,'a3aea8',METAL)
  for i in (-1,1):
   for j in (0,1):
    a.b(i*bw*.25,-.069,.891+.909*j,bw*.494,.052,.884,'20463e',BOARD)
    a.b(i*bw*.25,-.103,.878+.909*j,bw*.495,.027,.026,'a6bab0',METAL)
   a.b(i*bw*.491,-.113,.854,.024,.026,1.812,IVORY,METAL)
  a.b(0,-.122,.809,bw+.328,.26,.052,EDGE,METAL)
  a.b(0,-.084,2.871,bw*.945,.231,.093,'ece8de',PAINT)
  a.b(0,-.134,2.834,bw*.918,.123,.038,SUN,LIGHT)
  a.b(-bw*.253,-.178,.842,.177,.062,.049,'cc8056',CLOTH)
  if mode in ('tiered','media','studio'):
   a.b(-.233*bw,-.194,.968,.472*bw,.062,1.837,'dfebea',SCREEN)
   a.b(-.233*bw,-.201,2.761,.486*bw,.095,.079,'954438',PAINT)
   a.sign(-.233*bw,-.236,2.098,.343*bw,.218,'研讨课堂' if seminar else '工程制图     投影原理',BLUE)
   for i in range(3):
    h=.316+.094*i
    a.b(bw*(-.323+.081*i),-.237,1.291,.432,.016,h,'6595a1' if i!=1 else 'dcac65',PAINT)
  else:a.sign(-bw*.23,-.114,2.203,.293*bw,.267,'微积分     函数与极限','eee7c9')
  a.sign(bw*.241,-.109,2.267,.267*bw,.219,'y = sin x   +   cos x','ebeedc')
  for i in range(27):
   def pos(j):return (bw*(.089+.0114*j),-.119,1.422+.248*sin(j*.271))
   a.bar(pos(i),pos(i+1),.013,'f6ebbf',CLOTH,False)
  a.b(.241*bw,-.116,1.414,.338*bw,.016,.013,IVORY,PAINT)
  a.b(.166*bw,-.114,.99,.013,.016,.799,IVORY,PAINT)
  a.tag(0,-.127,H-.654,1.076,.291,'08 : 10','172828','f3b056')
 k.add(a,-L/2+.107,D/2,0,r)
 # Low podium with a lectern, console monitor, head table and aisle steps.
 k.b(-L/2+1.196,D/2,0,2.214,w*.811,.142,'ab8056',WOODFLOOR)
 k.b(-L/2+2.301,D/2,.084,.042,w*.808,.062,'e7c691',WOOD)
 podium=Kit();lectern(podium,0,0,r,'425765' if large else 'b98959')
 k.add(podium,-L/2+1.519,D*.747,.143)
 k.stop(-L/2+1.164,D/2,2.19,w*.807)
 if not large:
  table(k,-L/2+1.618,D*.359,.773,2.117,.989,'be9465')
  monitor(k,-L/2+1.601,D*.372,.991,-r)
  k.b(-L/2+2.012,D*.359,.212,.026,2.05,.736,'bb905d',WOOD)
  k.b(-L/2+2.039,D*.359,.354,.031,1.722,.043,'617a7c',METAL)

def fixed_row(k,x,y,z,n,seat,colour,wood,idx,report):
 width=seat*n
 if not report:
  k.b(x-.319,y,z+.706,.387,width,.056,wood,WOOD)
  k.b(x-.484,y,z+.341,.026,width-.076,.381,'a28a6f',WOOD)
  for i in range(0,n+1,2):k.b(x-.27,y+(i-.5*n)*seat,z+.007,.042,.05,.7,'52585b',METAL)
  if idx%3==0:
   k.b(x-.356,y,z+.765,.248,.313,.026,'ebebdd',CLOTH,.029)
   k.b(x-.357,y,z+.793,.213,.025,.012,'3c536d',METAL,.176)
 for i in range(n):
  v=y+(i-.5*n+.5)*seat
  k.b(x+.041,v,z+.011,.145,.098,.408,'465254',METAL)
  k.b(x+.041,v,z+.024,.414,.084,.032,FRAME,METAL)
  k.b(x,v,z+.412,.392,seat-.041,.093,colour,CLOTH if report else WOOD)
  k.b(x+.184,v,z+.474,.061,seat-.045,.419,colour,CLOTH if report else WOOD,.0,0)
  if report:
   k.b(x+.213,v,z+.785,.092,seat-.056,.166,colour,CLOTH)
   k.b(x,v+.472*seat,z+.437,.481,.056,.222,'414c51',METAL)
   k.b(x,v+.472*seat,z+.651,.532,.059,.049,wood,WOOD)
  else:k.b(x+.225,v,z+.52,.016,seat-.126,.062,'cda77d',WOOD)
 k.stop(x-.104 if not report else x,y,.734 if not report else .504,width-.016)
 k.inc('seats',n)

def tier_model(L,D,H,mode):
 # Reserve level front and rear cross-aisles. 9–14 cm treads at each rising row.
 tier=mode in ('report','tiered','theatre')
 margin=8.09 if tier else 6.85
 n=max(5,int((L-margin)/(1.003 if mode=='report' else 1.055)))
 pitch=(L-margin)/n
 rise=min(.115,1.31/max(1,n-1),(H-2.836)/max(1,n-1)) if tier else 0
 rows=[]
 for j in range(n):rows.append((-L*.5+3.788+pitch*j,pitch,rise*j))
 return rows
def floorsteps(L,D,H,mode):
 rows=tier_model(L,D,H,mode)
 if not rows[-1][2]:return []
 spans=[]
 for x,p,z in rows:
  if z:spans.append((x-.552*p,x+.448*p,z))
 end=spans[-1][1];high=spans[-1][-1]
 m=ceil(high/.149)
 for i in range(1,m):
  spans.append((end+(i-1)*.289,end+i*.289,high*(1-i/m)))
 return spans
def seminar(k,L,D,H):
 for xx in np.linspace(-L*.5+4.63,L*.5-3.812,max(2,int((L-5.47)/3.72))):
  for y in (np.linspace(2.746,D-2.74,3) if D<18 else np.linspace(2.714,D-2.749,4)):
   for u in (-1,1):
    for v in (-1,1):
     table(k,xx+u*.406,y+.32*v,.794,.625,.756,'e4ddce','929f9c')
     chair(k,xx+u*.411,y+1.015*v,pi if v<0 else 0,'6086a1')
    chair(k,xx+u*1.228,y,-u*pi/2,'5d8086')
   k.inc('seats',6);k.inc('groups')
   k.b(xx,y,.756,.446,.117,.044,'728288',METAL)
   k.post(xx,y,.794,.039,.318,FRAME)
   k.b(xx,y,1.037,.058,.786,.442,INK,METAL)
   for u in (-1,1):k.b(xx+.034*u,y,1.057,.013,.733,.41,'598997',SCREEN)
 for x in (-L*.158,L*.235):
  k.b(x,.154,1.003,2.456,.118,1.425,INK,METAL)
  k.b(x,.226,1.056,2.354,.02,1.319,'324655',SCREEN)

def classroom(L,D,H,mode):
 report=mode=='report';tier=mode in ('tiered','report')
 k=Kit('教学 · '+mode)
 wood='b88455' if tier else 'cb9f72'
 partitions(k,L,D,H,'8e6246')
 teaching_wall(k,L,D,H,mode)
 if mode=='studio':seminar(k,L,D,H)
 else:
  steps=floorsteps(L,D,H,mode)
  for a,b,z in steps:
   box(k,a,.089,b,D-.141,0,z,'a09182' if report else 'c4bcab',RUG if report else STONE)
   k.b(a+.042,D/2,z,.062,D-.388,.006,'e1bf7a' if report else '867968',METAL)
  seat=.567 if not report else .595
  # Two banks split into four blocks in the largest rooms.
  half=D*.5-2.081;ns=2 if half>=6.239 else 1
  n=max(3,int((half-(ns-1)*1.054)/ns/seat))
  for j,(x,p,z)in enumerate(tier_model(L,D,H,mode)):
   for s in (-1,1):
    for i in range(ns):
     y=D/2+s*(.763+(i+.5)*seat*n+i*1.059)
     c='295485' if report else 'a87147' if tier else '79493c' if mode=='media' else '63858e'
     fixed_row(k,x,y,z,n,seat,c,wood,j+i+(s>0),report)
   if j%2==1 and tier:
    for s in (-1,1):k.b(x,D/2+s*.707,z+.015,.148,.032,.05,'ffd48a',LIGHT)
  k.inc('rows',len(tier_model(L,D,H,mode)))
 # Projector, white baffles and acoustic ceiling with linear diffusers.
 n=max(3,int(L/3.14))
 for i in range(n):
  x=(i+.5)*L/n-L/2
  for j in range(max(3,round(D/3.31))):
   y=(j+.5)*D/max(3,round(D/3.31))
   light(k,x,y,H-.156,min(L/n-.541,2.336),.237)
   if (i+j)%4==0:
    for v in range(6):k.b(x-.475,y+.577+.048*v,H-.179,.851,.024,.025,'717b7a',METAL)
  k.b(x,D/2,H-.175,.033,D-.19,.052,EDGE,METAL)
  if report:k.b(x,D/2,H-.191,.327,D-.4,.087,'c99e69',WOOD)
 for j in range(int(D/1.228)):k.b(0,j*1.228+.455,H-.156,L-.156,.027,.036,'aaa9a3',METAL)
 if not report:
  for u in np.arange(-L/2+4.38,L/2-1.,5.03):
   for v in np.linspace(2.167,D-2.167,max(2,int(D/5.25))):
    if abs(u+L/2-5.818)<1.84 and abs(v-D*.538)<1.86:continue
    k.post(u,v,H-.641,.026,.508,EDGE)
    k.post(u,v,H-.668,.139,.158,'dedace',METAL)
    for h in range(3):
     a=2*pi*h/3+.68*cos(v*11.+u)
     k.b(u+.386*cos(a),v+.386*sin(a),H-.68,.597,.128,.024,'d7d7cd',METAL,a)
 k.b(-L/2+5.818,D*.538,H-.571,.497,.466,.169,'e0dfd4',METAL)
 k.post(-L/2+5.819,D*.538,H-.417,.043,.286,FRAME)
 k.b(-L/2+5.559,D*.538,H-.534,.032,.168,.087,'b4dbec',LIGHT)
 poster(k,L/2-.129,D*.748,1.376,-pi/2,1.584,.844,'学术交流')
 return k

def court(k,x,y,w,d,H,floor):
 # A planted light well with a low parapet and a glazed gallery.
 z=-floor*H
 k.b(x,y,z-.181,w,d,.184,'8d9166',RUG)
 k.stop(x,y,w+.14,d+.12)
 for s in (-1,1):
  for j in range(floor+1):
   b=z+j*H
   for u,v,W,D in ((x,y+s*d/2,w,.141),(x+s*w/2,y,.141,d)):
    k.b(u,v,b,W,D,.509,'d3c9ae',STONE)
    k.b(u,v,b+.494,W,D,1.09,'8cb4bc',GLAZE)
    k.b(u,v,b+1.157,W+.052,D+.052,.07,'685644',METAL)
    k.b(u,v,b+H-.448,W+.25,D+.248,.373,'e8e4da',PLASTER)
  for u in np.arange(-w/2+.33,w/2,.999*5.32):k.b(x+u,y+s*d/2,z,.313,.313,H*(floor+1)-.139,'e0daca',STONE)
 for i in range(round(w/5.64)):
  u=x-w/2+3.188+5.57*i
  t=Kit();plant(t,0,0,3.64+(i%2)*1.343,'a8a181')
  k.add(t,u,y+.359*sin(i),z)
def teaching(api,j):
 b=api.b;bid=b['id'];H=b['h']
 X,Y,A,core={0:(51.6,42.,20.8,40.),2:(53.68,36.,16.93,44.9),14:(78.3,59.98,36.,68.4),15:(68.55,16.456,2.48,59.1)}[bid]
 f=Floor(api,j,X*2,Y*2,A,core);k=f.shell;p=f.p
 f.standard_exits()
 f.perimeter(style=2)
 limits={0:[(-45.,-3.,2),(3.,35.3,2)],2:[(-48.,-2.,2),(2.,40.,2)],14:[(-72.,-1.,3),(5.,64.,3)],15:[(-64.,-2.,3),(2.,55.,3)]}[bid]
 D=Y-A
 p['story']={2:'南教楼 · 内院回廊',0:'文理楼 · 研讨与教学',14:'讲堂群 · 东环与西环',15:'南堂 · 多媒体教室'}[bid]
 if bid!=15:
  for s in (-1,1):
   for a in (-1,1):
    w={2:29.,14:51.,0:30.}[bid];d=A-5.41
    xx=a*(w/2+5.42)
    yy=s*(2.414+d/2)
    cut=(xx-w/2,yy-d/2,xx+w/2,yy+d/2)
    f.voids.append(cut);f.ceils.append(cut)
    court(k,xx,yy,w,d,H,j)
 # Keep a continuous unobstructed cross-axis and separate courtyard passages.
 f.slabs(c='d6d2c6')
 for s in (-1,1):
  for t in (1.511,A-1.17) if bid!=15 else (1.971,):
   k.b(0,s*t,.008,2*X-.214,.068,.007,'a89677',STONE)
  if bid!=15:
   for yy in np.arange(3.2,A-2.53,4.3):
    for x in (-X+2.1,0,X-2.14):light(k,x,yy*s,H-.145,1.261,.231)
  for xx in np.arange(-X+2,X-1.,4.832):
   light(k,xx,s*(A-1.692),H-.148,1.683,.234)
   if bid!=15:
    k.b(xx,s*(A-1.691),H-.271,.129,3.342,.132,'cccac1',PLASTER)
    if abs(xx)<X-18 and abs(xx)>6.:pillar(k,xx,s*(A-2.826),H)
  for group,(l,r,num) in enumerate(limits):
   if bid==2 and j==0 and group==0 and s<0:
    lens=[27.,19.]
   else:lens=[round((r-l)/num,4)]*num
   x=l
   for i,L in enumerate(lens):
    cen=x+L/2;mode='tiered' if bid==14 else ('media','flat','tiered','studio')[(i+group+(s>0)+j)%4]
    if bid==0:mode=('studio','media','flat','studio')[(i+(s<0)+group+j)%4]
    if bid==2 and j==0 and i==0 and group==0 and s<0:mode='report'
    if bid==15 and (i+j)%3==0:mode='studio'
    if bid==14 and i==1 and j==2:mode='media'
    what,caption={'report':('auditorium','南教100报告厅'),'tiered':('tiered','阶梯教室'),'flat':('class','公共教室'),'media':('lecture','多媒体教室'),'studio':('studio','研讨教室')}[mode]
    if bid==14:caption=('西环' if group==0 else '东环')+' · '+caption
    ang=0 if s==1 else pi
    ki=f.add(classroom,L,D,H,mode,x=cen,y=s*A,r=ang,n=len(p['rooms'])+1)
    seats=api.kits[ki].count['seats']
    xx=cen+s*(L/2-(5.497 if mode in ('tiered','report') else 2.146))
    yy=s*(A+D/2)
    if mode=='studio':xx=cen+s*(L/2-1.536);yy=s*(A+D*.476)
    title=caption+' · '+str(seats)+'座'
    n=f.zone(title,what,(x,min(s*A,s*Y),x+L,max(s*A,s*Y)),(xx,yy,-s*pi/2,-.097),ki)
    for a0,a1,z in floorsteps(L,D,H,mode):
     f.step(min(cen+a0*s,cen+a1*s),min(s*(A+.088),s*(Y-.137)),max(cen+a0*s,cen+a1*s),max(s*(A+.088),s*(Y-.137)),z)
    for v in (-L/2+2.27,L/2-1.431):
     u=cen+s*v
     k.tag(u,s*(A-.155),2.745,2.172,.321,caption,'305673',CHALK,ang)
     if mode!='report':k.serial(u-.996*s,s*(A-.151),1.624,.581,.273,n,ang,BLUE)
    p['links'].append([cen+s*(-L/2+2.27),s*(A-1.341)])
    x+=L
  if bid!=15:way(k,s*X*.31,0,H,('东环' if s>0 else '西环') if bid==14 else '教学区    TEACHING',BLUE,pi/2,3.148)
  else:way(k,s*31,0,H,'南堂    教学区',BLUE,pi/2,3.148)
 if bid!=15:
  for xx in np.arange(-X+3.1,X,5.614):light(k,xx,0,H-.173,1.69,.318)
  for s in (-1,1):
   for yy in (-A*.612,A*.612):
    bench(k,-s*3.821,yy,4,-s*pi/2)
    plant(k,-s*3.821,yy+1.64,1.31)
   water(k,s*3.944,s*3.881,-s*pi/2)
 return f

