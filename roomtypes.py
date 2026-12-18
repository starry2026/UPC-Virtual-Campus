from roomkit import *
# Reusable furnished wings. Clear centre aisles are reserved in each room.
def cabinet(k,x,y,r,w=1.5,hh=1.93,books=False,seed=3):
 t=Kit()
 t.b(0,.174,0,w,.046,hh,'896245',WOOD)
 for s in (-1,1):t.b(s*(w*.5-.031),0,0,.059,.371,hh,OAK,WOOD)
 for i in range(6):
  z=.09+i*(hh-.128)/5
  t.b(0,0,z,w-.052,.381,.039,'bb8c5e',WOOD)
  if i!=5:
   if books:bookrow(t,0,-.081,z+.04,w-.135,seed+i*14)
   else:
    for j in range(3):
     t.b((j-1)*w*.29,-.027,z+.041,w*.26,.278,.21,'d5d6cb' if j else '778796',PAINT)
     t.b((j-1)*w*.29,-.17,z+.102,w*.139,.024,.068,'eeefdf',PAINT)
 if not books:
  for s in (-1,1):
   t.b(s*w*.239,-.188,.132,w*.471,.026,hh-.23,'adbfbf',GLASS)
   t.b(s*.042,-.212,.839,.027,.048,.215,FRAME,METAL)
 t.stop(0,0,w,.376);k.add(t,x,y,0,r)
def bench(k,x,y,n=3,r=0):
 a=Kit()
 for i in range(n):
  u=(i-.5*(n-1))*.534
  a.b(u,0,.435,.49,.475,.071,'537781',CLOTH)
  a.b(u,.21,.49,.489,.079,.407,'618692',CLOTH)
  a.b(u,0,.351,.49,.423,.073,EDGE,METAL)
 for j in (-1,1):a.b(j*(n*.267-.157),0,.007,.062,.348,.355,'86959a',METAL)
 a.stop(0,0,n*.53,.47);k.add(a,x,y,0,r)
def lectern(k,x,y,r=0,c=OAK):
 a=Kit()
 a.b(0,0,.0,.87,.551,.141,FRAME,METAL);a.b(0,0,.13,.735,.422,.87,c,WOOD)
 a.b(0,0,.971,1.008,.613,.092,c,WOOD,pitch=-.11)
 a.b(0,-.219,.217,.627,.021,.696,'eca95d',WOOD)
 a.b(0,-.24,.424,.335,.028,.264,GREEN,PAINT)
 a.sign(0,-.257,.565,.303,.12,'中国石油大学')
 a.bar((-.34,-.12,1.04),(-.26,0,1.388),.019,INK)
 a.post(-.26,0,1.376,.026,.077,INK)
 a.stop(0,0,.982,.61);k.add(a,x,y,0,r)
def poster(k,x,y,z,r=0,w=1.17,h=.83,word='能源与未来',light0=False):
 a=Kit();a.b(0,0,.0,w,.067,h,'bcc1bc',METAL)
 a.b(0,-.044,.023,w-.049,.027,h-.046,'e3ebdd',PAINT)
 a.b(0,-.061,h*.704,w*.953,.014,h*.259,BLUE,PAINT)
 a.sign(-.076*w,-.074,.83*h,.68*w,.114*h,word)
 for i in range(7):
  a.b(-.222*w,-.067,h*(.12+.074*i),(.294+.059*cos(i))*w,.014,.014*h,'48656b',PAINT)
 for i in range(6):
  a.b((.017+.073*i)*w,-.068,.13*h,.049*w,.012,h*(.117+.057*i+.09*sin(i)),SKY if i%2 else GREEN,PAINT)
 if light0:a.b(0,-.108,h,w,.158,.048,SUN,LIGHT)
 k.add(a,x,y,z,r)
