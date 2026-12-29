from roomtypes import *
def staircase(W,D,H,lo,hi):
 k=Kit('双跑楼梯')
 wallSides(k,W,D,H)
 bayEnd(k,W,D,H)
 # The two runs meet at the same half-storey landing.
 n=max(9,ceil(H/.351));rise=H/(2*n)
 run=min(D-1.74,max(n*.284,3.256))
 start=.247;dx=.5*W-.175
 if not lo:k.b(0,D/2,-.126,W,D,.126,'cecfc6',TILE)
 if not hi:
  k.b(0,D/2,H-.11,W,D,.11,'e6e7de',PLASTER)
  k.b(-W/4,D/2,-.092,W*.49,D,.093,'cecfc6',TILE)
 for s in (-1,1):
  if (s<0 and not hi)or(s>0 and not lo):
   k.b(s*W*.25,.176,.0,W*.499,.117,1.08,FRAME,METAL);k.stop(s*W*.25,.175,W*.47,.145)
   k.tag(s*W*.25,.109,.784,1.18,.302,'楼梯止步','805842')
  else:
   k.tag(s*W*.25,.064,H-.451,1.115,.246,'上行  ↑' if s<0 else '下行  ↓',GREEN if s<0 else BLUE)
 k.b(0,.109,H-.249,W,.213,.147,'b6b7ac',METAL)
 k.b(0,start+run*.5,.011,.109,run+.272,1.048,FRAME,METAL)
 k.stop(0,(start+run)/2,.136,start+run)
 k.stop(0,D-.051,W,.156)
 if hi:
  k.b(0,(D+start+run)/2,H/2-.172,W-.09,D-start-run,.172,'c3bfb2',STONE)
  for j in range(n):
   for a in (-1,1):
    z=(1+j)*rise if a==-1 else H-j*rise
    y=start+(j+.5)*run/n
    k.b(a*W*.243,y,z-.225,dx+.124,run/n+.001,.224,'c5c4bc',STONE)
    k.b(a*W*.243,y-run/n*.5+.029,z-.012,dx+.121,.052,.014,'88785a',RUG)
    for sign in (-1,1):
     x=a*W*.247+sign*(dx*.5-.023)
     if j%2==0 or j==n-1:k.post(x,y,z-.009,.017,.925,'677775')
  for a in (-1,1):
   for t in (-1,1):
    x=W*.247*a+t*(dx*.5-.023)
    k.bar((x,start,(rise if a<0 else H)+.936),(x,start+run,H*.5+.928),.068,OAK2,WOOD)
  for s in (-1,1):
   k.bar((s*.126,start+run,H/2+.952),(s*.126,start+run,H/2),.069,EDGE)
  light(k,0,D-.69,H-.142,1.,.229)
 return k,run,start
def lobby(W,D,H,kind,upper,who):
 k=Kit('门厅');base(k,W,D,H);wallSides(k,W,D,H)
 if upper:bayEnd(k,W,D,H)
 else:
  for a in (-1,1):
   k.b(a*(W+2.34)/4,D,0,(W-2.34)/2,.164,H-.12,WALLC,WALL)
   k.stop(a*(W+2.34)/4,D,(W-2.34)/2,.172)
   k.b(a*1.162,D,0,.11,.2,2.75,FRAME,METAL)
   k.b(a*1.396,D-.054,0,.408,.073,2.641,'89aaaa',GLAZE)
  k.b(0,D,2.62,2.38,.18,H-2.712,'e6e2d9',WALL)
  k.b(0,D-.622,.006,2.621,1.12,.014,'435961',RUG)
  k.tag(0,D-.18,2.467,1.39,.31,'出  口    EXIT',GREEN)
  k.sign(0,D-.154,2.467,1.22,.228,'欢迎光临',CHALK,pi)
 for a in(-1,1):
  x=a*(W/2-.117)
  for j in range(1,5):
   k.b(x,D*j/5,.11,.16,.233,H-.296,'d5c7b3',STONE)
   k.b(x-.078*a,D*j/5,1.774,.019,.07,.55,'ffebbb',LIGHT)
  k.b(x,D/2,.041,.082,D,.13,'8e948f',STONE)
  k.b(a*(W*.5-.33),D/2,.005,.082,D,.008,'705844',STONE)
  if W>=5.7:
   bench(k,a*(W*.5-.573),D*.48,4,-a*pi/2)
   plant(k,a*(W*.5-.69),1.162,1.436)
 for j in range(3):light(k,0,D*(j+.5)/3,H-.144,1.26,.243)
 poster(k,-W*.5+.131,D*.538,1.23,pi/2,1.526,.981,who,True)
 poster(k,W*.5-.131,D*.48,1.246,-pi/2,1.312,.933,'楼层导览')
 if upper or kind=='desk':
  reception(k,W,D,who)
 else:
  for a in(-1,1):plant(k,a*(W*.5-.466),D-.763,.99)
 return k
