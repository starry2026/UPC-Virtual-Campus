"""Main library and East Library. Course axes are the coordinates of the
existing exterior. Major uses follow library notices and drawings 009-011;
bookcases, furniture counts, wall offsets and storey levels are approximations.
"""
from campus_spaces import *
from teaching_wings import fixed_row
RUST='8e4837';HONEY='bd824f';BLUEGREY='4b6a82';PAPER='eee9d9'
def stack(section,seed):
 k=Kit('书架 · '+section)
 w=3.28
 for i in range(4):
  x=(i-1.5)*(w/3)
  k.b(x,0,.021,.051,.508,2.169,'9b795a' if seed%2 else 'b8bdb8',METAL)
  for s in (-1,1):k.b(x,s*.274,.093,.039,.026,2.039,EDGE,METAL)
 for j in range(7):
  z=.076+.347*j
  k.b(0,0,z,w,.517,.038,'d2c5b4' if seed%2 else 'd7d9d5',METAL)
  if j==6:continue
  for i in range(3):
   # Use bound volumes with paper spines on both sides. The shader adds fine
   # spine seams without a separate mesh for every distant page.
   for m in range(6):
    x=(i-1)*w/3+(m-2.5)*.1713
    h=.21+.071*(.5+.5*cos(m*7.42+j*4.56+i+seed))
    c=('845243','e0d3b4','42677a','6c745b','c6c2af','aa834b','638482','8e4938','394757','d6cabc','dfdcc7')[(m*3+j*5+seed+i*6)%11]
    k.b(x,0,z+.038,.168,.434,h,c,PAINT,tag=740+((m*7+i+j+seed)%18))
   if j%2==0:
    for s in (-1,1):k.b((i-1)*w/3,s*.221,z+.069,.992,.014,.046,PAPER,CLOTH)
 for a in (-1,1):
  k.b(a*1.677,0,.026,.057,.558,2.189,HONEY if seed%2 else 'dde0de',WOOD)
  k.tag(a*1.719,0,1.839,.486,.219,section,RUST if seed%2 else BLUEGREY,CHALK,pi/2*a)
  k.b(a*1.719,0,.914,.017,.359,.618,'efe9d9',PAINT)
  for u in range(5):k.b(a*1.735,0,1.381-u*.075,.018,.216,.012,FRAME,PAINT)
 k.stop(0,0,3.499,.539);k.inc('shelves');return k

def carrel(kind,seed):
 k=Kit('阅览桌 · '+kind)
 digital=kind=='电子';quiet=kind=='研读';wood=('c6905b','b87c47','b0815e')[seed%3]
 W=3.737;deskH=.782
 table(k,0,0,W,1.304,deskH,wood,'76583f')
 k.b(0,0,.787,W-.041,.087,.277,'d5b991',WOOD)
 for s in (-1,1):
  k.b(s*(W/2-.066),0,.004,.102,1.18,.757,wood,WOOD)
  k.b(s*(W/2-.166),0,.863,.066,.097,.549,wood,WOOD)
 k.b(0,0,1.349,W-.132,.258,.093,wood,WOOD)
 for j in range(4):
  x=(j-1.5)*.91
  if quiet and j<3:k.b(x+.455,0,.781,.043,1.179,.508,'c8b084',WOOD)
  for s in (-1,1):
   k.b(x,.087*s,.871,.203,.047,.073,'ede5d6',PAINT)
   k.b(x,s*.081,1.329,.773,.092,.027,'ffebbd',LIGHT)
   if digital or (j+seed+int(s>0))%6==1:
    monitor(k,x,.298*s,.788,pi if s>0 else 0,True)
    k.inc('screens')
   elif (j+seed+int(s<0))%3==0:
    for m in (-1,1):k.b(x+m*.105,s*.426,.792,.202,.271,.018,'fef8e8',CLOTH,.031)
    k.post(x+.3,.311*s,.786,.047,.193,'527470')
   elif seed%2:k.b(x,s*.394,.788,.278,.324,.031,'53746a',CLOTH,.071)
   v=s*1.029
   for a in (-1,1):
    for t in (-1,1):k.b(x+.193*a,v+.179*t,.012,.036,.037,.782 if t==s else .436,'806248',WOOD)
   k.b(x,v,.426,.449,.448,.057,'cb985d' if not quiet else '728684',WOOD)
   k.b(x,v+.192*s,.637,.448,.052,.229,wood,WOOD)
   k.inc('seats')
 k.stop(0,0,3.708,2.507);return k

def archive(k,x,y,H,title,r=0):
 t=Kit()
 t.b(0,0,.017,1.192,.659,.909,'e6e7df',METAL)
 t.b(0,.189,.929,1.176,.282,.966,'dae3df',METAL)
 t.b(0,.035,1.181,.669,.041,.534,INK,METAL)
 t.b(0,.011,1.238,.607,.032,.421,'357990',SCREEN)
 t.tag(0,-.339,.617,1.063,.21,title,BLUEGREY)
 t.b(0,-.342,.233,.738,.015,.092,INK,PAINT)
 t.b(0,-.148,.93,.677,.266,.076,'374e57',METAL)
 t.stop(0,0,1.222,.683);t.inc('kiosks')
 k.add(t,x,y,0,r)
