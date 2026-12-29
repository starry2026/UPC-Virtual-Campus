"""Street-scale shop windows, low-speed service lane and parked cars.
All of the contents and business names here are invented scene dressing.
The storefront basis is local X along the street, local Y towards the store.
"""
from roomkit import *
from random import Random
PARKED=[(-34.8,0),(-28.4,4),(-14.4,1),(-8.,6),(9.26,5),(22.5,3),(35.,2)]
def car(v):
 k=Kit()
 c=('e0e3dd','576a7f','e7dfcd','35576b','8a4035','bfc5c2','343d41')[v]
 dark='202c35';g='40535e';edge='9aadb0';lamp='d53e27';h=.16 if v in (2,4,6)else .0
 # Body, sill and cutaway side windows. The upper frame length varies
 # between the long-roof cars and the smaller saloons.
 k.b(0,0,.023,4.32,1.769,.023,'484a46',ASPHALT)
 k.b(.03,0,.241,4.441,1.852,.417,c,PAINT)
 k.b(.048,0,.514,4.339,1.788,.329,c,PAINT)
 k.b(-.27,0,.834,2.622,1.764,.199,c,PAINT)
 length=1.975+.41*(h>0)
 k.b(-.254,0,.941,length,1.693,.497+h,g,GLASS)
 k.b(-.254,0,1.425+h,length+.074,1.697,.096,c,PAINT)
 for t in (-1,1):
  x=-.254+t*length/2
  k.b(x+t*.263,0,1.122+.52*h-.417, .081,1.679,.818+.72*h,g,GLASS,pi/2,-t*.772)
  k.b(x+t*.153,0,.861,.411,1.638,.163,g,GLASS)
  k.b(2.243*t,0,.354,.071,1.824,.11,dark,METAL)
  k.b(2.269*t,0,.464,.032,.497,.167,'2e617a' if v%2 else '678472',METAL)
  k.b(-.241,t*.851,.926,.132,.062,.541+h,dark,METAL)
  k.b(.877,t*.941,.985,.184,.214,.123,c,PAINT)
  k.b(.877,t*.955,.981,.136,.222,.035,edge,METAL)
  k.b(.02,t*.927,.313,4.378,.025,.088,dark,METAL)
  k.b(-.2,t*.895,.925,2.736,.037,.037,edge,STEEL)
  for s in (-1,1):
   xx=1.449*s
   k.bar((xx,.685*t,.327),(xx,.968*t,.327),.638,'222a2c',CLOTH)
   k.bar((xx,.955*t,.327),(xx,.987*t,.327),.413,'b2b8b5',METAL)
   k.bar((xx,.985*t,.327),(xx,.992*t,.327),.157,'535756',METAL)
   for a in range(6):
    k.bar((xx,.988*t,.327),(xx+.17*cos(a*pi/3),.988*t,.327+.17*sin(a*pi/3)),.027,'606764',METAL,False)
   k.b(2.215*s,t*.615,.63,.079,.496,.117,'fbefd3' if s>0 else lamp,PAINT)
   k.b(.639*s-.531,t*.921,.767,.216,.035,.041,edge,METAL)
   u=-.254+s*length/2
   k.bar((u+.584*s,.851*t,.912),(u,.823*t,1.452+h),.074,c,PAINT)
 k.b(2.221,0,.577,.047,.74,.143,FRAME,METAL)
 for m in range(3):k.b(2.251,0,.606+.041*m,.019,.743,.014,edge,METAL)
 return k

