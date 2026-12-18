"""Anchor exterior hardware to the existing balcony parapets and condenser housings."""
from roomkit import *
from functools import lru_cache
def rails(seed):
 rng=random.Random(seed*781+17)
 k=Kit('生活阳台 · 晾晒架')
 steel='97a3a6';tone='75858a'
 for s in(-1,1):
  x=s*1.166
  k.b(x,.421,3.19,.082,.339,.07,tone,METAL)
  k.b(x,.347,2.344,.027,.029,.88,steel,METAL)
  k.b(x,.347,2.312,.076,.061,.054,'596469',METAL)
 k.b(0,.347,2.335,2.693,.031,.035,'c4c6be',STEEL)
 if seed%6 in (1,2,4,5):
  # Thin, staggered hangers, folded towels and small planters, all behind the original rail.
  for j in range(1+seed%3):
   x=-1.048+j*.53+rng.random()*.148
   k.bar((x,.343,2.344),(x,.327,2.214),.013,'677378',METAL,False)
   for u in(-1,1):k.bar((x,.327,2.216),(x+u*.192,.326,2.035),.013,'a49b89',METAL,False)
   k.b(x,.327,2.021,.387,.014,.018,'939da1',METAL)
   if (seed*7+j*13)%6>2:continue
   h=.515+rng.random()*.415;col=rng.choice(['90acb8','e0dad1','c1c9bf','718d9e','b58477','c3b095','718697','44576e','d2d8d7'])
   if (seed+j)%4 in(0,1):
    h=max(h,.691)
    k.b(x,.345,2.164-h,.374,.061,h,col,CLOTH,.036*sin(j+seed))
    for side in(-1,1):
     k.b(x+.226*side,.345,1.878,.099,.072,.252,col,CLOTH,.042*side)
     k.b(x+.129*side,.345,2.104,.162,.071,.065,col,CLOTH)
    k.b(x,.313,2.127,.119,.027,.041,'405666',CLOTH)
    if seed%2:k.b(x,.311,2.013,.344,.019,.038,'c4c6bf',CLOTH)
   else:
    k.b(x,.345,2.041-h,.351,.047,h,col,CLOTH,.041*sin(j+seed))
    k.b(x,.318,2.068-h,.342,.009,.014,'c6c1b4',CLOTH)
    k.b(x-.082,.311,2.057-h,.034,.018,h-.02,col,CLOTH)
 if seed in (2,5,9,11,17):
  for j in (-1,1):
   k.b(.615+.157*j,.137,.842,.04,.353,.037,steel,METAL)
   k.b(.615+.157*j,-.029,.861,.046,.036,.183,steel,METAL)
  k.b(.615,.21,.875,.484,.197,.177,'956552',TILE)
  k.b(.615,.2,1.017,.49,.21,.046,'c78869',PAINT)
  for i in range(7):
   k.b(.432+.063*i,.204,1.036,.08,.035,.183+rng.random()*.214,['315944','527053','4d7845'][i%3],PAINT,rng.random()*pi,.24+rng.random()*.65)
 return k
def condenser(grad):
 k=Kit('空调 · 风扇百叶与支架')
 y=-.387 if grad else -.259;dx=.08 if grad else .114
 k.b(0,y+.026,-.224,.662,.037,.454,'a8abab',METAL)
 k.b(-dx,y,-.195,.422,.024,.392,'596365',METAL)
 # Circular fan faces out from the original rectangular body.
 k.b(-dx,y-.024,-.027,.371,.371,.051,'354246',METAL,pitch=pi/2,cyl=1)
 k.b(-dx,y-.053,-.022,.109,.109,.04,'adb2aa',METAL,pitch=pi/2,cyl=1)
 for j in range(12):k.b(-dx,y-.077,(j-5.5)*.034,.406,.012,.012,'c5c9c3',METAL)
 for j in range(4):k.b(-dx+(j-1.5)*.096,y-.083,-.206,.012,.009,.407,'a7b4b3',METAL)
 k.b(.204,y-.022,.083,.129,.015,.052,'557287',PAINT)
 for s in(-1,1):
  x=s*.249
  k.b(x,.04,-.353,.057,.65,.045,'657070',METAL)
  k.bar((x,-.154,-.345),(x,.286,-.536),.035,'717979',METAL,False)
 return k
def compile_facades(push):
 v=np.load('data/world.npz')['vertices']
 colors=(np.rint(v[:,6:9]*255.).astype('i4')@np.array([65536,256,1],'i4'))
 instances=[]
 railids=[push(rails(i))for i in range(18)]
 for col in (0x41616a,0x496069):
  q=v[colors==col].reshape(-1,4,10)
  assert np.max(abs(np.ptp(q[:,:,2],axis=1)-.68))<.005
  for i,row in enumerate(q):
   x,y,z=map(float,row[:,:3].mean(axis=0));nx,ny=row[0,3:5]
   a=atan2(nx,-ny)
   seed=(i*19+int(100*abs(x)+y+z*2.187))%18
   instances.append([railids[seed],x,y,z-.544,a])
 railcount=len(instances)
 for col,grad in ((0xdedbd0,False),(0xdad9d1,True)):
  q=v[colors==col].reshape(-1,24,10)
  assert np.max(abs(np.ptp(q[:,:,2],axis=1)-(.59 if grad else .62)))<.003
  idx=push(condenser(grad))
  for i,row in enumerate(q):
   x,y,z=map(float,row[:,:3].mean(axis=0))
   d=row[1,:2]-row[0,:2]
   a=atan2(d[1],d[0])
   instances.append([idx,x,y,z,a])
 result=np.array(instances,'<f4')
 with gzip.open(D/'facades.gz','wb')as f:f.write(result.tobytes())
 return dict(balconies=railcount,compressors=len(instances)-railcount)

