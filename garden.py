# Continuous ground shared by renderers and navigation
group('研楼缓坡与场地')
def terrace():
 def mesh(x0,x1,y0,y1,z,c,mat,dx=2,dy=1):
  xx=np.linspace(x0,x1,ceil((x1-x0)/dx)+1);yy=np.linspace(y0,y1,ceil((y1-y0)/dy)+1)
  for a,b in zip(xx,xx[1:]):
   for u,v in zip(yy,yy[1:]):
    face([(x,y,terrain(x,y)+z)for x,y in [(a,u),(b,u),(b,v),(a,v)]],c,mat)
 mesh(289,444,-20,11,.007,'819454',4)
 mesh(290,443,-5.5,-2,.086,'ccbfaa',28)
 mesh(292,441,5.38,8,.081,'c6b8a1',28)
 mesh(304,416,-19.7,-17.2,.09,"bdb09d",28)
 mesh(358,410,-14,-4,.138,'a98771',28)
 for x in (305,355,414):
  for y,Y in [(-21,-3.8),(6.4,13.5)]:mesh(x-1.7,x+1.7,y,Y,.146,'c1b5a5',28)
 # flush stone edging and paired handrails on the inclines
 for x0,x1 in [(291,303),(307,319),(417,443)]:
  for y in (-5.27,7.5):
   mesh(x0,x1,y-.15,y+.15,.126,'938f80',15)
   xx=np.linspace(x0,x1,17)
   for x in xx:cyl(x,y,terrain(x,y)+.1,.049,.94,'576364',27,8)
   for x,X in zip(xx,xx[1:]):
    for h in (.57,1.02):tube((x,y,terrain(x,y)+h),(X,y,terrain(X,y)+h),.042,'819094',27,7)
 for x in [323,335,347,364,380,398,406]:
  y=6.67;z=terrain(x,y)
  cyl(x,y,z,.09,4.2,'424f56',27,8)
  cyl(x,y,z+4.15,.24,.41,'f6e5bb',0,12)
  cyl(x,y,z+4.56,.32,.091,'455760',27,12)
  if x<350:
   for a in (-1,1):box(x+a*.91,-6,1.57,.21,.54,.46,'4c5250',27)
   for k in range(4):box(x,-6.23+k*.151,2,2.41,.129,.089,'9e6745')
 for x in [323,337,346]:
  tree(x,-10,6.1+(x%3),1.55)
  cyl(x,-10,1.54,1.55,.24,'acaa93',15,16)
  cyl(x,-10,1.77,1.43,.044,'646c42',4,16)
 for x in (323,330,338,346,367,382,399):
  for u in range(-2,3):ball(x+u*1.1,8.6,terrain(x+u*1.1,8.6)+.34,.84,.69,.71,'5e783d' if u%2 else '738845',4,7,.17)
