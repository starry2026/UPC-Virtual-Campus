"""Original lenticular ship. Solid layered plates, open vents, radial ribs and a hanging core."""
from math import sin,cos,tau,pi
from pathlib import Path
import numpy as np,json,gzip,random
R=Path('data/orbit')
def save(name,arr):
 with gzip.GzipFile(filename=str(R/(name+'.gz')),mode='wb',compresslevel=6,mtime=0)as g:g.write(arr.tobytes())
def structure():
 rng=random.Random(40429)
 points=[];tags=[]
 def ring(a,r,h):
  return [r*cos(a),r*sin(a),h]
 def face(a,b,c,d,m=0,t=.84,seed=None):
  if seed is None:seed=rng.random()
  points.append([a,b,c,d]);tags.append([m,t,seed])
 def band(r0,z0,r1,z1,mat,tone,n=152,offset=0.,end=tau):
  for j in range(n):
   a=offset+j*end/n;b=a+end/n
   face(ring(a,r0,z0),ring(b,r0,z0),ring(b,r1,z1),ring(a,r1,z1),mat,tone*(.97+.07*rng.random()))
 def panel(a,b,r0,r1,z0,z1,h,mat,tone,bevel=.17):
  p=[ring(a,r0,z0),ring(b,r0,z0),ring(b,r1,z1),ring(a,r1,z1)]
  inset=min((b-a)*.134,bevel/max(.1,.5*(r0+r1)))
  top=[ring(a+inset,r0+bevel,z0+h),ring(b-inset,r0+bevel,z0+h),ring(b-inset,r1-bevel,z1+h),ring(a+inset,r1-bevel,z1+h)]
  seed=rng.random()
  face(*top,mat,tone,seed)
  for j in range(4):
   k=(j+1)%4;face(p[j],p[k],top[k],top[j],mat,tone*(.63 if j in(1,3)else .942),seed)
 def body(profile,mode=0):
  for v,q in zip(profile,profile[1:]):band(*v[:2],*q[:2],v[2],v[3],136 if mode else 172)
 # The crown, open seam, keels and deep service channels are separate solids.
 body([(1,48,1,.647),(38,47,0,.804),(51,44,4,.914),(55,43,1,.449),(109,34,1,.724),
  (116,31,0,.829),(171,24,1,.783),(189,16,3,.394),(225,14,0,.681),
  (274,10,1,.797),(316,4.6,1,.674),(334,1.3,0,.431),(327,-2,4,.577),
  (296,-4,0,.324),(291,-10,1,.267),(272,-11,1,.458),(248,-15,0,.489),
  (214,-19,0,.781),(197,-18,4,.458),(176,-20,0,.665),(149,-23,0,.783),
  (123,-23,1,.477),(98,-27,0,.467),(74,-33,0,.753),(66,-34,0,.352),(65,-19,0,.226),
  (38,-14,0,.411),(15,-10,0,.495),(1,-10,0,.314)])
 # Gapped, chamfered armour with deliberately different plate depths along the outer edge.
 for row,(r0,r1,z0,z1,h,n)in enumerate([(55,113,44,33,2.1,41),(122,178,32,23,2.62,55),(188,262,18,11,3.39,65),(265,322,11,3,2.66,126),
   (259,329,-15,-3,-3.5,103),(218,256,-20,-13,-1.37,94),(175,213,-21,-19,-3.95,59),
   (136,164,-25,-22,-2.01,86),(89,134,-31,-24,-4.64,49),(68,85,-36,-32,-3.46,32)]):
  for j in range(n):
   k=tau/n;a=k*(j+.328*row)
   tone=rng.uniform(.693,1.192)
   a1=a+.009*k;b=a+k*.96
   add=rng.uniform(-3.9,6.9)if row in(3,4) else 0.
   panel(a1,b,r0,r1+add,z0,z1,h*rng.uniform(.685,1.29),rng.choice([0,0,1,1,2]),tone,.668)
   if row>=4 and j%5!=1:
    height=z0+h-2.15;z=z1+h-1.
    panel(a+.127*k,a+.227*k,r0+1,r1-1,height,z,-.674,3,tone*.486)
    if j%4==0 or row==8:
     panel(a+.302*k,a+.346*k,r0+3.,r1-4.,height-.17,z-.21,-.147,6,rng.uniform(.748,1.3),.01)
 # Open underside compression rings and the recessed aperture.
 body([(71,-34,0,.621),(67,-39,1,.492),(67,-44,6,.912),(65,-45,1,.454),
  (61,-47,0,.623),(57,-47,4,.716),(56,-44,6,1.21),(54,-41,0,.219),(52,-38,1,.82),
  (50,-36,6,1.232),(47,-32,0,.267),(44,-34,0,.368),(41,-38,4,.539),(38,-43,6,.81),
  (34,-46,1,.776),(26,-52,3,.543),(17,-52,6,1.19),(14,-60,0,.541),(10,-65,6,1.223),(2,-72,6,1.78),(0,-72,0,.471)],1)
 for index in range(16):
  a=index*tau/16
  # Long paired spars and docking pylons. Their profiles remain legible from the ground.
  panel(a-.026,a+.026,76,207,-41,-23,-3.7,1,.55)
  panel(a-.018,a+.018,98,189,-46,-27,-2.9,2,.731)
  if index%2==0:
   panel(a-.031,a+.031,221,346,-18,-4,-5.,0,.784)
   panel(a-.012,a+.012,267,343,-24,-10,-.347,7,.86)
  for t in (-1,1):
   panel(a+.033*t-.0024,a+.033*t+.0024,82,161,-40,-25,-.371,6,.87,.025)
  if index%2:
   panel(a-.087,a+.087,85,113,-39,-35,-17.15,0,.601)
   for k in (-1,1):
    mid=a+k*.061
    panel(mid-.017,mid+.017,87,108,-55,-52,-16.34,2,.674)
    panel(mid-.008,mid+.008,92,103,-71.7,-68.8,-1.23,6,1.42,.032)
   panel(a-.007,a+.007,98,99.81,-55,-53,-rng.uniform(27,42),3,.921)
 # Bays, navigation lights and fine ribs in the relatively dark middle band.
 for j in range(224):
  a=j*tau/224;t=rng.uniform(.441,1.423);length=tau/224
  if j%13 not in(5,6):
   panel(a,a+length*.864,294,313,-7.7,-5.9,-.687,3,t*.728,.248)
  for n in range(4):
   if rng.random()>.629:continue
   angle=a+n*length*.24;w=length*rng.uniform(.036,.177)
   r=rng.choice((306.,313.,318.))
   z=-7.+rng.uniform(-.46,.56)
   face(ring(angle,r,z),ring(angle+w,r,z),ring(angle+w,r,z+.886),ring(angle,r,z+.886),7 if j%11<3 else 6,t)
  if j%3==0:panel(a,a+.0115,327,337,-2.74,-.87,-1.3,2,t*.86)
 for j in range(690):
  a=rng.uniform(0,tau);r=rng.uniform(108,285);h=-34+.068*r
  w=rng.uniform(.003,.018);d=rng.uniform(1.44,10.5)
  panel(a,a+w,r,r+d,h,h+.046*d,-rng.uniform(.664,4.7),3,rng.uniform(.33,.76),.05)
  if j%5==0:panel(a,a+w*.87,r,r+d,h-4.18,h-4.18,-.34,7,.75,.016)
 pos=np.array(points,'f4')
 # Slight bank with a 2:1 planform, all dimensions in metres.
 pos[:,:,1]*=.529;pos[:,:,2]+=pos[:,:,0]*.062+pos[:,:,1]*.087
 t=np.array(tags,'f4')
 a,b,c,d=pos.transpose(1,0,2);normal=np.cross(b-a,d-a)
 normal/=np.maximum(1.e-5,np.linalg.norm(normal,axis=1)[:,None])
 g=np.concatenate([pos,np.repeat(normal[:,None],4,axis=1),np.repeat(t[:,None],4,axis=1)],axis=2).astype('<f4')
 save('craft',g)
 print('ship panels',len(pos),'triangles',2*len(pos))