def gatebank(k,x,y,H,angle=0.):
 t=Kit()
 for i in range(-3,3):
  u=(i+.5)*1.376
  t.b(u,0,0,.286,1.719,1.021,'7d8584',STEEL)
  t.b(u,0,1.019,.285,1.731,.056,'2c3a41',METAL)
  t.b(u,-.482,1.073,.23,.378,.072,'567982',GLASS,pitch=-.16)
  t.b(u,-.883,.833,.195,.023,.048,'70dfa4',LIGHT)
  t.b(u,0,1.057,.113,.112,.34,FRAME,METAL)
  t.b(u,0,1.396,.176,.103,.243,'2a4147',METAL,pitch=-.214)
  t.stop(u,0,.326,1.742)
 way(t,0,0,H,'入馆通道    ENTRY',RUST,0,3.076)
 k.add(t,x,y,0,angle)
def librarian(k,x,y,H,title,angle=0):
 t=Kit()
 for s in (-1,0,1):
  t.b(s*1.883,0,.015,1.88,.829,.935,'cb9e6a',WOOD)
  t.b(s*1.883,-.462,.163,1.863,.126,.731,'e6e6dc',STONE)
  t.b(s*1.883,0,.942,1.89,1.163,.099,'f1eada',STONE)
  if s:
   monitor(t,s*1.914,.041,1.039,pi)
   chair(t,s*1.887,.992,0,'516961')
  else:t.tag(0,-.541,.554,1.715,.359,title,RUST)
 t.stop(0,0,5.748,1.121)
 way(t,0,.083,H,title+'    SERVICE',RUST,0,3.873)
 k.add(t,x,y,0,angle)
def round_reading(k,x,y,z=0.,radius=2.42):
 for j in range(16):
  a=tau*j/16
  if j in (3,4,10):continue
  u=x+radius*cos(a);v=y+radius*sin(a)
  k.b(u,v,z,.384*radius,.703,.382,HONEY,WOOD,a+pi/2)
  k.b(u,v,z+.36,.383*radius,.731,.097,'4d96b1' if j%5 else 'c8b889',CLOTH,a+pi/2)
  k.inc('seats')
 k.stop(x,y,radius*2+.612,radius*2+.612)
 plant(k,x,y,2.133,'aaa693')
def stair_study(f,x,y,n=4):
 # Staggered reading benches with walking treads at either end.
 k=f.shell
 for i in range(n):
  yy=y-i*1.493;z=(i+1)*.259
  k.b(x,yy,0,13.23,1.489,z,'a7724e',WOODFLOOR)
  k.b(x,yy+.736,z-.058,13.218,.028,.049,'ffe3a1',LIGHT)
  f.step(x-6.612,yy-.748,x+6.612,yy+.747,z)
  k.b(x,yy+.392,z+.628,9.91,.588,.066,'ae7644',WOOD)
  k.b(x,yy+.624,z+.688,9.847,.064,.243,'cc9566',WOOD)
  for j in range(-5,6):
   xx=x+j*.905
   k.b(xx,yy-.202,z+.351,.472,.437,.079,BLUEGREY,CLOTH)
   k.b(xx,yy-.377,z+.402,.469,.063,.343,'755d4c',WOOD)
   k.post(xx,yy-.213,z,.062,.387,FRAME)
   k.b(xx,yy+.427,z+.742,.13,.08,.06,'eae3d6',PAINT)
   if (j+i)%3==0:k.b(xx,yy+.369,z+.687,.305,.209,.029,'64848b',CLOTH,.063)
   k.inc('seats')
  for dx in (-4.845,0,4.845):k.b(x+dx,yy+.357,z,.068,.469,.659,HONEY,WOOD)
  k.stop(x,yy,9.948,1.261)
 k.stop(x,y-(n-.5)*1.493,13.228,.099)
 for a in (-1,1):
  k.b(x+6.607*a,y-((n-1)*.747),.113,.075,n*1.493,1.14,FRAME,METAL)
  k.stop(x+6.607*a,y-((n-1)*.747),.089,n*1.493)

