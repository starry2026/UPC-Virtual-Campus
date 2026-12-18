"""Small exterior fittings placed from the original wall planes and lintels."""
from roomkit import *

def drain(h,depth):
 k=Kit('外窗 · 雨水斗、立管和固定箍')
 pipe='9caba9' if depth<.5 else '919e99'
 narrow='647273'
 steel='626c6b'
 y=-(depth+.108)
 k.post(0,y,.447,.064,h-.662,pipe,METAL)
 k.post(0,y,.397,.083,.197,narrow,METAL)
 k.bar((0,y,.453),(0,y-.214,.257),.127,pipe)
 k.bar((0,y-.193,.278),(0,y-.317,.278),.127,pipe)
 k.bar((0,y-.311,.278),(0,y-.322,.278),.111,'364243')
 # Recessed floor drain, removable grille and a narrow reveal around it.
 k.b(0,y-.31,.16,.36,.444,.024,'576263',METAL)
 for j in range(7):k.b((j-3)*.045,y-.31,.185,.018,.35,.012,steel,STEEL)
 for z in np.arange(.888,h-.4,1.646):
  k.b(0,y+.079,z,.141,.174,.062,steel,METAL)
  k.post(0,y,z-.012,.076,.098,narrow,STEEL)
  k.post(0,y,z+.054,.078,.014,'c7cbc1',STEEL)
  for side in (-1,1):k.b(.082*side,y+.016,z,.032,.074,.043,steel,METAL)
 for z in np.arange(2.667,h-.65,3.29):
  k.post(0,y,z,.074,.128,pipe,STEEL)
  k.post(0,y,z+.097,.079,.019,narrow,METAL)
 k.b(0,y+.079,h-.23,.373,.42,.338,pipe,METAL)
 k.b(0,y+.079,h+.061,.413,.477,.054,narrow,STEEL)
 k.b(0,y+.09,h-.28,.267,.358,.061,steel,METAL)
 return k

def vent():
 k=Kit('外窗 · 通风百叶和挡水檐')
 k.b(0,-.052,.012,.592,.117,.387,'394848',METAL)
 for i in range(7):
  k.b(0,-.117,.049+.046*i,.562,.061,.018,'93a09b',METAL,pitch=.328)
 for s in (-1,1):k.b(s*.303,-.081,0,.021,.13,.418,'939e9a',METAL)
 k.b(0,-.104,.396,.697,.21,.042,'788784',STEEL,pitch=.109)
 k.b(0,-.091,-.006,.646,.19,.036,'9ca4a0',METAL)
 return k

def cap(length):
 k=Kit('外窗 · 屋顶压檐和披水')
 # Top of the existing parapet is 0.57 m above the original wall.
 k.b(0,-.121,.548,length+.044,.306,.053,'aab1b2',METAL)
 k.b(0,-.261,.478,length+.052,.026,.079,'8c9b99',STEEL)
 k.b(0,-.264,.469,length+.049,.022,.015,'666f71',METAL)
 n=ceil(length/2.92)
 for j in range(1,n):
  u=length*(j/n-.5)
  k.b(u,-.12,.599,.032,.322,.012,'84918f',METAL)
  k.b(u,-.277,.485,.028,.016,.118,'777d7d',METAL)
 return k