def layby(k):
 k.b(0,-23.392,.136,81.916,2.728,.024,'90948e',ASPHALT)
 for x,seed in PARKED:
  k.add(car(seed),x,-23.303,.158,pi if seed%3 else 0.)
  for s in (-1,1):
   k.b(x+2.876*s,-23.36,.161,.076,2.548,.008,'f6f0db',PAINT)
   k.b(x,-23.36+s*1.243,.161,5.79,.077,.008,'f6f0db',PAINT)
  for s in (-1,1):
   k.b(x+2.72*s,-24.517,.172,.236,.194,.092,'484c49',METAL)
 for x in (-2.125,15.01,28.848,-21.451):
  k.b(x,-23.381,.154,3.964,2.59,.173,'d6cdb7',STONE)
  k.b(x,-23.381,.318,3.776,2.396,.056,'605840',STONE)
  for i in range(9):
   k.post(x+(i%3-1)*1.183,-23.343+(i//3-1)*.719,.348,.589,.428+.189*sin(4.2*i),'788959' if i%2 else '536e43',CLOTH)

def displays(t,w,word,seed):
 rng=Random(seed)
 colors=['cb8351','649088','ab5652','ead8b7','b0aaa1','52769b','bea150','a4b496','775c4a']
 typ=0 if word in ('书店','文具店','图文快印')else 1 if word in ('便利店','水果店')else 2 if word in ('咖啡简餐','茶饮','烘焙坊')else 3
 wood=['946849','987856','bd895a','92553b'][typ]
 base=['2e5162','53724a','7a503a','983d31'][typ]
 # Recessed pair of glazed windows and continuous framing.
 for s in (-1,1):
  x=s*(.965+w/2-.13)*.5;span=w/2-1.112
  t.b(x,-.264,.214,span,.749,.286,wood,WOOD)
  t.b(x,-.299,.472,span+.097,.867,.093,'d5baa0',STONE)
  t.b(x,.102,.543,span,.092,1.963,'9e7551' if typ!=1 else 'c6b188',WOOD)
  for u in (-1,1):
   t.b(x+u*(span/2+.021),-.262,.26,.082,.749,2.371,FRAME,METAL)
   t.b(x+u*(span/2+.021),-.276,2.252,.133,.757,.027,'efe1b8',LIGHT)
  t.b(x,-.305,2.407,span,.804,.088,wood,WOOD)
  t.b(x,-.564,2.377,span*.957,.089,.037,'fff3cc',LIGHT)
  t.b(x,-.659,.546,span,.032,1.859,'a5d4d1',GLAZE)
  t.b(x,-.697,.541,.041,.041,1.863,'978871',METAL)
  t.b(.123*s,-.116,.919,.048,.044,.574,EDGE,STEEL)
  t.b(.798*s,-.064,.338,.071,.061,2.251,'bcae95',METAL)
  t.b(.469*s,-.103,2.221,.842,.097,.053,'d8bc91',METAL)
  if typ==0:
   for j in range(4):
    z=.602+.412*j
    t.b(x,-.312,z-.042,span,.483,.047,wood,WOOD)
    for i in range(19):
     u=x+span*(i-9)/19;h=rng.uniform(.196,.367)
     t.b(u,-.28,z,span/19-.018,.318,h,rng.choice(colors),CLOTH)
     if (i+j)%3==1:t.b(u,-.447,z+.072,.084,.013,.051,'f4eac7',PAINT)
  elif typ==1:
   for j in range(3):
    z=.617+j*.494
    t.b(x,-.313,z-.041,span,.523,.062,'d8c9a6',WOOD)
    for i in range(11):
     u=x+span*(i-5)/11;c=colors[(j*4+i//3+seed)%len(colors)]
     if word=='水果店':
      t.post(u,-.334,z,.127,.195,['a04936','739548','ffa333','b69c43'][(i//4+j+seed)%4],PAINT)
      t.post(u,-.334,z+.179,.032,.048,'4d743b',PAINT)
     else:
      t.post(u,-.281,z,.094,.279,c,PAINT);t.post(u,-.281,z+.28,.043,.066,'c5c8bd',METAL)
      t.post(u,-.281,z+.094,.098,.107,'ece1bc',CLOTH)
     if i%3==1:t.b(u,-.61,z-.038,.15,.024,.078,'f9e2a8',PAINT)
  else:
   t.b(x,-.247,.558,span,.575,.352,wood,WOOD)
   t.b(x,-.28,.896,span,.635,.059,'f3e5c8',STONE)
   for i in range(5):
    u=x+.49*(i-2)
    t.post(u,-.336,.961,.184,.045,'e9e7db',TILE)
    if typ==2:
     t.post(u,-.327,1.002,.111,.319,colors[(i+seed)%9],PAINT)
     t.post(u,-.327,1.301,.128,.056,'f5eedd',PAINT)
     t.post(u,-.327,1.334,.011,.142,'b95343',PAINT)
    else:
     t.post(u,-.317,1.018,.161,.101,'d4d1c3',TILE)
     t.post(u,-.317,1.118,.154,.026,['c79f4a','a1512f','68843d'][(i+seed)%3],CLOTH)
   label={ '海鲜烧烤':'烤  鱼','手工水饺':'现 包 水 饺','青岛家常菜':'家 常 菜','牛肉面':'手 擀 面','茶饮':'鲜 茶','馄饨':'鲜 肉 馄 饨'}.get(word,'今 日 推 荐')
   t.tag(x,-.065,1.851,1.476,.412,label,base,'ffe6ac')
   for u in (-1,1):
    t.post(x+u*.911,-.317,1.864,.013,.561,FRAME)
    t.post(x+u*.911,-.317,1.675,.164,.216,'a55230' if typ==3 else '99672f',WOOD)
    t.post(x+u*.911,-.317,1.635,.132,.047,'fff1b4',LIGHT)
 if seed%2:
  t.b(-w*.371,-1.73,.169,.819,.113,1.188,wood,WOOD)
  t.b(-w*.371,-1.524,.166,.813,.08,1.177,wood,WOOD,pitch=-.302)
  headline=['新书上架' if word=='书店' else '学生用品','到店特惠','本季新品','今日推荐'][typ]
  t.tag(-w*.371,-1.812,1.086,.762,.248,headline,base,CHALK)
  for i in range(4):t.b(-w*.371,-1.816,.793-i*.123,.519-.218*rng.random(),.013,.023,'ebdeb7',PAINT)
 else:
  plant(t,w*.285,-1.333,1.358,'a29683')
 for dx in (-2.3,2.3):t.b(dx,-.837,2.534,1.742,.067,.038,SUN,LIGHT)