def main(api,j):
 b=api.b;H=b['h']
 # Local x points north. The long 25 m reading wing meets the 34 m north bar.
 b['base'][:2]=[-58.,365.313]
 X=61.687;Y=12.173;cross=26.527
 f=Floor(api,j,2*X,132.,2.94,43.22)
 k=f.shell;p=f.p
 f.x=X;f.y=Y
 left=-X if j<6 else cross
 if j==0:
  for e,n,m,x,y in f.gates:
   if x<0:f.exit(e,-X,0,-1,0)
   else:f.exit(e,cross,-48.,-1,0)
 outline=[(left,Y),(X,Y),(X,-66.),(cross,-66.)]
 if j<6:outline.extend([(cross,-Y),(-X,-Y)])
 p['bounds']=[left,-66,X,Y]
 p['blocks']+=[[left,Y,X,Y+.143],[-X,-66,cross-.015,-Y-.08]] if j<6 else [[left,Y,X,Y+.143],[-X,-66,cross-.015,Y]]
 # One return is an entry wall. Leave a true opening for its mapped portal.
 if not j:p['blocks'][-1]=[-X,-66,cross-.308,-Y-.098]
 f.perimeter(outline,0)
 cells=[(cross,-66,X,Y)]
 if j<6:cells+=[(-X,-Y,cross,Y)]
 f.slabs(cells,'c7b6a0',TILE)
 sections=['文艺书库','社科书库','科技书库','单本库','工具书库','综合阅览','研读区','研读区']
 annex=['借还服务','社科阅览','文艺报刊阅览','专业刊阅览','研读区','专题阅览','研读区','研读区']
 sec=sections[j];p['story']=sec+'  /  '+annex[j] if sec!=annex[j] else sec
 if j<6:
  if j==0:
   gatebank(k,-55.481,0,H,-pi/2)
   librarian(k,-48.478,6.62,H,'咨询与借阅',0)
   for i,title in enumerate(('自助借还','自助文印','图书消毒')):archive(k,-52.4+2.393*i,-9.475,H,title,pi)
   f.zone('入馆与借还','service',(-X,-Y,-43.,Y),(-59.918,.022,1.38,-.072))
  else:
   way(k,-53.2,0,H,sec,RUST,-pi/2,3.016)
   for v in (-1,1):
    for s in (-1,1):f.add(carrel,'研读',j%3,x=-54.1+s*3.06,y=v*6.723)
  for i,x in enumerate(np.arange(-41.,20.,4.36)):
   if i in (4,10):continue
   for s in (-1,1):
    if s>0 or j==5 or i>=11:
     for y in (4.12,8.675):
      f.add(carrel,'研读' if j>=4 else '阅览',(j+i)%3,x=x,y=s*y)
    else:
     for dx in (-1.03,1.03):
      for y in (-4.086,-7.88):
       f.add(stack,sec,(j+i)%3,x=x+dx,y=y,r=pi/2)
   if i%3==0:way(k,x,0.,H,sec+'   /   阅览',RUST,pi/2,3.332)
  for x in np.arange(-57,24,4.327):
   light(k,x,0,H-.151,2.418,.235)
   for s in (-1,1):
    light(k,x,s*5.04,H-.151,2.219,.266);light(k,x,s*9.05,H-.15,2.213,.287)
  for x in (-43.4,-23.61,2.62,19.6):
   for s in (-1,1):pillar(k,x,s*2.063,H)
  f.zone(sec,'library' if j<5 else 'reading',(-43,-Y,24.,0),(-27.772,-.864,-2.107,-.084))
  f.zone('临窗阅览','reading',(-43,0,24.,Y),(-21.684,1.105,1.187,-.137))
  for s in (-1,1):
   k.b(-17.,s*1.469,.004,86.,.083,.009,'8e6d57',STONE)
   k.b(-17.,s*1.617,.004,86.,.027,.009,'bb9566',METAL)
 # North tower. x=37.9 and 49.7 are the continuous connecting galleries.
 for i,y in enumerate(np.arange(-60.,-2.8,4.34)):
  if abs(y+48)<3.921 or i==8:continue
  for x in (30.4,35.26,45.2,50.068,56.764):
   if j==0 and y> -23 and x<40:continue
   if 1<=j<=3 and x>54.:
    f.add(stack,annex[j],i%3,x=x,y=y,r=0)
   else:f.add(carrel,'研读' if j>=4 else '阅览',(i+j)%3,x=x,y=y)
  if i%3==0:
   pillar(k,40.1,y,H);pillar(k,59.782,y,H)
 if j==0:
  librarian(k,32.98,-11.86,H,'总服务台',-pi/2)
  for i,t in enumerate(('自助借还','自助文印','座位预约')):archive(k,29.24,-14.7-2.31*i,H,t,pi/2)
  gatebank(k,cross+4.7,-48.,H,-pi/2)
 else:
  archive(k,28.13,-45.913,H,'自助服务',pi/2)
 for y in np.arange(-62,12.,4.328):
  for x in (29.33,34.626,40.,45.326,50.662,56.087,60.76):
   if y>1.7 and x in (40.,45.326):continue
   light(k,x,y,H-.168,2.352,.25)
 for y in (-58.,-38.,-19.,-1.48):
  way(k,42.014,y,H,annex[j],RUST,w=3.272)
 for x in (42.107,53.26):k.b(x,-31.3,.001,.061,65.38,.007,'987258',STONE)
 for x in (31.359,37.98,51.627,57.864):
  for y in (4.6,8.64):
   f.add(carrel,'阅览' if j<4 else '研读',j%3,x=x,y=y)
 f.zone(annex[j],'reading' if j<4 else 'quiet',(cross,-43,X,Y),(42.07,-3.25,2.91,-.152))
 f.zone('北翼研读' if j else '北侧大厅','quiet' if j else 'service',(cross,-66,X,-43),(42.973,-48.,1.277,-.147))
 p['links']=[[42.,-48.],[42.,0.]]
 return f