def sink(k,x,y,r=0):
 a=Kit()
 a.b(0,0,.069,1.57,.542,.724,'768078',STONE)
 a.b(0,-.009,.786,1.628,.639,.067,'545854',STONE)
 for j in (-1,1):
  u=j*.38
  a.b(u,-.042,.851,.522,.381,.058,IVORY,TILE)
  a.b(u,-.042,.906,.463,.318,.009,'a9b9b7',TILE)
  a.bar((u,.195,.868),(u,.195,1.136),.042,EDGE)
  a.bar((u,.195,1.114),(u,.011,1.114),.042,EDGE)
  a.post(u,-.065,.915,.035,.007,FRAME)
 a.b(0,.274,1.285,1.626,.041,.889,'a9c2ca',GLASS)
 a.b(0,.239,2.21,1.62,.088,.063,SUN,LIGHT)
 a.stop(0,0,1.632,.63)
 k.add(a,x,y,0,r)
def common(W,D,H,kind,seed=0):
 k=Kit(kind);base(k,W,D,H,WOODFLOOR if kind in ('reading','meeting','guest','library') else TILE)
 wallSides(k,W,D,H)
 school=kind in ('class','lecture','lab','meeting')
 if school:
  k.b(0,D,0,W,.16,H-.111,'ebe8dc',WALL)
  k.b(0,D-.154,.824,W*.826,.14,1.638,'909a98',METAL)
  k.b(0,D-.236,.88,W*.814,.069,1.53,'184843',BOARD)
  if kind in ('lecture','meeting','lab'):
   k.b(0,D-.287,.922,W*.539,.085,1.582,'c7dde2',SCREEN)
   k.sign(0,D-.339,1.92,W*.411,.291,'数字石大  ·  智慧课堂' if kind!='lab' else '实验教学中心',GREEN)
   k.b(0,D-.34,1.555,W*.41,.013,.024,'508b95',PAINT)
   k.sign(0,D-.351,1.312,W*.24,.142,'中国石油大学（华东）',INK)
  else:
   k.sign(-.177*W,D-.277,1.91,.319*W,.196,'高等数学     函数与极限','e8e8c6')
   k.sign(-.181*W,D-.278,1.39,.314*W,.167,'f (x) = sin x + cos x','d1dcd2')
   k.b(0,D-.28,1.651,.023,.015,1.407,IVORY,PAINT)
   for j in range(25):
    a=(.057+.011*j)*W
    k.bar((a,D-.281,1.62+.41*sin(.27*j)),(a+.01*W,D-.281,1.62+.41*sin(.27*(j+1))),.015,'e0daac',PAINT,False)
   k.b(.196*W,D-.28,1.55,.29*W,.014,.013,IVORY,PAINT)
   k.b(.188*W,D-.28,1.069,.014,.015,1.18,IVORY,PAINT)
  k.b(0,D-.225,.793,W*.841,.268,.056,EDGE,METAL)
  k.b(1.41,D-.313,.853,.153,.076,.064,'b28a65',CLOTH)
  k.b(0,D-.347,H-.323,W*.586,.245,.129,IVORY,METAL)
  k.b(0,D-.394,H-.367,W*.562,.098,.048,SUN,LIGHT)
 else:bayEnd(k,W,D,H,curtain=kind in ('guest','clinic','office'))
 roomDoor(k,W,H,GREEN if not school else '7d6043',int(school or W>5))
 for j in range(2 if W<5 else 3):
  for x in ([-W*.244,W*.244] if W>=5 else [0]):light(k,x,(j+1)*D/(3 if W<5 else 4),H-.145,min(1.46,W*.38),.253)
 if kind in ('class','lecture'):
  for j in range(max(3,int((D-2.46)/1.17))):
   for a in (-1,1):
    x=a*W*.242;y=1.73+j*1.17
    table(k,x,y,W*.322,.47,.752,'c39b69')
    k.b(x,y+.181,.352,W*.309,.032,.341,'a99473',WOOD)
    for t in (-1,0,1):chair(k,x+t*W*.094,y-.42,pi,'729095' if kind=='class' else '935f4b')
    if (j+seed+(a>0))%3==0:k.b(x,y,.76,.317,.213,.018,'e9e4ce',CLOTH,.12)
  lectern(k,-W*.231,D-1.257)
  k.b(0,D-.739,0,W-.18,1.403,.136,'b79872',WOODFLOOR)
  k.b(0,2.21,H-.552,.39,.496,.166,'e3e0d0',METAL)
  k.post(0,2.21,H-.403,.034,.29,FRAME)
  k.b(0,2.462,H-.511,.167,.035,.092,'8ba7ab',LIGHT)
  poster(k,-W/2+.091,2.5,1.38,pi/2,word='学院公告')
 elif kind=='lab':
  for a in (-1,1):
   for j in range(3):
    x=a*W*.258;y=1.54+2.25*j
    table(k,x,y,W*.34,.977,.883,'63747a')
    k.b(x,y,.034,W*.305,.857,.736,'c4d4d0',PAINT)
    for m in range(4):k.b(x+(m-1.5)*W*.073,y-.439,.124,W*.066,.019,.562,'698d9b',PAINT)
    monitor(k,x+.384,y,.889,0,j==1);chair(k,x+.37,y-.776,pi)
    k.b(x-.508,y,.889,.589,.52,.38,IVORY,PAINT)
    k.b(x-.509,y-.27,1.019,.332,.028,.197,'417487',SCREEN)
    for m in range(3):k.post(x-.619+.128*m,y+.033,1.263,.038,.157,'d6986f',METAL)
  poster(k,W/2-.089,3.,1.26,-pi/2,word='实验室须知')
 elif kind in ('library','reading'):
  if kind=='library':
   for a in (-1,1):
    for i in range(3):
     for j in range(2):
      x=a*(W*.192+j*1.26);y=1.89+i*2.74
      cabinet(k,x,y,0,1.243,2.14,True,seed+39*i+37*j+11*a)
      cabinet(k,x,y+.418,pi,1.243,2.14,True,seed+71*i+57*j+11*a)
      k.tag(x,y-.211,2.228,.759,.15,'中文图书' if a<0 else '专业文献',BLUE)
  else:
   for j in range(3):
    for a in (-1,1):
     x=a*W*.268;y=1.849+j*2.5
     table(k,x,y,W*.33,.896,.787)
     k.b(x,y,.792,W*.306,.057,.419,'86a7a8',PAINT)
     for m in(-1,1):
      for l in(-1,1):
       chair(k,x+m*.57,y+.679*l,0 if l>0 else pi,'546f77')
       k.b(x+m*.569,y+l*.233,.794,.335,.243,.023,'e6decd',CLOTH,.079)
      k.post(x+m*.813,y,.793,.018,.39,FRAME)
      k.b(x+m*.813,y,1.172,.42,.19,.052,SUN,LIGHT)
   plant(k,W/2-.49,D-.55,1.23)
 elif kind in ('dining','food'):
  if kind=='dining':
   for a in (-1,1):
    for j in range(3):
     x=a*W*.269;y=1.608+j*2.477
     table(k,x,y,W*.298,.746,.753,'d4bd90','7a9b97')
     for l in (-1,1):
      for m in (-1,1):chair(k,x+m*.524,y+l*.649,0 if l>0 else pi,('cf9d4e','557d83','be7152')[j%3])
     k.post(x,y,.756,.101,.13,'d8cdad',WOOD)
  else:
   for a in (-1,1):
    x=a*.211*W
    k.b(x,D*.48,0,.394*W,.9,.931,'c4a781',WOOD);k.stop(x,D*.48,.394*W,.9)
    k.b(x,D*.48,.931,.407*W,1.026,.079,'8a9493',STONE)
    k.tag(x,D*.48-.47,2.372,W*.387,.58,['风味面食','特色小炒','家常菜','自选餐'][seed%2*2+int(a>0)],GREEN if a>0 else '82483a')
    for m in range(4):
     k.b(x+(m-1.5)*.568,D*.48,1.03,.505,.42,.07,'c3c8bb',METAL)
     k.b(x+(m-1.5)*.568,D*.48,1.082,.458,.369,.025,['d0923d','598653','bf754c','bc9c55'][m],RUG)
    for j in (-1,1):k.post(x+j*(W*.179),D*.48,1.012,.032,1.176)
    k.b(x,D*.48,1.776,W*.384,.841,.051,'bdbeb9',METAL)
    k.b(x,D*.48-.267,1.732,W*.357,.098,.023,SUN,LIGHT)
    cabinet(k,x,D-.61,0,1.69)
 elif kind=='fitness':
  for s in(-1,1):
   x=s*W*.291
   for j in range(3):
    y=1.729+j*2.47
    k.b(x,y,.06,.912,1.82,.161,FRAME,METAL);k.stop(x,y,.959,1.878)
    k.b(x,y,.215,.647,1.62,.041,INK,RUG)
    for a in(-1,1):
     k.bar((x+.412*a,y+.607,.101),(x+.412*a,y+.309,1.307),.072,EDGE)
     k.bar((x+.412*a,y+.38,1.12),(x+.412*a,y-.261,1.116),.067,INK)
    k.b(x,y+.392,1.192,.86,.276,.166,INK,METAL,pitch=.31)
    k.b(x,y+.331,1.313,.48,.137,.027,'76a998',LIGHT,pitch=.31)
  poster(k,-W/2+.095,D*.47,1.453,pi/2,2.014,.833,'健康校园')
 elif kind in ('wash','shower'):
  for j in (1.26,3.121,4.981):sink(k,-W*.5+.446,j,pi/2)
  for j in range(3):
   y=1.45+j*1.382;x=W*.5-.81
   k.b(x,y-.632,0,1.553,.052,2.116,'b4c4c6',TILE);k.stop(x,y-.632,1.555,.067)
   k.b(x-.386,y-.16,0,.062,.897,2.04,'97a9b1',PAINT,.762);k.stop(x-.388,y-.16,.62,.63)
   if kind=='shower':
    k.bar((x+.581,y,.887),(x+.581,y,2.046),.031,EDGE)
    k.bar((x+.581,y,2.044),(x+.292,y,2.044),.031,EDGE)
    k.post(x+.298,y,2.001,.104,.042,FRAME)
    k.post(x+.15,y,.001,.085,.017,FRAME)
    k.b(x+.581,y,.983,.133,.202,.101,EDGE,METAL)
   else:
    k.post(x+.166,y,.078,.16,.346,'f1f1eb',TILE)
    k.b(x+.166,y,.428,.347,.415,.063,IVORY,TILE)
  k.b(W/2-.75,4.878,0,1.568,.073,2.12,'a7bfbd',TILE);k.stop(W/2-.75,4.878,1.568,.073)
  k.post(.14,D-.63,0,.35,.867,'d6dbd5',PAINT);k.post(.14,D-.63,.86,.297,.038,FRAME);k.stop(.14,D-.63,.74,.74)
 elif kind in ('guest','clinic'):
  for a in (-1,1):
   x=a*W*.285;y=.65*D
   k.b(x,y,0,1.246,2.12,.377,FRAME,METAL);k.b(x,y,.375,1.295,2.135,.188,'f4f2e6',CLOTH)
   k.b(x,y-.265,.562,1.297,1.584,.13,'83a4b6'if kind=='clinic'else 'afae8c',CLOTH)
   k.b(x,y+.709,.564,.872,.45,.134,IVORY,CLOTH);k.stop(x,y,1.32,2.14)
   k.b(x,y+1.081,.397,1.33,.09,.689,OAK,WOOD)
   if kind=='clinic':
    k.post(x+.517,y+.863,.009,.022,1.992)
    k.b(x+.517,y+.863,1.927,.293,.036,.031,FRAME,METAL)
   else:
    light(k,x,y+1.086,1.4,.384,.226)
  cabinet(k,-W/2+.357,1.243,pi/2,1.683)
  table(k,W*.261,1.39,1.488,.541);chair(k,W*.247,1.956)
 elif kind=='meeting':
  for a in (-1,1):
   x=a*W*.204
   table(k,x,D*.483,1.269,D*.643,.82,'9d6948')
   for j in range(5):chair(k,x+.89*a,D*.483+(j-2)*1.054,-a*pi/2,'503c34')
   for j in range(4):k.b(x,D*.483+(j-1.5)*1.05,.824,.333,.46,.024,IVORY,CLOTH)
 else:
  for a in (-1,1):
   x=a*(W/2-.96)
   for j in range(max(1,min(3,int((D-2.1)/2.03)))):
    y=1.62+2.12*j
    table(k,x,y,1.496,.694)
    monitor(k,x,y,.758,0,j%2==0);chair(k,x,y-.621,pi)
    k.post(x+.416,y,.762,.047,.12,'7e938b',TILE)
   if D>6:plant(k,x,D-.57,1.34)
  poster(k,-W/2+.08,D*.55,1.5,pi/2,1.21,.82,'服务指南')
 return k