def reception(k,W,D,who):
 w=min(W-1.,4.28)
 k.b(0,D*.61,0,w,.737,.988,'916345',WOOD);k.stop(0,D*.61,w,.768)
 for j in range(int(w/.124)):k.b(-w*.5+.071+.124*j,D*.61-.377,.03,.078,.061,.86,'be956f',WOOD)
 k.b(0,D*.61-.111,.981,w+.116,.679,.096,'e2e0d6',STONE)
 k.tag(0,D*.61-.426,.654,min(w*.742,2.715),.38,who,INK)
 monitor(k,-w*.221,D*.61,1.078,pi)
 k.b(w*.263,D*.61-.081,1.087,.34,.139,.217,IVORY,PAINT)
 k.sign(w*.263,D*.61-.155,1.208,.257,.09,'服务台',GREEN)
 chair(k,-w*.23,D*.61+.951,0,INK)
def smallHall(L,depth,H,kind,title):
 k=Kit(title)
 W=L;D=depth;x0=W/2
 base(k,W,D,H,STONE);wallSides(k,W,D,H);bayEnd(k,W,D,H)
 for side in(-1,1):
  w=min(W*.63,1.76)
  k.b(side*(W+w)/4,.019,0,(W-w)/2,.122,H-.127,'e3e8e1',WALL)
  k.b(side*(w/2),.032,.012,.072,.162,2.294,GREEN,METAL)
 k.b(0,.07,2.302,W,.17,H-2.38,WALLC,WALL)
 k.tag(0,.172,2.407,1.134,.203,'出  口    EXIT',GREEN,CHALK,pi)
 light(k,0,D*.515,H-.149,min(1.39,W*.471),.38)
 if D>25. and W>12.:
  tint='325767' if kind=='fitness' else '397069' if '餐厅' in title or '苑' in title else '714b38'
  for s in (-1,1):
   k.b(s*1.598,D/2,.003,.087,D-.26,.006,tint,STONE)
   for n,v in enumerate(np.arange(3.351,D-2.53,5.608)):
    light(k,.281*W*s,v,H-.153,2.181,.265)
    t=s*(W*.5-1.027)
    if n%3==1:
     plant(k,t,v,1.25)
     poster(k,s*(x0-.106),v,1.724,-s*pi/2,1.841,.92,'场馆导引' if kind=='fitness' else '服务信息')
    elif n%2 and kind!='fitness':
     table(k,t*.748,v,1.193,3.416,.787,'c59765')
     for dx in (-1,1):
      for a in (-1,0,1):chair(k,t*.748+dx*.987,v+a*.916,dx*pi/2,tint)
    else:
     bench(k,t,v,5,-s*pi/2)
    if n%2==0:
     k.b(0,v,H-.389,W-.181,.341,.256,'e5dfd4',PLASTER)
     k.b(s*2.627,v,.002,.422,.422,H-.219,'dad4c8',STONE)
     k.stop(s*2.627,v,.458,.458)
  k.tag(0,D-.179,2.142,4.327,.417,title,tint)
  for v in np.arange(4.609,D-3.432,4.631):light(k,0,v,H-.151,1.556,.301)
 elif W<5.05 or D<4.6:
  # Small desks face the entry without blocking the walk-in space.
  w=min(1.65,W-.6)
  y=D-(.474 if D<3.37 else .731)
  table(k,0,y,w,.495,.792);monitor(k,0,y,.797)
  if D>=3.65:chair(k,0,y-.515,pi)
  if W>3.31:poster(k,-x0+.11,D*.56,1.017,pi/2,1.191,.837,'值班室')
 elif kind=='shop':
  for a in (-1,1):
   for j in range(2):cabinet(k,a*(x0-.342),1.15+1.53*j,-a*pi/2,1.472,1.882,True,j+4*a)
  w=min(1.75,W*.27)
  table(k,x0-.32-w*.5,D-.687,w,.688,.93)
  monitor(k,x0-.32-w*.5,D-.687,.945,pi)
  k.tag(0,.868,H-.436,1.496,.442,'校园便利店',GREEN,CHALK,pi)
 elif kind=='utility':
  # Simulated public foyer only. No equipment or operational diagrams.
  bench(k,x0-.64,D/2,3,-pi/2)
  poster(k,-x0+.137,D*.537,1.213,pi/2,1.575,.94,'设施服务',True)
  cabinet(k,-x0+.425,D-.918,pi/2,1.361)
  plant(k,x0-.504,D-.571,1.236)
 elif kind=='fitness':
  for s in (-1,1):
   for i in (1,2,3):bench(k,s*(x0-1.14),D*i/4,3,-s*pi/2)
   for j in (-1,1):plant(k,s*(x0-2.47),D/2+j*(D/2-.86),1.245)
   light(k,s*W*.286,D*.62,H-.159)
  k.tag(0,D-.238,2.484,3.244,.51,'体育馆  ·  连接平台',BLUE)
 elif kind=='link':
  for s in (-1,1):
   for j in range(2):bench(k,s*(x0-.672),D*(j+.76)/2.49,3,-s*pi/2)
 else:
  table(k,-x0+.31+min(1.89,W*.347)*.5,D*.63,min(1.89,W*.347),.774)
  monitor(k,-x0+1.14,D*.63,.763,pi,True);chair(k,-x0+1.14,D*.63+.732)
  poster(k,-x0+.137,D*.396,1.12,pi/2,1.396,.893,title)
  bench(k,x0-.617,D*.61,3,-pi/2)
  plant(k,x0-.512,D-.563,1.1)
  if W>8:
   for a in(-1,1):
    for j in range(2):cabinet(k,a*(x0-.376),1.21+j*1.487,-a*pi/2,1.375)
    light(k,a*W*.268,D*.406,H-.142,1.346,.316)
 k.b(0,.478,.008,min(W*.75,2.118),.687,.01,'49605b',RUG)
 return k