def atrium_stair(f,x,y,bottom,top,H):
 # Single showcase flight from the ground floor to the museum landing.
 k=f.shell;z0=-f.j*H
 width=2.79;span=bottom-top;count=40;pitch=span/count
 if f.j<2:
  f.p['featureStair']=[x,bottom,top,width]
  k.stop(x,(top+bottom)/2,width+.132,span+.01)
 for i in range(count):
  y0=bottom-(i+.5)*pitch;h=(i+1)*H/count+z0
  k.b(x,y0,h-.198,width,pitch+.006,.198,'b3784e',WOODFLOOR)
  k.b(x,y0+pitch*.461,h-.019,width,.035,.019,'e2b578',WOOD)
  if not i%3:
   for s in (-1,1):k.b(x+s*(width/2-.084),y0,h+.023,.065,.148,.029,'ffdd98',LIGHT)
 for s in (-1,1):
  u=x+s*width*.5
  for v,h,w,c,m in ((-.254,1.323,.171,'f4efe2',WALL),(.996,.098,.179,'9d663d',WOOD),(-.38,.18,.154,'ece7dd',PLASTER)):
   # Sloping closed stringer with timber cap and an underside ribbon.
   length=hypot(span,H)
   k.b(u,(bottom+top)/2,z0+H/2+v,w,length,h,c,m,0.,-atan2(H,span))
  for i in range(12):
   t=(i+.5)/12
   k.b(u-s*.102,bottom-t*span,z0+t*H+.24,.013,.091,.049,'ffe4aa',LIGHT)
 k.b(x,(bottom+top)/2,z0+H/2-.444,width,hypot(span,H),.22,'eae5db',PLASTER,0.,-atan2(H,span))
 # A longitudinal book wall and repeated amber display recesses opposite the stair.
 if f.j==0:
  for i in range(4):
   u=-38.13;v=-18.037+i*3.578
   for z in (.075,2.296):
    f.add(stack,'推荐阅读' if i%2 else '新书展示',i%2,x=u,y=v,r=pi/2,z=z)
   k.b(u-.291,v,0,.137,3.59,4.889,'94613c',WOOD)
   k.b(u+.106,v,4.56,.956,3.569,.211,'b47a4b',WOOD)
   k.b(u+.502,v,4.522,.092,3.437,.041,'ffe2a2',LIGHT)
   k.b(u+.22,v+1.77,0,.808,.086,4.629,'b57f52',WOOD)
   k.stop(u+.099,v,.951,3.568)
  way(k,-20.981,-4.431,H,'二层    校史馆  ↑',BLUEGREY,pi,w=2.47,z=3.52)