def entrance_hardware(k,e):
 w,h=e['opening']
 if e['id'] in (123,124,125):return
 # Lintel with microwave sensor, photocells, mounting plates and security screws.
 y=-.28 if e['id']<104 else -.219
 k.b(0,y+.081,h-.041,w+.119,.196,.093,'697679',METAL)
 k.b(0,y-.022,h-.069,.338,.098,.108,'344146',METAL)
 k.b(0,y-.062,h-.052,.274,.038,.076,'122931',GLASS)
 k.b(.093,y-.082,h-.042,.022,.008,.012,'77cebd',LIGHT)
 for s in (-1,1):
  x=s*(w*.5+.009)
  k.b(x,y+.062,.398,.042,.114,.086,'273839',METAL)
  k.b(x,y+.009,.424,.026,.027,.021,'17292d',GLASS)
  for z in (.815,1.611,2.311):
   k.b(x,y+.088,z,.064,.037,.046,'778682',STEEL)
   for m in (-1,1):k.b(x+.019*m,y+.063,z+.017,.009,.014,.009,'374247',METAL)
 # Illuminated drip edge focuses a warmer strip across the threshold.
 for s in (-1,1):
  x=s*w*.298
  k.b(x,y-.018,h-.043,.411,.171,.086,'566568',METAL)
  k.b(x,y-.031,h-.059,.372,.146,.02,'ffe0b1',LIGHT)
  k.b(x,y-.102,h-.056,.335,.014,.015,'f8e4ca',LIGHT)
 x=w*.5+.108
 k.b(x,y-.027,1.098,.143,.089,.267,'394c52',METAL)
 k.b(x,y-.079,1.265,.113,.017,.082,'122e36',GLASS)
 k.b(x,y-.093,1.332,.074,.009,.012,'81d3bf',LIGHT)
 for j in range(3):
  for i in range(3):
   k.b(x+.029*(i-1),y-.078,1.144+.037*j,.019,.02,.021,'a9ac9d',METAL)
 for j in range(3):k.b(x,y-.081,1.111+j*.009,.068,.022,.004,'1e2d30',RUG)

def south():
 k=Kit('入口 · 南门檐下及校名墙照明')
 # Recess the line lights in the existing dark stone plinth at the south gate.
 for x in np.arange(-4.5,4.56,1.5):
  k.b(x,-191.066,.53,1.14,.164,.052,'3d474a',METAL)
  k.b(x,-191.045,.578,1.044,.081,.017,'fcd39b',LIGHT)
  k.b(x,-191.133,.555,1.139,.039,.069,'344248',METAL)
 for s in (-1,1):
  for i in range(3):
   for f in (-1,1):
    x=s*(18.243+i*3.757);y=-190.+f*4.247
    k.b(x,y,3.484,.42,.162,.081,'647472',STEEL)
    k.b(x,y,3.469,.321,.112,.017,'ffe1ab',LIGHT)
  for i in range(6):
   x=s*(7.154+i*1.616)
   k.b(x,-183.839,.414,.438,.039,.081,'545f61',METAL)
   k.b(x,-183.869,.44,.346,.041,.02,'f4dbaf',LIGHT)
 for b in k.boxes:b[1]+=190.
 return k