def lamps():
 w=np.load('data/world.npz');v=w['vertices']
 a=v[v[:,9]==27]
 color=np.rint(a[:,6:9]*255).astype('i4')@np.array([65536,256,1])
 lamps=[]
 for k in [0xebe9de,0xf8f0d1,0xeceadc,0xfff1c7]:
  q=a[color==k,:3].reshape(-1,24,3)
  x=q.mean(axis=1);d=np.ptp(q,axis=1)
  for (u,y,z),(dx,dy,dz)in zip(x,d):
   if z<2.5 or dx+dy>6.5 or (k==0xebe9de and z<8):continue
   lamps.append([u,y,z,1. if z>6 else .76])
 data=json.loads((R.parent/'inside/manifest.json').read_text('utf8'))
 doors=[]
 for e in data['doors']:
  x,y,z,t=e['world']
  if e['id']in (123,124,125):z=e['out'][2]
  if e['id']in (123,124,125):continue
  for side in (-1.,1.):
   u=e['opening'][0]*.298*side
   d=.391 if e['id']<104 else .328
   doors.append([x+d*sin(t)+u*cos(t),y-d*cos(t)+u*sin(t),z+e['opening'][1]-.056,.318])
 pools=np.load(R/'pools.npy')
 channels=np.zeros((1024,1024,4),'u1');channels[:,:,0]=pools
 def light(x,y,r,energy,k):
  a=(x+640)*1024/1280;b=(y+320)*1024/1160
  n=int(2.54*r)+1;x0=max(0,int(a)-n);x1=min(1024,int(a)+n+1);y0=max(0,int(b)-n);y1=min(1024,int(b)+n+1)
  if x0>=x1 or y0>=y1:return
  yy,xx=np.mgrid[y0:y1,x0:x1]
  target=channels[y0:y1,x0:x1,k];d=((xx+.5-a)*1.25)**2+((yy+.5-b)*1.133)**2
  target[:]=np.minimum(255,target.astype('f4')+energy*np.exp(-1.19*d/(r*r)))
 for side in (-1,1):
  for k in range(3):
   for f in (-1,1):lamps.append([side*(18.243+k*3.757),-190.+f*4.247,3.46,.581])
  for k in range(6):
   x=side*(7.154+k*1.616)
   light(x,-184.,1.34,134,1)
  light(10.8*side,-191.,6.27,116,1)
 for x in np.arange(-4.5,4.6,1.5):light(x,-191.09,1.276,136,2)
 for x,y,z,l in lamps:light(x,y,max(2.46,min(z*.84,7.92)),172*l,1)
 for x,y,z,l in doors:light(x,y,3.19,135,2)
 for b in data['buildings']:
  x,y,z,r=b['base'];w,h=b['span']
  if max(w,h)<9:continue
  for sign in (-1,1):
   for i in range(max(1,int(w/6.6))):
    s=(i+.5)*w/max(1,int(w/6.6))-.5*w;v=sign*(.5*h+.52)
    light(x+cos(r)*s-sin(r)*v,y+sin(r)*s+cos(r)*v,4.26,74,3)
 save('glow',np.array(lamps+doors,'<f4'));np.save(R/'courts.npy',channels)
 print('fixtures',len(lamps),len(doors))
if __name__=='__main__':structure();lamps()