def gallery(f,x,y,hx,hy):
 """Visible from all three storeys, with open slabs, soffits and full-height skylight."""
 k=f.shell;j=f.j;H=f.H
 a=(x-hx,y-hy,x+hx,y+hy);f.ceils.append(a)
 if j>0:
  f.voids.append(a);k.stop(x,y,2*hx-.07,2*hy-.07)
 z0=-j*H;zT=H*(3-j)
 if j:k.b(x,y,z0-.16,2*hx,2*hy,.157,'ebe7de',TILE)
 for m in range(3):
  dz=z0+m*H
  if m!=j:
   # Corner returns seal the four seams between the visible gallery strips.
   for i in (-1,1):
    for v in (-1,1):
     k.b(x+i*(hx+1.962),y+v*(hy+1.963),dz-.139,4.149,4.142,.164,'ded8ca',TILE)
     k.b(x+i*(hx+4.),y+v*(hy+1.983),dz,.184,4.241,H,'dfdcce',WALL)
     k.b(x+i*(hx+1.976),y+v*(hy+4.),dz,4.212,.17,H,'e7e3d9',WALL)
     k.post(x+i*(hx+.597),y+v*(hy+.597),dz,.297,H-.054,'ece6dd',WALL)
     if m==2:k.b(x+i*(hx+1.962),y+v*(hy+1.963),dz+H-.165,4.155,4.146,.18,'dcdfdc',PLASTER)
     light(k,x+i*(hx+2.34),y+v*(hy+2.35),dz+H-.202,1.17,.256)
  # Balcony edge and side galleries with an overlook on each level.
  for r,w,offset in ((0,2*hx,hy),(pi,2*hx,hy),(pi/2,2*hy,hx),(-pi/2,2*hy,hx)):
   a=Kit()
   if m>0:
    # White GRG parapets with recessed indirect lighting. The east return
    # follows the timber stair, the opposite return bows into the void.
    amplitude=(.143 if r==-pi/2 else .919 if r==pi/2 else .416)
    def profile(u):return -.073-amplitude*(1.-(u/(.5*w))**2)
    def face(u,v):
     d=profile(u);e=profile(v);az=atan2(e-d,v-u)
     L=hypot(v-u,e-d)
     x0=(u+v)/2;y0=(d+e)/2
     a.b(x0,y0,-.847,L+.028,.237,1.996,'f1f2f0',PLASTER,az)
     a.b(x0,y0-.004,1.137,L+.017,.242,.063,'c9c6b8',STEEL,az)
     a.b(x0,y0+.117,-1.036,L+.03,.293,.196,'b6b8b7',METAL,az)
     a.b(x0,y0+.179,-.996,L+.039,.084,.059,'fff3d5',LIGHT,az)
     a.b(x0,y0*.5+.097,-.843,L+.027,.342-y0,.194,'d7d7d5',PLASTER)
     a.b(x0,y0*.5+.097,1.103,L+.027,.342-y0,.085,'e8e5dc',STONE)
    ranges=[(-w/2,w/2)]
    if m==1 and r==pi:ranges=[(-w/2,-9.222),(-6.049,w/2)]
    for lo,hi in ranges:
     ns=max(1,ceil((hi-lo)/.71))
     for k1 in range(ns):face(lo+(hi-lo)*k1/ns,lo+(hi-lo)*(k1+1)/ns)
     for u in np.arange(lo+1.277,hi-.611,2.646):
      v=profile(u)
      for d,e,q,c in ((-.171,-.065,.163,'a7aca9'),(-.181,-.166,.124,'faf8f0'),(-.192,-.174,.085,'33414a')):
       a.bar((u,v+d,.041),(u,v+e,.041),q*2,c,METAL)
      a.post(u,v+.098,-1.072,.068,.05,'fff7df',LIGHT)
   if m!=j:
    a.b(0,1.989,-.151,w+.012,4.073,.173,'d9d6ca',TILE)
    if m==2:a.b(0,1.994,H-.153,w+.073,4.099,.164,'e4e5e3',PLASTER)
    a.b(0,4.,0,w,.167,H-.064,'eae3d4',WALL)
    a.b(0,3.958,.052,w,.157,.16,'897458',WOOD)
    if m:
     a.b(0,3.844,1.24,w,.044,2.84,'52646a',GLASS)
     for u in np.arange(-w/2,w/2,.961):
      a.b(u,3.787,1.216,.048,.145,2.907,'303c40',METAL)
     for h in (1.222,3.29,4.095):a.b(0,3.79,h,w,.088,.049,'39484e',METAL)
    for i in (-1,0,1):
     u=i*w*.324
     light(a,u,1.92,H-.158,w*.179,.197)
     table(a,u,2.611,2.024,.79,.755,'d29a65')
     for sx in (-1,1):chair(a,u+.551*sx,2.,pi,'6086a4')
   if m!=j:a.blocks.clear()
   k.add(a,x-offset*sin(r),y+offset*cos(r),dz,r)
 # Triangulated roof truss laid on a shallow double curve.
 def roof(u,v):return (x+u*hx,y+v*hy,zT-.108+1.096*(1-u*u)*(.987-.96*v*v))
 for i in range(11):
  for m in range(9):
   u=i*.2-1;v=m*.25-1;P=roof(u,v)
   if i<10:k.bar(P,roof(u+.2,v),.099,'f2f3ee',METAL,False)
   if m<8:k.bar(P,roof(u,v+.25),.099,'e6e7df',METAL,False)
   if m<8 and i<10:
    k.bar(P,roof(u+.2,v+.25),.083,'e6e7df',METAL,False)
    k.b(x+(u+.1)*hx,y+(v+.125)*hy,zT+1.122,hx*.201,hy*.251,.041,'c6dfe6',GLAZE)
 for s in (-1,1):
  k.b(x,y+s*hy,zT-.139,2*hx,.142,1.363,'dce3df',PLASTER)
  k.b(x+s*hx,y,zT-.139,.152,2*hy,1.365,'dce3df',PLASTER)
 # Curved blue and pale timber seating, visible below the balustrade.
 furniture=Kit()
 for s in (-1,1):
  for i in range(16):
   a=(i-7.5)*.159+(pi if s>0 else 0)
   u=x+s*2.389+2.438*cos(a);v=y+2.438*sin(a)
   furniture.b(u,v,0,.421,.792,.399,'ba925d',WOOD,a+pi/2)
   furniture.b(u,v,.381,.413,.804,.09,'4793b7' if i<11 else 'd6b577',CLOTH,a+pi/2)
   furniture.stop(u,v,.699,.698)
   if i%4==2:furniture.post(u+.845*cos(a),v+.846*sin(a),.637,.329,.041,'b97e53',WOOD)
   if i%4==2:furniture.post(u+.845*cos(a),v+.846*sin(a),0,.041,.651,EDGE)
 k.add(furniture,0,0,z0)
 # Entering a void is blocked only above the occupied atrium.
 if j:k.blocks=k.blocks[:-len(furniture.blocks)]
 atrium_stair(f,x+7.659,y,-6.503,y-hy-.052,H)