def compile_details(push,data):
 world=np.load('data/world.npz');v=world['vertices'];faces=world['indices'].reshape(-1,3)
 ids=faces[:,0]
 ok=(v[ids,9]==15)&(abs(v[ids,5])<.01)&(faces[:,1]==ids+1)&(faces[:,2]==ids+2)&(ids<len(v)-3)
 sel=ids[ok]
 long=(v[sel+2,2]-v[sel,2]>7)&(np.linalg.norm(v[sel+1,:2]-v[sel,:2],axis=1)>8)
 planes=v[sel[long,None]+np.arange(4)]
 doors=np.array([e['world'][:3] for e in data['doors']])
 first=np.load('data/orbit/glazing.npz')['first'].astype('i8')
 panes=v[first[:,None]+np.arange(4),:3]
 midpoint=panes.mean(axis=1)
 parts=[];shared={};tally={}
 def add(key,fun,x,y,z,t,*args):
  design=(key,*args)
  if design not in shared:shared[design]=push(fun(*args))
  parts.append([shared[design],x,y,z,t])
  tally[key]=tally.get(key,0)+1
 # Separate pieces are fitted to each actual wall edge including angled wings.
 used=set()
 for row in planes:
  col=int(np.rint(row[0,6:9]*255).astype('i4')@np.array([65536,256,1]))
  if col not in (0xed7950,0xcf6146,0xd96d4c,0xdce5eb,0xe0d6be,0xe5e4dd):continue
  x,y,z=map(float,row[0,:3]);z+=.06
  h=round(float(row[2,2])-z,3)
  if min(abs(h-round(h/a)*a) for a in (3.29,3.98,4.97))>.009:continue
  dx,dy=map(float,row[1,:2]-row[0,:2]);L=hypot(dx,dy);dx/=L;dy/=L
  t=atan2(dy,dx)
  def worldpt(u,d=0.):return x+dx*u+dy*d,y+dy*u-dx*d
  def clear(u,r):
   X,Y=worldpt(u)
   return np.min(np.hypot(doors[:,0]-X,doors[:,1]-Y))>r
  # Project pane corners onto the true wall, especially on short end bays.
  px=midpoint[:,0]-x;py=midpoint[:,1]-y
  subset=(abs(px*dy-py*dx)<3.1)&(abs(px*dx+py*dy-L*.5)<L*.5+6.)
  glass=panes[subset];px=glass[:,:,0]-x;py=glass[:,:,1]-y
  across=px*dx+py*dy;out=px*dy-py*dx
  def solid(u,depth,hw,lo,hi):
   width=hw+.021
   return not np.any((np.min(across,1)<u+width)&(np.max(across,1)>u-width)&
     (np.max(glass[:,:,2],1)>z+lo)&(np.min(glass[:,:,2],1)<z+hi)&
     (np.min(out,1)<depth+.38)&(np.max(out,1)>depth-.192))
  key=tuple(round(i,2)for i in worldpt(L*.5))
  if key in used:continue
  used.add(key)
  add('parapets',cap,*worldpt(L*.5),z+h,t,round(L,3))
  if col in (0xe0d6be,0xe5e4dd):continue
  grad=col==0xdce5eb;twin=col==0xed7950
  long=abs(dx)>.6 and L>30.
  if long:
   # Use the projecting piers. Exclude stair cores, narrow door bays and empty spans.
   n=max(1,round(L/(3.55 if grad else 3.67)));step=L/n
   for j in range(2,n,6):
    if (grad and abs(j/n-.5)<.109)or (not grad and n>=14 and min(abs(j-n//4),abs(j-3*n//4))<=1):continue
    u=j*step
    if u>L-1.6 or not clear(u,6.):continue
    if twin and j%4==0 or not solid(u,1.124,.07,.17,h):continue
    add('downpipes',drain,*worldpt(u),z,t,h,1.124)
  else:
   if twin and L>22:continue
   for u in (1.37,L-1.39):
    if not clear(u,4.43):continue
    if twin:continue
    # Blank gable ends have a central stair window. Stay clear of that bay.
    if abs(dy)>.8 and L<25 and abs(u-.66*L)>2.6:
     depth=.198 if grad else .043
     side=1. if u<L*.5 else -1.
     point=next((u+a*side for a in [0.,-.529,-.807,1.43,1.72,2.12,2.30] if clear(u+a*side,4.43)and solid(u+a*side,depth,.196,.16,h)),None)
     if point is None:continue
     add('downpipes',drain,*worldpt(point),z,t,h,depth)
     for width in (1.17,1.48,1.78,2.17,2.48,2.73,3.06):
      d=point+width*side
      if clear(d,4.72) and abs(d-.66*L)>2.09 and solid(d,depth,.417,.531,1.37):
       add('vents',vent,*worldpt(d,.186 if grad else .032),z+.71,t);break
 add('south',south,0.,-190.,0.,0.)
 a=np.frombuffer(gzip.open(D/'facades.gz').read(),'<f4').reshape(-1,5)
 b=np.array(parts,'<f4')
 assert np.isfinite(b).all()
 with gzip.GzipFile(filename=str(D/'facades.gz'),mode='wb',mtime=0,compresslevel=6) as stream:
  stream.write(a.tobytes());stream.write(b.tobytes())
 data['fittings']=tally
 print('elevation details',tally)
