"""Public-side details at both northern gates. All storefronts are illustrative.
Local x is along the facade; the visitor looks in local +y.
"""
from roomkit import *
from street_detail import displays,layby,PARKED
ROOT=Path('data')/'district'
def station():
 k=Kit('街区 · 石油大学站 D 口')
 steel='405463';rail='c1cecb';blue='114e69';sand='c7bfaf'
 k.b(0,0,.037,8.46,17.35,.287,'938e84',STONE)
 k.b(0,0,.32,8.202,17.19,.083,'b6b4a9',STONE)
 for j in range(3):
  k.b(0,-8.67-j*.391,.018,8.17,.401,.316-j*.098,sand,STONE)
  k.b(0,-8.86-j*.391,.325-j*.098,8.22,.022,.025,'e5c999',METAL)
 k.b(0,-.17,.406,6.94,13.282,.02,'293436',ASPHALT)
 for i in range(19):
  k.b(-1.215,-6.45+i*.329,.41,3.7,.317,.022,('8f8a80','797672','625f5a','535055','464546','373738','303335')[min(6,i//2)],STONE)
 for s in (-1,1):
  k.b(s*3.816,.019,.372,.544,16.996,1.011,'898c85',STONE)
  k.b(s*3.816,.019,1.386,.591,17.01,.084,steel,STEEL)
  k.b(s*3.832,.019,1.438,.042,16.829,2.241,'6da2af',GLAZE)
  for j in range(9):
   y=-8.23+2.055*j
   k.b(s*3.813,y,1.437,.15,.15,2.473,rail,METAL)
  for h in (1.533,2.676,3.609):
   k.b(s*3.808,.019,h,.123,16.98,.066,steel,METAL)
  for f in (s*3.41,1.72+.91*s):
   for y in (-7.99,-6.1,-4.1):
    k.post(f,y,.382,.041,.892,rail,STEEL)
   k.bar((f,-8.34,1.282),(f,-3.83,1.282),.078,rail,STEEL)
   k.bar((f,-3.83,1.282),(f,-.23,.451),.073,rail,STEEL)
 for x in (-.02,1.41,2.886):
  k.b(x,-5.221,.414,.151,4.053,.87,steel,METAL)
  k.b(x,-5.221,1.292,.201,4.107,.063,'1a2632',METAL)
 k.b(0,2.123,.379,7.76,.096,3.433,'26353c',GLASS)
 for i in range(5):
  k.b(0,i*2.021-2.34,3.241+i*.057,7.481,.071,.13,'61717a',METAL)
  k.b(0,i*2.021-2.34,3.222+i*.057,5.631,.066,.054,SUN,LIGHT)
 for j in range(7):
  x=(j-3)*1.266;t=(3-abs(j-3))*.101
  k.b(x,0,3.708+t,1.302,18.478,.098,'66949b',GLAZE)
  k.b(x-.604,0,3.643+t,.095,18.454,.232,steel,METAL)
 for j in range(10):
  y=-9.082+j*2.013
  k.b(0,y,3.64,8.977,.122,.244,steel,STEEL)
  k.b(0,y,3.885,6.106,.122,.172,rail,METAL)
 for a in (-1,1):
  k.b(4.408*a,0,3.611,.19,18.474,.37,steel,STEEL)
  k.b(3.778*a,-8.455,.369,.724,.637,3.41,'7c8587',STONE)
  k.b(3.778*a,-8.787,.862,.463,.052,2.12,'1c4e62',PAINT)
  k.b(3.778*a,-8.824,2.391,.287,.042,.279,'e7a947',LIGHT)
 k.b(0,-9.129,3.172,8.91,.274,1.082,blue,PAINT)
 k.b(0,-9.271,3.154,8.9,.029,.06,'f0ab3a',LIGHT)
 k.tag(-3.707,-9.31,3.744,.932,.886,'1','d59836',CHALK)
 k.sign(-.555,-9.302,3.892,3.689,.493,'石油大学站',CHALK)
 k.sign(-.555,-9.31,3.424,4.731,.237,'China University of Petroleum',CHALK)
 k.tag(3.508,-9.311,3.744,1.049,.872,'D','174359','ffcf65')
 k.b(0,-9.157,4.257,9.002,.376,.149,'d6e0de',METAL)
 k.b(0,-9.122,3.112,7.17,.115,.039,SUN,LIGHT)
 # Free-standing wayfinding pylon, lit station name and tactile paving.
 k.b(-5.138,-10.2,.076,1.128,.643,.231,'84827c',STONE)
 k.b(-5.138,-10.2,.307,.769,.337,3.864,steel,METAL)
 k.tag(-5.138,-10.394,3.645,.836,.943,'D',blue,'ffdc76')
 k.tag(-5.138,-10.394,2.901,.836,.569,'地铁',blue,CHALK)
 for j,ch in enumerate('石油大学站'):k.sign(-5.138,-10.389,2.345-.405*j,.346,.344,ch,CHALK)
 for i in range(27):
  k.b(-.62,-10.142-.313*i,.122,.416,.304,.029,'d3b04c',TILE)
 return k
def shelter():
 k=Kit()
 k.b(0,0,.04,18.784,3.273,.154,'bcb9b2',TILE)
 for s in (-1,1):
  k.b(s*5.745,.745,.14,5.271,.117,2.289,'89b6bd',GLAZE)
  k.b(s*5.746,-.074,.632,4.464,.366,.102,'ab7952',WOOD)
  for dx in (-1.66,.021,1.66):k.b(s*5.746+dx,-.074,.186,.083,.356,.461,FRAME,METAL)
 for x in [-8.19,-5.42,-2.799,0,2.799,5.42,8.19]:
  k.post(x,.732,.144,.083,2.831,FRAME,METAL)
  k.bar((x,.73,2.212),(x,-.961,2.807),.101,FRAME,METAL)
 k.b(0,.707,.542,5.463,.137,1.696,'ecede3',PAINT)
 k.b(0,.593,1.79,5.482,.082,.382,'165065',PAINT)
 k.sign(0,.54,1.984,3.587,.261,'石油大学北门',CHALK)
 for i in range(4):
  k.b(.013,.607,1.486-i*.252,4.773,.026,.046,('2f8666','ca8824','30618e','c14f43')[i],PAINT)
  for j in range(15):
   k.b(-2.21+j*.314,.587,1.43-i*.252,.089,.035,.116,'406b7a',PAINT)
 k.b(0,0,2.822,17.203,2.943,.15,'47616b',METAL)
 k.b(0,-1.422,2.777,17.328,.156,.297,'1d5364',METAL)
 k.b(0,-1.539,2.798,17.278,.037,.042,'e1a741',LIGHT)
 k.sign(0,-1.531,2.964,3.428,.193,'石油大学北门   ·   公交站')
 for i in range(-3,4):k.b(i*2.422,-.317,2.781,1.394,.139,.044,CHALK,LIGHT)
 k.post(-8.984,-.436,.052,.062,3.171,EDGE,STEEL)
 k.tag(-8.984,-.436,2.351,.837,1.541,'公交',BLUE,CHALK)
 return k
def cycle(seed):
 k=Kit();c=['deaf41','3f7cac','d97a37','21867e'][seed%4]
 for t in (-.563,.563):
  def dot(a):return t+.308*cos(a),0.,.343+.308*sin(a)
  for j in range(12):
   p=dot(j*tau/12);q=dot((j+1)*tau/12)
   k.bar(p,q,.044,'283034',METAL,False)
   if j%3==0:k.bar((t,0,.343),p,.012,EDGE,METAL,False)
  k.bar((t,0,.343),(t-.131,0,.826),.052,c,METAL)
 for p,q in [((-.566,0,.343),(-.026,0,.284)),((-.026,0,.284),(.424,0,.773)),((-.026,0,.284),(-.205,0,.885)),((-.197,0,.627),(.424,0,.773)),((-.566,0,.343),(-.205,0,.765)),((.416,0,.71),(.39,0,1.061)),((.39,-.286,1.061),(.39,.286,1.061))]:
  k.bar(p,q,.048,c,METAL)
 k.b(-.184,0,.845,.281,.206,.071,'242e33',CLOTH)
 k.b(.632,0,.698,.312,.351,.211,'475b5c',METAL)
 return k
def cycles(k,x,y,n,angle):
 t=Kit()
 for j in range(n):
  X=.909*(j-.5*(n-1))
  t.bar((X,-.599,0),(X,-.599,.33),.062,EDGE,METAL)
  t.bar((X-.203,-.611,.345),(X+.201,-.611,.345),.049,EDGE,METAL)
  if j%7!=5:t.add(cycle(j),X,.039,.028,pi*.5+.093*sin(j))
 k.add(t,x,y,.14,angle)
def planter(k,x,y,L):
 k.b(x,y,.145,L,1.244,.376,'8f8b7f',STONE)
 k.b(x,y,.517,L+.104,1.337,.103,'e1dbcb',STONE)
 k.b(x,y,.618,L-.241,1.031,.077,'5f5643',STONE)
 for j in range(int(L*2)):
  c=['536538','637545','6c8643','52663e'][j%4]
  k.b(x+.29-L/2+.497*j,y,.664,.561,1.064,.427+.076*cos(j),c,CLOTH,.061*sin(j))
def parasol(k,x,y,c):
 k.post(x,y,.154,.228,.092,'525a57',METAL);k.post(x,y,.214,.036,2.69,'d4cdb4',METAL)
 k.post(x,y,.849,.583,.079,'ba8b54',WOOD)
 for i in range(5):k.post(x,y,2.343+.096*i,1.867-i*.379,.109,c,CLOTH)
 for s in (-1,1):
  for t in (-1,1):
   k.post(x+.617*s,y+.631*t,.161,.055,.411,FRAME,METAL)
   k.post(x+.617*s,y+.631*t,.573,.257,.096,'a56b42',WOOD)
def street():
 k=Kit()
 k.b(0,-14.03,.021,82.08,28.832,.114,'c6bfb1',STONE)
 k.b(0,-18.342,.136,82.114,7.212,.021,'777a78',ASPHALT)
 for side in (-1,1):k.b(0,-18.342+side*3.478,.156,82.114,.109,.012,'ede9d7',PAINT)
 for i in range(-10,11):k.b(3.875*i,-18.342,.156,1.726,.097,.012,CHALK,PAINT)
 layby(k)
 for j in range(-4,5):
  x=j*8.378
  planter(k,x,-11.971,4.375)
  if j%2==0:
   parasol(k,x,-5.435,('1d6d61','b55e41','d9954e','5b8290','c54f35')[j//2+2])
  else:cycles(k,x,-8.33,5,0)
  if j%3==0:
   k.post(x+3.633,-12.193,.159,.101,5.827,FRAME,METAL)
   k.b(x+3.633,-12.193,5.986,1.854,.251,.071,FRAME,METAL)
   k.b(x+3.633,-12.193,5.947,1.557,.211,.041,'f6dfb4',LIGHT)
  k.b(x,-25.24,.129,5.234,.83,.343,'a09e92',STONE)
  k.b(x,-25.24,.473,5.274,.88,.087,'b88c61',WOOD)
 for j in range(12):
  k.b(-39.-.476*j,-12.77,.072,.328,26.254,.071,'c7beae',STONE)
 return k
def frontage():
 k=Kit('街区 · 校门交通与沿街店面')
 signs=json.loads((ROOT/'geometry.json').read_text('utf8'))['signs']
 words=['手工水饺','烘焙坊','青岛家常菜','咖啡简餐','水果店','牛肉面','砂锅米线','书店','图文快印','便利店','茶饮','面馆','海鲜烧烤','云吞铺','文具店','馄饨','馒头铺']
 for x,y,z,a,w,code in signs:
  word=words[(code*5+3)%len(words)]
  k.sign(x,y,z,min(w*.761,.853*len(word)),.484,word,'fff0c8',a)
  if y<761 and 242<x<389:
   c,s=cos(a),sin(a)
   t=Kit()
   displays(t,w,word,code)
   k.add(t,x,y,z-3.064,a)
 obs=[]
 def place(m,x,y,a,z=0):k.add(m,x,y,z,a)
 def blocked(x,y,a,w,d):
  obs.append([[round(x+u*cos(a)-v*sin(a),3),round(y+u*sin(a)+v*cos(a),3)]for u,v in [(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]])
 r=pi*.5-.157
 place(station(),-223.47,742.88,r)
 blocked(-223.47,742.88,r,8.24,17.371)
 k.b(-218.441,742.173,.028,30.163,11.91,.095,'b7b4a8',TILE,-.157)
 cycles(k,-200.716,743.269,8,-.157);blocked(-200.716,743.269,-.157,7.36,1.89)
 place(shelter(),318.372,687.334,pi-.11)
 blocked(318.455,686.603,-.11,16.515,.203)
 cycles(k,331.457,685.831,7,-.111);blocked(331.457,685.831,-.111,6.48,1.91)
 place(street(),336.715,738.048,-.155858)
 for j in range(-4,5):
  x=8.378*j;theta=-.155858
  for y,w,d in ((-11.971,4.38,1.3),(-25.24,5.26,.88),(-5.435 if j%2==0 else -8.33,1.72 if j%2==0 else 4.55,1.926)):
   blocked(336.715+x*cos(theta)-y*sin(theta),738.048+x*sin(theta)+y*cos(theta),theta,w,d)
 for x,y,z,a,w,code in signs:
  if y<761 and 242<x<389:
   for s in (-1,1):
    u=s*(.965+w/2-.13)*.5;v=-.298
    blocked(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),a,w/2-1.078,.824)
   u,v=(-w*.371,-1.73) if code%2 else (w*.285,-1.333)
   blocked(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),a,.821,.311)
 theta=-.155858
 for x,w,d in [(x,4.53,1.924)for x,_ in PARKED]+[(u,3.964,2.589)for u in (-2.125,15.01,28.848,-21.451)]:
  y=-23.339
  blocked(336.715+x*cos(theta)-y*sin(theta),738.048+x*sin(theta)+y*cos(theta),theta,w,d)
 # Crossing aligns to the existing northern gate paths, keeping vehicle lanes clear.
 for i in range(19):
  y=693.592+i*1.082
  k.b(283.652+(y-702.)*.112,y,.069,4.806,.527,.016,'e3e4d9',PAINT,-.11)
 for j in range(3):
  k.b(286.586+3.182*j,728.428,.027,3.271,29.476,.089,'b6b4a5',STONE,-.11)
 (ROOT/'ground.json').write_text(json.dumps(obs,separators=(',',':')),'utf8')
 return k