def heritage(k,x,y,H,petrol):
 # Curved display cases around the triangular garden, with a helical sculptural stair.
 n=42
 for i in range(n):
  ang=i*tau/n;rr=6.417*(1+.145*cos(ang*3))
  def p(t):return (x+6.417*(1+.145*cos(t*3))*cos(t),y+6.417*(1+.145*cos(t*3))*sin(t))
  u,v=p(ang);w,d=p(ang+tau/n);a=atan2(d-v,w-u)
  k.b((u+w)/2,(v+d)/2,0,hypot(d-v,w-u)+.083,.116,H-.13,'9eb9bd',GLAZE,a)
  k.b(u,v,0,.082,.082,H-.13,'6c7979',METAL,a)
  k.b((u+w)/2,(v+d)/2,1.035,hypot(d-v,w-u)+.108,.185,.092,'465959',METAL,a)
  z=i*H/n
  k.b(x+2.93*cos(ang),y+2.93*sin(ang),z,1.827,.574,.174,'d9d6cb',STONE,ang)
  k.b(x+3.841*cos(ang),y+3.841*sin(ang),z,.114,.611,1.162,'f2efe6',WALL,ang)
  k.b(x+2.021*cos(ang),y+2.021*sin(ang),z,.09,.449,1.075,'e8e4d8',WALL,ang)
 k.stop(x,y,14.297,13.942)
 plant(k,x,y,3.5,'e4e2dc')
 titles=('地层与沉积','海洋能源','勘探与开发','能源转型') if petrol else ('北京石油学院','华东石油学院','石油大学','中国石油大学（华东）')
 for i,t in enumerate(titles):
  u=x-12.12+i*8.12
  a=Kit()
  a.b(0,0,.007,5.68,.438,3.096,'834d3c' if not petrol else '224e5a',PAINT)
  a.b(0,-.274,.009,5.729,.692,.827,'bb905d',WOOD)
  a.sign(0,-.231,2.565,3.237,.352,t,'f3d6a1')
  a.b(0,-.251,2.189,4.106,.038,.027,'edca82',LIGHT)
  for v in range(3):
   xx=(v-1)*1.468
   a.b(xx,-.289,1.07,1.301,.032,.92,'e0d9ca',CLOTH)
   if petrol:
    for j in range(6):
     a.b(xx,-.322,1.095+j*.141,1.188,.026,.112,('c09462','785642','728278','d1b97f','ab6244','725340')[(i+j+v)%6],STONE,.0)
   else:
    for j in range(7):a.b(xx,-.316,1.244+j*.073,.922-.317*(j==0),.022,.025,'635549',PAINT)
    a.b(xx,-.324,1.812,.745,.018,.094,'a2654e',PAINT)
  for s in (-1,1):a.b(2.65*s,-.223,.117,.047,.036,2.831,'ffd99d',LIGHT)
  a.stop(0,-.168,5.721,.817)
  k.add(a,u,y+12.317)
 if petrol:
  for s in (-1,1):
   u=x+11.88*s
   k.b(u,y,.008,3.176,2.728,.619,'57696f',STONE)
   k.stop(u,y,3.229,2.806)
   for a in (-1,1):
    for b in (-1,1):
     k.bar((u+1.179*a,y+.85*b,.621),(u+.38*a,y+.291*b,4.526),.097,'c38440',METAL,False)
   for j in range(6):
    for m in (-1,1):k.b(u,y+m*(.876-.099*j),.702+.621*j,2.438-.25*j,.102,.097,'ba7438',METAL)
   k.b(u,y,4.473,1.054,.923,.168,FRAME,METAL)
   k.post(u,y,.601,.071,4.563,'454c53')