def openCourt(L,D,H,kind):
 k=Kit(kind)
 base(k,L,D,H,WOODFLOOR if kind=='gym'else TILE)
 for s in (-1,1):
  for i in (-1,1):
   k.b(s*L/2,D/2+i*(D+2.81)/4,0,.18,(D-2.81)/2,1.04,WALLC,WALL)
   k.b(i*(L+2.81)/4,D/2+s*D/2,0,(L-2.81)/2,.18,1.04,WALLC,WALL)
  for i in range(round(L/4)):
   x=(i+.5)*L/round(L/4)-L/2;y=D/2+s*D/2;postX=x-L/round(L/4)/2
   if abs(postX)>1.43:
    k.b(postX,y,0,.177,.332,H-.122,'e8e2d6',WALL)
  if kind=='gym':
   for j in(-1,1):
    k.b(j*(L+2.81)/4,y,1.04,(L-2.81)/2,.11,H-1.24,'8faeb9',GLAZE)
    k.b(s*L/2,D/2+j*(D+2.81)/4,1.04,.1,(D-2.81)/2,H-1.166,GLASSC,GLAZE)
   k.b(0,y,2.559,2.81,.126,H-2.736,'8faeb9',GLAZE)
   k.b(s*L/2,D/2,2.559,.118,2.81,H-2.736,'8faeb9',GLAZE)
  else:
   k.b(0,y,1.04,L,.11,H-1.24,'8faeb9',GLAZE)
   k.b(s*L/2,D/2,1.04,.1,D,H-1.166,GLASSC,GLAZE)
   if s<0:k.b(0,y,0,2.85,.18,1.04,WALLC,WALL)
   k.b(s*L/2,D/2,0,.18,2.85,1.04,WALLC,WALL)
  k.b(0,D/2+s*D/2,H-.923,L,.518,.797,'839197',METAL)
  k.b(s*L/2,D/2,H-.923,.516,D,.791,'748589',METAL)
 for i in range(8):
  x=(i+.5)*L/8-L/2
  k.b(x,D/2,H-.673,.241,D,.55,'687d81',METAL)
  for j in range(4):light(k,x,D*(j+.56)/4.1,H-.691,1.1,.577)
 if kind=='gym':
  w=min(L-12,28);h=min(D-6,15);y=D/2
  k.b(0,y,.002,w,h,.015,'d5955f',WOODFLOOR)
  for a in (-1,1):
   k.b(a*w*.5,y,.032,.085,h,.014,IVORY,PAINT);k.b(0,y+a*h*.5,.032,w,.095,.014,IVORY,PAINT)
   k.b(a*(w/2-2.863),y,.021,5.687,4.9,.006,'498690',RUG)
   k.b(a*(w/2+1.019),y,.04,1.269,.664,1.54,BLUE,CLOTH);k.stop(a*(w/2+1.019),y,1.269,.664)
   k.post(a*(w/2+.959),y,1.56,.119,2.03,EDGE)
   k.b(a*(w/2-.107),y,3.463,2.271,.153,.166,EDGE,METAL)
   k.b(a*(w/2-1.218),y,2.896,.094,1.85,1.056,'e2eae3',PAINT)
   k.post(a*(w/2-1.516),y,3.035,.241,.042,'dc6537',PAINT)
   for j in range(16):
    ang=j*pi/8
    k.bar((a*(w/2-1.516)+.217*sin(ang),y+.217*cos(ang),3.04),(a*(w/2-1.516)+.14*sin(ang+.43),y+.14*cos(ang+.43),2.722),.009,'e0ded4')
   for r in range(3):
    for sx in (-1,1):
     for i in range(11):
      bench(k,sx*(2.6+1.81*i),y+a*(11.2+r*1.28),3,0 if a>0 else pi) if 31<D<52 and L>49 else None
  k.b(0,y,.031,.088,h,.015,IVORY,PAINT)
  for j in range(48):k.b(1.87*cos(j*pi/24),y+1.87*sin(j*pi/24),.038,.254,.063,.012,IVORY,PAINT,j*pi/24+pi/2)
  k.tag(0,D-.411,H*.66,5.9,1.5,'中国石油大学（华东）',BLUE)
 return k