terrace()
machines=[]
def trainer(x,y,z,k):
 machines.append((x,y,k))
 blue='21467c';yellow='ffc527';s='343e4a'
 def b(u,v,h,w,d,t,c):box(x+u,y+v,z+h,w,d,t,c,27)
 def bar(a,r,col=yellow,rad=.038):tube((x+a[0],y+a[1],z+a[2]),(x+r[0],y+r[1],z+r[2]),rad,col,27,8)
 def post(u,v,h):
  cyl(x+u,y+v,z,.115,.115,s,27,10)
  cyl(x+u,y+v,z+.07,.075,h,blue,27,10);cyl(x+u,y+v,z+h,.08,.1,yellow,27,10)
 if k==0:
  post(0,0,1.62)
  for t in (-1,1):
   bar((0,0,1.36),(t*.46,0,1.36),blue,.07)
   def ring(a):return (.46*t+.353*cos(a),.22,1.36+.353*sin(a))
   bar((t*.46,0,1.36),(t*.46,.22,1.36),s,.064)
   for j in range(20):
    bar(ring(j*pi/10),ring((j+1)*pi/10),yellow,.026)
    if j%5==0:bar((.46*t,.22,1.36),ring(j*pi/10),blue,.023)
   bar(ring(3.14),(.46*t-.353,.36,1.36),s)
 if k==1:
  for t in [-1,1]:
   post(t*.64,0,1.14)
   bar((t*.56,0,1.09),(t*.56,.22*t,.19))
   bar((t*.56,.22*t,.19),(t*.28,.22*t,.19))
   b(t*.27,.22*t,.16,.255,.51,.067,s)
   bar((t*.64,0,1.05),(t*.64,-.39,1.35))
  bar((-.64,-.39,1.35),(.64,-.39,1.35))
 if k==2:
  for t in (-1,1):
   for v in (-.91,.91):post(t*.33,v,1.19)
   bar((t*.33,-1.12,1.26),(t*.33,1.12,1.26))
 if k==3:
  for t in (-1,1):post(t*1.12,0,2.31)
  bar((-1.12,0,2.35),(1.12,0,2.35))
  for a in (-.5,.5):
   bar((a,0,2.35),(a,0,1.78),s,.019);bar((a-.16,0,1.78),(a+.16,0,1.78))
 if k==4:
  post(0,-.74,.83);post(0,.74,.3)
  for t in (-1,1):bar((.24*t,-.79,.88),(.24*t,.81,.34),blue)
  for j in range(13):bar((-.31,-.75+j*.123,.91-.041*j),(.31,-.75+j*.123,.91-.041*j),yellow,.046)
  bar((0,-.74,.86),(0,-.74,1.15),blue);bar((-.33,-.74,1.15),(.33,-.74,1.15),s,.067)
 if k==5:
  post(0,.58,1.35);post(0,-.38,.76)
  bar((0,-.38,.27),(0,.58,.69),blue,.091);bar((-.42,.56,1.38),(.42,.56,1.38))
  b(0,-.39,.84,.45,.35,.09,yellow)
  for t in (-1,1):
   bar((0,.07,.4),(t*.19,.07,.4),s)
   bar((t*.19,.07,.4),(t*.19,t*.22+.07,.4))
   b(t*.22,t*.22+.07,.4,.16,.21,.07,yellow)
 # Seated push / pull trainer
 if k==6:
  post(0,0,1.98)
  for t in (-1,1):
   b(.61*t,0,.52,.46,.42,.11,yellow)
   b(.36*t,0,.64,.103,.44,.66,blue)
   bar((0,0,.36),(.72*t,0,.43),blue,.075)
   bar((0,0,1.9),(.63*t,0,1.96),blue,.08)
   for a in (-.29,.29):
    bar((.56*t,0,1.96),(.56*t,a,1.96),blue)
    bar((.56*t,a,1.96),(.95*t,a,1.22))
    bar((.95*t,a,1.22),(.95*t,a,1.04),s)
 # Triple waist twist
 if k==7:
  post(0,0,1.25)
  for a in (0,2*pi/3,4*pi/3):
   u,v=cos(a),sin(a)
   bar((0,0,.1),(.75*u,.75*v,.1),blue,.076)
   cyl(x+.75*u,y+.75*v,z+.107,.306,.105,yellow,27,18)
   cyl(x+.75*u,y+.75*v,z+.213,.239,.024,s,27,18)
   bar((0,0,1.25),(.33*u,.33*v,1.17))
   bar((.33*u-.21*v,.33*v+.21*u,1.17),(.33*u+.21*v,.33*v-.21*u,1.17))
 if k==8:
  # Horizontal ladder
  for t in (-1,1):
   for v in (-.39,.39):post(t*1.31,v,2.31)
   bar((-1.31,.39*t,2.34),(1.31,.39*t,2.34),blue,.055)
   for h in (.46,.85,1.24):bar((t*1.31,-.39,h),(t*1.31,.39,h))
  for a in np.linspace(-1.3,1.3,9):bar((a,-.39,2.36),(a,.39,2.36),yellow,.032)
 if k==9:
  # Elliptical stride machine
  for t in (-1,1):
   post(.31*t,-.55,1.13)
   bar((.31*t,-.56,1.14),(.31*t,-.47+.21*t,.23))
   bar((.31*t,-.56,1.14),(.31*t,-.65-.16*t,1.61),blue,.046)
   bar((.31*t,-.47+.21*t,.23),(.31*t,.6,.24),blue,.059)
   b(.31*t,.145+.26*t,.27,.23,.51,.073,yellow)
   bar((.31*t,.6,.23),(.31*t,.6,.08),s,.085)
  bar((-.31,-.55,.93),(.31,-.55,.93))
 if k==10:
  # Back massage rollers
  for t in (-1,1):
   post(.47*t,0,1.65);bar((t*.47,0,1.22),(.47*t,.45,1.31))
  for h in (.72,1.55):bar((-.47,0,h),(.47,0,h),blue,.069)
  for j in range(9):
   for u in (-.16,.16):cyl(x+u,y,z+.8+j*.078,.108,.062,'f1b43a',27,10)
 if k==11:
  # Double leg press
  post(0,0,1.68)
  for t in (-1,1):
   bar((0,0,1.68),(.64*t,0,1.68),blue,.068)
   for v in (-.22,.22):bar((.63*t,v,1.68),(.87*t,v,.53))
   bar((.63*t,-.22,1.68),(.63*t,.22,1.68))
   b(.86*t,0,.51,.41,.46,.106,yellow)
   b(1.055*t,0,.64,.096,.46,.46,blue)
   b(.15*t,0,.41,.134,.55,.36,'374854')