def concert(f):
 # The public audience level is upstairs. Timber ribbons and acoustic reflectors.
 k=f.shell;H=f.H
 k.b(-32.4,88.012,.018,27.387,8.963,.732,'c89053',WOODFLOOR)
 k.stop(-32.4,88.012,27.378,8.971)
 for row in range(19):
  y=80.21-row*1.031;z=.179*row
  k.b(-32.566,y,-.119,28.48,1.03,.122+z,'a16c42',WOODFLOOR)
  k.b(-32.566,y+.441,z+.006,28.474,.064,.016,'edbb7b',METAL)
  f.step(-46.81,y-.516,-18.32,y+.516,z)
  for u,n in ((-42.24,9),(-35.896,9),(-29.092,9),(-22.862,9)):
   t=Kit();fixed_row(t,0,0,0,n,.576,'934638','bb8459',row,True)
   k.add(t,u,y,z,-pi/2)
 for j in range(19):
  z=(18-j)*.179;y=60.993-j*.291
  k.b(-32.566,y,0,28.474,.294,max(.005,z),'bf8953',WOODFLOOR)
  f.step(-46.81,y-.146,-18.32,y+.146,z)
 for s in (-1,1):
  k.stop(-32.565+s*14.267,68.162,.137,24.889)
  for v in range(12):
   yy=56.31+v*2.039;h=max(0.,(80.21-yy)*.173 if yy>61.12 else (yy-55.67)*.584)
   k.post(-32.565+s*14.267,yy,h,.039,.989,'9b6a45',METAL)
   if v<11:
    y2=yy+2.039;h2=max(0.,(80.21-y2)*.173 if y2>61.12 else (y2-55.67)*.584)
    k.bar((-32.565+s*14.267,yy,h+.989),(-32.565+s*14.267,y2,h2+.989),.063,'8e5430',WOOD)
  for j in range(20):
   y=58.587+j*1.832
   xx=-32.528+s*(16.816-.53*sin(j*.33))
   k.b(xx,y,0,.373,1.889,11.581,'c98d53',WOOD)
   for h in range(7):k.b(xx-s*.242,y,.658+h*1.393,.205,1.91,.113,'eab576',WOOD)
   k.b(xx-s*.321,y,7.903,.219,1.885,.117,'ffe0a1',LIGHT)
   k.stop(xx,y,.45,1.87)
 for i in range(7):
  y=58.437+i*5.376;z=10.18+.65*cos(i*.616)
  for j in range(15):
   u=-32.5+(j-7)*2.134;v=z-.032*(j-7)**2
   k.b(u,y,v,2.188,3.796,.364,'e7c599',WOOD)
   k.b(u,y-1.872,v-.058,2.164,.085,.061,'ffe5ac',LIGHT)
   for h in range(3):k.b(u,y-1.459+h*1.063,v-.084,2.189,.102,.132,'e2b17a',WOOD)
  for h in range(7):
   u=-32.6+4.345*(h-3);height=z-.032*((u+32.5)/2.134)**2
   light(k,u,y-.543,height-.115,1.169,.234)
 for s in (-1,1):
  k.b(-32.52+s*14.948,86.4,.19,.241,17.513,9.931,'c48d54',WOOD)
 for i in range(28):
  k.b(-32.52,92.767,.771+i*.316,30.478,.377,.312,'c08b55' if i%2 else 'd6a065',WOOD)
 k.b(-32.52,83.,7.057,22.218,.372,.323,'302d2a',METAL)
 for j in range(-8,9):
  k.b(-32.52+1.192*j,82.995,6.526,.351,.578,.552,INK,METAL,pitch=-.32)
  k.post(-32.52+1.192*j,83.177,6.442,.139,.134,'fff2d1',LIGHT)
 k.stop(-32.5,92.694,30.415,.482)
 f.zone('北侧报告厅','auditorium',(-52,53,-14,96),(-32.512,62.153,.02,-.169))

