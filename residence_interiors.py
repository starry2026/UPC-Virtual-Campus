"""Accommodation variants for the Tangdaowan residences, dimensions in metres.
The published price list defines possible types, not typical ratios or room assignments.
"""
from roomtypes import *
from roomcatalog import DORMS

OPTIONS=[(2,), (4,5), (4,2)] + [(4,5)]*6 + [(6,8)]*8 + [(6,4,8),(6,5,4,8)] + [(4,2)]*3
CN={2:'双人间',4:'四人间',5:'五人间',6:'六人间',8:'八人间'}
def profile(k,i,s,j):
 n=DORMS.index(k)+1
 modes=OPTIONS[n-1]
 seq=i*11+(s>0)*3+j*7+n*2
 if n<=9: cap=modes[seq%len(modes)]
 elif n>19:cap=2 if seq%5==1 else 4
 elif n in (18,19):cap=modes[1+(seq//4)%(len(modes)-1)] if seq%4==0 else 6
 else:cap=8 if seq%13==0 else 6
 # Make at least one representative example of each scheme easy to find.
 if i==0 and s==-1 and not j:cap=modes[0]
 kind={2:'双床',4:'上下铺' if n<=9 else '上床下桌',5:'混合床位',6:'上床下桌',8:'上下铺'}[cap]
 if cap==4 and n in (2,3,5) and seq%3==1:kind='上床下桌'
 if cap==2 and n<=3 and seq%4==3:kind='上下铺'
 if cap==4 and 4<=n<=9 and (seq+n)%3==2:kind='双侧上下铺'
 return cap,kind,n in (1,2,3,20,21,22),n>19,(i*5+n+j*5+int(s>0)*2)%(6 if cap==6 else 4)

def washpod(k,W,sign):
 # Recessed wet room. The door faces the entry aisle, not the balcony.
 a=sign;x=a*(W*.5-.785);ix=x-.664*a
 k.inc('bath')
 k.b(x,1.229,.001,1.33,2.201,.017,'949b9c',TILE)
 for y,depth in ((.32,.494),(1.955,.822)):
  k.b(ix,y,0,.091,depth,2.707,'e6e3db',WALL);k.stop(ix,y,.1,depth)
 k.b(ix,1.057,2.139,.098,1.037,.582,IVORY,WALL)
 k.b(x,2.363,0,1.45,.096,2.742,'e4ded1',WALL);k.stop(x,2.363,1.45,.105)
 k.b(x,1.229,2.703,1.459,2.366,.322,'dbdad0',PLASTER)
 for u in (.562,1.558):k.b(ix,u,0,.112,.055,2.177,'5b746e',METAL)
 k.b(ix+.037*a,1.975,0,.042,.762,2.133,'9fb5b0',GLASS)
 k.tag(ix-a*.066,1.94,1.72,.51,.181,'卫浴',GREEN,CHALK,-a*pi/2)
 light(k,x,1.14,2.68,.69,.225)
 k.b(x,.352,.094,1.191,.411,.707,'8b8478',STONE)
 k.b(x,.351,.796,1.211,.454,.061,'484f52',STONE)
 k.b(x,.36,.857,.54,.37,.058,'fcfcf7',TILE)
 k.b(x,.36,.914,.473,.321,.01,'b7cbcc',TILE)
 k.b(x,.135,1.162,1.126,.044,.91,'adc8cd',GLASS)
 k.bar((x,.181,.851),(x,.179,1.084),.023,EDGE)
 k.bar((x,.179,1.084),(x,.35,1.084),.029,EDGE)
 k.stop(x,.335,1.17,.396)
 k.b(x,2.192,.091,.417,.194,.68,'f4f0e5',TILE);k.post(x,1.913,.034,.192,.371,'f7f5ec',TILE)
 k.b(x,1.918,.396,.405,.526,.081,'f4f3eb',TILE);k.stop(x,1.945,.458,.656)
 k.bar((x+a*.583,1.78,.879),(x+a*.583,1.78,2.34),.025,EDGE)
 k.bar((x+a*.583,1.78,2.34),(x+a*.363,1.78,2.34),.025,EDGE)
 k.post(x+a*.362,1.78,2.31,.098,.035,EDGE)
 k.post(x+.071,1.403,.02,.062,.012,FRAME)

def sleepers(k,x,y,side,double,seed,wood):
 # A 1.98 m single or a welded two-tier bunk.
 frame='c8d1c8' if double else wood
 for dx in (-.47,.47):
  for dy in (-.973,.973):k.b(x+dx,y+dy,.012,.051,.051,2.045 if double else .747,frame,METAL if double else WOOD)
 k.stop(x,y,1.025,2.017)
 for h in ([.382,1.719] if double else [.385]):
  idx=k.count.get('bunks',0);c=COLORS[(seed*3+idx*7)%len(COLORS)]
  k.b(x,y,h-.105,.994,1.969,.114,frame,METAL if double else WOOD)
  k.b(x,y,h,.943,1.917,.114,'f4f1e9',CLOTH)
  k.b(x,y-.193,h+.111,.952,1.448,.086,c,CLOTH,tag=91+idx)
  k.b(x,y+.71,h+.108,.711,.364,.126,'e8e5db',CLOTH,.055*side)
  k.b(x,y-.797,h+.198,.906,.256,.072,'e3dace',CLOTH)
  for j in range(3):k.b(x,y-.46+j*.304,h+.195,.926,.023,.009,'d0ddd7',CLOTH)
  k.inc('bunks')
 if double:
  ax=x-side*.489
  for z in (1.951,2.117):k.bar((ax,y-.433,z),(ax,y+.94,z),.035,frame)
  for dy in (-.41,.08,.73):k.post(ax,y+dy,1.714,.019,.402,frame)
  for dy in (-.885,-.516):k.bar((ax-.06*side,y+dy,.025),(ax,y+dy,2.13),.035,frame)
  for j in range(6):k.bar((ax-.05*side,y-.89,.283*(j+1)),(ax-.05*side,y-.51,.283*(j+1)),.03,frame)
 else:
  k.b(x,y+.971,.072,.986,.074,.919,wood,WOOD)
  for j in (-.48,.48):
   k.b(x,y+j,.033,.918,.919,.262,wood,WOOD)
   k.b(x-side*.468,y+j,.179,.025,.214,.021,FRAME,METAL)
  for i in range(5):k.b(x+i*.195-.393,y+.931,.578,.016,.016,.331,'a77e55',WOOD)

def desks(k,W,side,y0,y1,num,wood,seed):
 step=(y1-y0)/num
 for i in range(num):
  y=y0+(i+.5)*step;x=side*(W*.5-.437);a=side
  k.inc('desks');table(k,x,y,.645,step-.03,.765,wood,'80918e')
  chair(k,x-a*.622,y,-a*pi/2,('637e86','586e75','ab805d','577d66')[(i+seed)%4])
  k.b(x+a*.215,y,1.006,.22,step-.03,.623,wood,WOOD)
  k.b(x+a*.083,y,1.214,.314,step-.022,.051,wood,WOOD)
  k.b(x+a*.083,y,1.71,.314,step-.022,.05,wood,WOOD)
  k.b(x+a*.099,y+step*.466,.775,.324,.038,.949,wood,WOOD)
  k.b(x-.03*a,y,1.191,.03,step*.731,.022,'ffe8bc',LIGHT)
  bookrow(k,x+.075*a,y,1.268,min(.62,step-.121),i+11*seed,-a*pi/2)
  if step>.775 and (seed+i)%3==0:monitor(k,x-.04*a,y,.771,-a*pi/2,True)
  else:
   k.b(x-a*.118,y,.772,.281,min(.364,step*.676),.032,'c5d7cf',CLOTH,.064)
   k.b(x-a*.112,y,.803,.268,min(.336,step*.65),.007,'f9f0d9',CLOTH,.064)
   k.post(x+a*.067,y+.245,.773,.042,.184,COLORS[(seed+i)%10])
   k.bar((x-a*.09,y-.137,.818),(x-a*.16,y+.031,.818),.014,INK,PAINT)

def wardrobe(k,W,side,start,end,c):
 if end-start<.35:return
 x=side*(W*.5-.427);y=(start+end)/2
 k.stop(x,y,.66,end-start)
 k.b(x,y,0,.654,end-start,2.085,c,WOOD)
 for j in (-1,1):
  v=y+j*(end-start)*.248
  k.b(x-side*.34,v,.075,.03,(end-start)*.479,1.983,'ddc69f',WOOD)
  k.b(x-side*.367,y+j*.072,.863,.035,.018,.304,'5b6768',METAL)
  if end-start>.8:k.b(x-side*.365,v,1.791,.013,.175,.082,'e8e5d7',PAINT)
 k.b(x,y,2.089,.51,(end-start)*.797,.269,'8499a7',CLOTH)

def residence(W,D,H,cap,kind,wet,grad,seed):
 sign=1 if seed%2==0 or wet else -1
 high=[]
 if kind=='混合床位':high=[(2,-sign)]
 if kind=='上床下桌':high=[(j,s) for j in range(3-cap//2,3)for s in (-1,1)]
 title=CN[cap]+' · '+kind+(' · 独卫' if wet else '')
 k=dorm(W,D,H,seed,grad,(title,high))
 w=('b88152','ca9d73','996442')[seed%3]
 if wet:washpod(k,W,sign)
 elif cap<6 and kind in ('双床','上床下桌'):wardrobe(k,W,sign,.211,2.26,w)
 if kind=='双床':
  for s in (-1,1):
   sleepers(k,s*(W*.5-.617),5.461,s,False,seed,w)
   desks(k,W,s,2.517,4.368,1,w,seed+(s==1))
   if s!=sign:wardrobe(k,W,s,.286,2.335,w)
 elif kind=='双侧上下铺':
  for s in (-1,1):
   sleepers(k,s*(W*.5-.621),5.528,s,True,seed,w)
   wardrobe(k,W,s,.347,1.547,w)
   desks(k,W,s,1.678,4.349,2,w,seed+(s==1))
 elif kind=='上下铺' or cap==5:
  for s in ((-1,1) if cap==8 else (sign,)):
   for i in range(cap//2 if cap<5 else 2):
    sleepers(k,s*(W*.5-.621),5.528-2.048*i,s,True,seed,w)
  if cap==8:
   for s in (-1,1):desks(k,W,s,.182,2.419,4,w,seed+(s==1))
  else:
   if not wet:wardrobe(k,W,sign,.353,2.219,w)
   if cap==2:wardrobe(k,W,sign,2.483,4.397,w)
   desks(k,W,-sign,.313,4.331,4 if cap==5 else cap,w,seed)
   if cap!=5:wardrobe(k,W,-sign,4.516,6.53,w)
 elif cap==4:wardrobe(k,W,-sign,.325,2.257,w)
 if cap==6 and seed%2:
  for i in (-1,1):
   k.b(i*.978,D-.553,.008,.432,.247,.36,'577888' if i>0 else 'bf9068',CLOTH)
   k.stop(i*.978,D-.525,.418,.212)
 if grad and cap==2:poster(k,-W*.5+.117,5.494,1.271,pi/2,1.009,.681,'研究计划')
 if not grad:
  k.b(-1.17,D+.833,.0,.609,.556,.632,'b8c7ce',PAINT);k.stop(-1.17,D+.833,.628,.573)
  k.b(-1.17,D+.84,.631,.627,.569,.04,'748d96',METAL)
 student_life(k,W,D,H,cap,kind,sign,grad,seed,wet,high)
 assert k.count['bunks']==k.count['desks']==cap,(title,k.count)
 return k

def laundry(W,D,H,seed):
 k=Kit('自助洗衣房');base(k,W,D,H,TILE);wallSides(k,W,D,H)
 roomDoor(k,W,H,GREEN);bayEnd(k,W,D,H)
 for s in (-1,1):
  for i in range(4):
   x=s*(W/2-.535);y=1.494+1.116*i
   k.stop(x,y,.907,.864);k.b(x,y,.02,.831,.844,1.141,'e4e9e3',PAINT)
   k.b(x-s*.434,y,.882,.023,.765,.187,FRAME,METAL)
   k.b(x-s*.456,y+.149,.941,.022,.266,.074,'98dbdb',LIGHT)
   for z,c,r in ((.431,EDGE,.321),(.461,'374647',.264),(.474,'536778',.208)):
    k.b(x-s*z,y,.51-.033,r*2,r*2,.048,c,GLASS,s*pi/2,-pi/2,cyl=1)
   k.b(x,y,1.163,.888,.919,.044,'c89b68',WOOD)
   k.inc('machines')
  k.tag(s*(W/2-.14),3.128,2.013,1.295,.307,'洗衣区' if s==1 else '烘干区',GREEN,CHALK,-s*pi/2)
  light(k,s*.93,3.681,H-.143,1.273,.262)
 sink(k,0,D-.432)
 return k

def canopy(k,x,y,side,h,seed,low=False):
 # Telescopic curtain rail, pleated return and small tie. Leave access at the ladder.
 u=x-side*.518;drop=.86 if low else .763
 z=h+drop
 k.bar((u,y-.921,z),(u,y+.94,z),.023,'a4aca8')
 for v in (-.918,.934):k.post(u,y+v,h-.074,.013,drop+.104,'a4aca8')
 k.bar((u,y+.925,z),(x+side*.411,y+.925,z),.023,'afb7b4')
 shades=(('467087','6a8fa3'),('ad8d79','ceab91'),('98a7a0','b9c7c0'),('42516b','566580'),('baa98c','cabca2'),('55776f','89a399'))
 c=shades[seed%len(shades)]
 count=9 if seed%3 else 16
 for j in range(count):
  v=y+.902-j*.052;dx=.024*(1 if j%2 else -1)
  k.b(u+dx,v,z-drop,.061,.078,drop-.054,c[j%2],CLOTH,(-1)**j*.35)
  if j%2==0:k.post(u,v,z-.075,.017,.083,'d3d0c5',METAL)
 k.b(u-side*.044,y+.919-count*.026,z-drop*.6,.057,count*.052+.026,.071,'eddfce',CLOTH)
 for j in range(8):
  k.b(u+side*(.069+j*.106),y+.956+.024*(-1)**j,z-drop,.124,.065,drop-.047,c[j%2],CLOTH)

def student_life(k,W,D,H,cap,kind,sign,grad,seed,wet,high):
 # Always keep a clear central path to the window or to the loggia.
 palette=[('496781','6b89a7','3c546d'),('686e60','a6ad86','4e6158'),('9d7a63','ba9073','835345'),('756c72','a68e96','644d60'),('586e81','829ba4','314857'),('78837b','8fa89f','507266')]
 tone=palette[seed%len(palette)]
 for part in k.boxes:
  if part[9]==CLOTH and part[1]>D-.39 and part[5]>1.12:
   part[8]=int(tone[int(abs(part[0])*53.)%3],16)
  if part[9]==TILE and part[3]>=W-.01 and abs(part[1]-D/2)<.02:
   part[8]=int(('cabfae','d2d1c6','bcafa3','d7cabb')[seed%4],16)
  if part[9]==WALL and part[5]>2.45:part[8]=int(('f0efdf','eceae2','e8e2d8','e5eae7')[seed%4],16)
 k.b(0,1.56,.006,1.022,.556,.013,tone[0],RUG)
 for i in range(6):k.b(0,1.376+i*.068,.019,1.018,.009,.004,tone[1],CLOTH)
 for m,(j,s) in enumerate(high):
  x=s*(W/2-.612);y=.323+(j+.5)*min(2.09,(D-.74)/3)
  if (seed+m*2)%5 in (1,2,4):canopy(k,x,y,s,2.047,seed+2*m)
  if (seed+m)%2==0:
   # A bag hung from the wardrobe, not a collision post in the aisle.
   u=x-s*.211
   k.b(u,y+.462,.841,.196,.322,.379,tone[(m+1)%3],CLOTH)
   k.b(u-s*.092,y+.457,.868,.094,.269,.179,tone[0],CLOTH)
   k.b(u-s*.148,y+.462,1.013,.014,.214,.014,'c8c2ab',METAL)
   k.bar((u,y+.36,1.178),(x-s*.088,y+.393,1.328),.025,FRAME)
   k.bar((u,y+.543,1.184),(x-s*.088,y+.393,1.328),.025,FRAME)
  if (seed+m)%3==2:
   u=x+s*.364
   k.b(u,y-.344,1.362,.022,.412,.26,'d7c2a4',WOOD)
   for v in range(3):k.b(u-s*.017,y-.484+.138*v,1.404+.013*(v%2),.012,.106,.146,('db9765','f2e4b4','87afb7')[v],PAINT)
 if kind in ('上下铺','混合床位','双侧上下铺'):
  sides=(-1,1) if cap==8 or kind=='双侧上下铺' else (sign,)
  for s in sides:
   for j in range(1 if cap==2 or kind=='双侧上下铺' else 2):
    u=s*(W/2-.621);v=5.528-j*2.048
    canopy(k,u,v,s,1.876,seed+j+int(s>0))
    if (j+seed+(s>0))%2==0:canopy(k,u,v,s,.569,seed+j+1,True)
    for v0 in (-.527,.403):
     k.b(u,v+v0,.03,.777,.804,.213,tone[j%3],CLOTH)
     k.b(u-.385*s,v+v0,.105,.023,.17,.034,EDGE,METAL)
 elif kind=='双床':
  for s in (-1,1):
   for j in range(3):
    x=s*(W/2-.106);y=4.992+j*.438
    k.b(x,y,1.215,.036,.359,.484,'bd915e',WOOD)
    k.b(x-.023*s,y,1.259,.018,.304,.402,('94acb4','dac7a7','78887a')[j],CLOTH)
    for m in range(5):k.b(x-.041*s,y-.082+.042*m,1.322,.024,.042,.082+.023*m,'f6e8d2',PAINT)
   k.b(s*(W/2-.623),4.939,.702,.944,.346,.041,tone[1],CLOTH)
 if not grad:
  u=1.275
  k.bar((.689,D+.658,H-.517),(1.799,D+.658,H-.517),.036,EDGE)
  for i in (-1,1):k.post(u+.464*i,D+.658,H-.517,.017,.37,EDGE)
  for i in range(3):
   x=u+.277*(i-1)
   z=H-.621
   k.bar((x,D+.643,z+.119),(x,D+.643,z-.034),.014,EDGE)
   for s in(-1,1):
    k.bar((x,D+.645,z),(x,D+.644+s*.193,z-.106),.016,'545853',METAL)
   if (i+seed)%4:
    k.b(x,D+.64,z-.71,.07,.364,.602,('d8d7c6',tone[0],tone[1])[i],CLOTH)
    k.b(x,D+.64,z-.284,.072,.521,.182,('d8d7c6',tone[0],tone[1])[i],CLOTH)
  for i in (-1,1):
   k.post(-1.167+.156*i,D+.796,.67,.061,.237,'a0b0b6'if i<0 else '80a293',PAINT)
   k.post(-1.167+.156*i,D+.796,.901,.035,.071,'e4ede3',PAINT)
 else:
  for s in(-1,1):
   t=Kit();plant(t,0,0,.414,'bf9c72')
   t.blocks.clear();k.add(t,s*.914,D-.117,.788)
 if seed%3==0:
  x=sign*(W/2-.589)
  k.b(x,D-.614,.014,.514,.281,.64,tone[0],CLOTH)
  for v in (-1,1):k.post(x+.135*v,D-.61,.648,.014,.263,'95a3a0')
  k.b(x,D-.61,.881,.311,.037,.038,FRAME,METAL);k.stop(x,D-.614,.539,.303)
 k.inc('variant',1)

def sports_bay(W,D,H,kind,left,right,j):
 # Adjacent teaching bays join across open sides as a shared practice hall.
 k=Kit('乒乓球室'if kind=='pingpong'else '健美操房')
 base(k,W,D,H,WOODFLOOR);bayEnd(k,W,D,H)
 roomDoor(k,W,H,BLUE,1)
 for s,wall in ((-1,left),(1,right)):
  if wall:
   x=s*(W/2-.039)
   k.b(x,D/2,.004,.079,D,H-.138,'e4dfd2',WALL)
   k.b(x-s*.046,D/2,.023,.039,D-.117,1.099,'426884',CLOTH)
   k.stop(x,D/2,.082,D)
   if kind=='dance':k.b(x-s*.07,D/2,.341,.057,D-.15,2.127,'92adbb',GLASS)
  else:k.b(s*(W/2-.02),D/2,H-.382,.04,D,.258,'e5e2d8',PLASTER)
 for y in (1.742,D-1.713):light(k,0,y,H-.166,1.82,.361)
 if kind=='pingpong':
  y=D*.552
  table(k,0,y,1.525,2.74,.76,'1e566f')
  for s in (-1,1):
   k.b(s*.755,y,.762,.022,2.74,.004,CHALK,PAINT)
   k.b(0,y+s*1.36,.762,1.52,.02,.004,CHALK,PAINT)
   k.post(s*.82,y,.715,.021,.239,INK)
  k.b(0,y,.764,.009,2.74,.003,CHALK,PAINT)
  k.b(0,y,.772,1.664,.012,.145,'334552',CLOTH)
  k.b(0,y,.909,1.668,.019,.014,CHALK,CLOTH)
  k.post(.357,y-.949,.768,.092,.016,'ac4033',CLOTH)
  k.b(.361,y-1.056,.77,.033,.104,.026,OAK,WOOD)
  k.post(.112,y-1.12,.77,.019,.034,IVORY,PAINT)
  k.inc('pingpong')
 else:
  for i in (-1,1):
   for m in (2.37,5.325):k.b(i*.855,m,.003,.668,1.784,.027,('547285','718982','aa7468')[j%3],RUG)
  k.b(0,D-.291,.876,W-.01,.047,.057,'af8559',WOOD)
  for s in (-1,1):k.post(s*1.421,D-.286,.022,.027,.871,FRAME)
 return k