def bank(name,groups,z,flat,offset):
 group('室外健身区 · '+name)
 for index,(x0,y0,n,m,dx,dy) in enumerate(groups):
  w=n*dx;d=m*dy
  b=rect(x0-w/2,y0-d/2,x0+w/2,y0+d/2)
  areas.append(b);training.append([name,*b.bounds])
  pad(x0,y0,w,d,'a8846a',z-.01,39)
  for i in range(n):
   for j in range(m):
    x=x0+dx*(i-(n-1)/2);y=y0+dy*(j-(m-1)/2)
    k=(i+j*5+offset+index*4)%12
    if dx<3 and k==8:k=5
    pad(x,y,dx-.076,dy-.075,('42776e' if (j+i//3)%2 else '4f8380'),z,39)
    trainer(x,y,z+.009,k)
training=[]
bank('研一研二之间东侧',[(371.25,-9.5,7,2,3.22,3.79),(396.25,-9.5,7,2,3.22,3.79)],1.714,False,0)
bank('田径场西侧',[(-178.4,538.8,5,5,3.26,4.03)],.19,True,2)
bank('玉兰苑西侧',[(-259.4,418.2,5,1,3.35,3.52),(-259.4,431.84,5,3,3.35,3.56),(-259.4,445.63,5,2,3.35,3.56)],.19,True,0)
bank('工科楼篮球场东侧',[(-333.4,36.27,9,4,3.39,3.82)],.19,True,1)
bank('五人制足球场东侧',[(68.59,583,1,10,2.83,3.44),(68.59,623,1,10,2.83,3.44)],.192,True,4)
for x,y,angle in [(-346,45,0),(-249,433,pi/2),(-183,526,pi),(68.58,603,pi/2)]:
 p,B=local(x,y,angle)
 B(0,0,1.41,2.39,.13,.55,'304856',27)
 for i in (-.92,.92):cyl(*p(i,0),.13,.056,1.36,'374f61',27,8)
 sign('健身路径',p(0,-.082),(cos(angle),sin(angle)),2.23,.456,1.46)



sign('健身路径',(409,-8.21),(0,-1),2.3,.51,3.19)
box(409.09,-8.21,3.16,.15,2.4,.59,'304856',27)
for y in (-9.13,-7.29):cyl(409.09,y,1.69,.066,1.5,'374f61',27,8)
group('中心绿地 · 时光隧道')
def arches():
 def v(y,k,a):return (160.84+2.33*cos(a),y,terrain(160.84,y)+.155+3.37*sin(a)+k)
 for y in range(185,208,3):
  for t in [-1,1]:
   x=160.84+t*2.33
   box(x,y,terrain(x,y)-.03,.49,.59,.46,'afa594',15)
  for j in range(24):
   a,b=pi*j/24,pi*(j+1)/24
   tube(v(y,0,a),v(y,0,b),.119,'59636a',27,8)
   if j%3==0 and y<206:tube(v(y,0,a),v(y+3,0,a),.05,'818b8f',27,7)
  if y<206:tube(v(y,0,pi),v(y+3,0,pi),.05,'818b8f',27,7)
 for j in range(2):
  x=160.84+(-1 if j else 1)*1.74
  for y in range(185,206):rib((x,y),(x,y+1),terrain(x,y)+.062,1,.042,'b3a893',28)
arches()