def east(api,j):
 from east_geometry import envelope,slabs,auditorium,world
 b=api.b;b['base'][:2]=[393.2,204.]
 b['mask']=[304.,134.,466.,319.]
 b['span']=[144.,172.]
 f=Floor(api,j,178.,227.,2.84,-7.87,1,9.22)
 k=f.shell;p=f.p;H=f.H
 for e,*_ in f.gates:f.exit(e,-52,0,-1,0)
 fits=envelope(f)
 p['story']=['数字图书馆 · 阳光中庭','北侧报告厅 · 校史馆','石油科教展馆 · 会议区'][j]
 gallery(f,-28.64,-12.7,9.64,7.331)
 slabs(f)
 # Trusses follow the new envelope. The central skylight and auditorium
 # remain continuous across the intervening floor.
 west,south,east,north=p['bounds']
 for y in np.arange(-62.,105.,4.):
  for x in np.arange(-79.,64.,5.):
   if not fits(x,y,3.,4.) or -40<x<-17 and -22<y<-3 or -12<=x<=-4 and 1.4<y<13:continue
   if j and (-3<x<18 and -3<y<18 or y>49.):continue
   light(k,x,y,H-.156,2.427,.363)
   if int(x)%2==1:k.b(x,y,H-.223,.057,3.995,.126,'7b8586',METAL)
 for x in (-62.,-44.,-14.795,1.78,15.991,31.833,49.316):
  for y in (-31.,-4.1,19.72):
   if x>0 and j>0 and y>=-4.11 or not fits(x,y,1.8,1.8):continue
   pillar(k,x,y,H,'f7f5ed','b8b7ae',True)
 for x in (-41.,-24.):
  for y in (28.341,40.,47.618):
   if fits(x,y,1.4,1.4):pillar(k,x,y,H,'f3f1ea','b5b6b1',True)
 if j==0:
  gatebank(k,-45.793,0,H,-pi/2)
  librarian(k,-38.418,6.604,H,'咨询台',-.37)
  for i,t in enumerate(('自助借还','自助文印','座位预约')):archive(k,-49.99,-4.695-i*2.122,H,t,pi/2)
  f.zone('西入口大厅','service',(-52,-14,-39,11),(-50.456,.077,1.299,-.064))
 f.zone('阳光中庭' if j<2 else '天窗回廊','atrium',(-40.,-22.,-17.1,1.),((-33.56,-2.681,2.726,.269) if not j else (-32.846,-2.788,2.738,-.202 if j==1 else -.52)))
 # Layouts follow the two long reading terraces, leaving an aisle beside
 # the daylight strip. On the top plate this side belongs to the exhibition.
 if j<2:
  for i,x in enumerate((-74.,-68.4,-62.8,-57.2,-51.7,-46.1,-40.5,-34.9,-29.3,-23.7,-18.2,-12.6,-7.,-1.4,4.2,9.8,15.4,21.,26.6,32.2,37.8,43.4,49.,54.6)):
   for v in (-26.27,-30.294,-36.206,-40.431):
    if abs(x+44.)<2.71 or abs(x+14.795)<2.297 or not fits(x,v,4.17,3.47):continue
    if v in (-30.294,-26.27) and x>-12. and i%2:continue
    if x>39.2 and v<-34.:continue
    f.add(carrel,'电子' if i>12 and j==0 else '阅览',i%3,x=x,y=v)
   if i%4==0 and fits(x,-23.576,3.,1.):way(k,x,-23.576,H,'电子阅览' if i>12 and not j else '开放阅览',BLUEGREY,pi,w=2.783,z=3.265)
  for x in (-39.669,-21.,-2.192,16.247,35.042):
   yy=-44.965
   if fits(x,yy-2.24,13.44,6.22):stair_study(f,x,yy)
  f.zone('临窗阶梯学习','terrace',(-55.,south,51.,-42.),(-12.713,-42.826,1.997,-.102))
  f.zone('电子阅览' if not j else '开放阅览','media' if not j else 'reading',(-51.,-42.,18.,-21.9),(2.177,-23.132,2.221,-.071))
 else:
  # Core samples, depositional sequences, model drill tools and displays.
  from museum_cases import south_gallery
  south_gallery(f,fits)
 if not j:
  for i,x in enumerate((1.872,4.38,6.888,9.396,12.074,14.582,17.09,19.598,22.106,24.614,27.122,29.63,32.138,34.646,37.154,39.662,42.17,44.678,47.186)):
   if i in (4,9,14):continue
   for y in (-2.616,2.31,5.979,11.389,15.058,18.72):
    if fits(x,y,1.4,4.381):f.add(stack,'开放书架',i%3,x=x,y=y,r=pi/2)
  for i,x in enumerate((-.517,5.415,11.348,17.8,23.529,29.38,35.118,40.958,46.978,53.11)):
   for y in (-7.51,-11.755,-15.891):
    if fits(x,y,4.3,3.6):f.add(carrel,'电子' if x<12 else '研读',i%3,x=x,y=y)
  for i,x in enumerate((-43.,-34.,-24.,-16.)):
   for y in (32.65,37.2,43.96,48.26):
    if x==-16. or not fits(x,y,4.37,3.64):continue
    f.add(carrel,'研读',i%3,x=x,y=y)
  f.zone('开架图书','library',(0,-5.,52,26),(8.108,.106,.017,-.087))
  f.zone('北侧休读区','quiet',(-69.,26.,-1.42,109.),(-29.34,30.089,-.46,-.128))
  for x in (-43.44,-23.836):
   for y in np.arange(56.,91.,7.61):
    u,v=world(x,y)
    if fits(u,v,6.75,6.75):round_reading(k,u,v,radius=2.469)
  for y in (60.,70.,80.,90.):
   for x in (-36.,-31.):
    u,v=world(x,y)
    if fits(u,v,5.,4.):f.add(carrel,'研读',1,x=u,y=v,r=.517)
  way(k,-32.91,53.,H,'北侧休读区',BLUEGREY,0,3.388)
 else:
  heritage(k,11.741,9.79,H,j==2)
  way(k,10.,-3.68,H,'校史馆' if j==1 else '石油科教展馆',RUST if j==1 else BLUEGREY,w=4.117)
  f.zone('校史馆 · 下沉庭院' if j==1 else '石油科教展馆','heritage',(-2.,-5.,east,26.),(-1.394,-2.061,.69,.047))
  for x in (31.617,37.211,42.833):
   for y in (5.48,9.936,15.844,20.184):
    if fits(x,y,4.273,3.92):f.add(carrel,'研读',1,x=x,y=y)
  auditorium(f)
  if j==2:
   for x in (-43.148,-22.115):
    for y in (30.117,37.915,44.04):
     if fits(x,y,6.12,6.12):round_reading(k,x,y,radius=2.315)
   f.zone('北侧会议交流','rest',(-52,26,-13.62,54.),(-33.17,28.202,.416,-.095))
 for i,x in enumerate((-62.74,-56.658,-49.61,-43.42,-36.7,-29.935,-23.36)):
  for y in (13.444,19.477):
   if fits(x,y,4.351,3.822):f.add(carrel,'研读',i%3,x=x,y=y)
 f.zone('自主研读','quiet',(-68.,7.,-13.62,26.),(-31.153,9.695,.643,-.08))
 return f


