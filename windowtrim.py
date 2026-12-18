"""Attach short-range modelled reveals to the glazing in the original exterior.
The location and span come from each window quad, never from the simulated floor.
"""
from roomkit import *
def gasket(w,h,across,up,special):
 k=Kit('外窗 · 铝合金框与滴水边')
 metal='9babae' if not special else '78878a'
 paint='4f6165' if not special else '384c53'
 dark='273436'
 # Y negative is outdoors. The black EPDM bead sits just above the glass.
 for sign in (-1,1):
  k.b(sign*(w*.5-.027),-.034,-.023,.049,.082,h+.046,paint,METAL)
  k.b(sign*(w*.5-.054),-.056,.011,.011,.024,h-.022,dark,RUG)
  k.b(sign*(w*.5-.012),-.079,-.009,.023,.014,h+.018,metal,STEEL)
  k.b(0,-.034,(h-.034 if sign>0 else 0.),w-.053,.088,.038,paint,METAL)
 k.b(0,-.067,-.052,w+.053,.183,.044,'98a8ac',STEEL,pitch=.059)
 k.b(0,-.156,-.073,w+.055,.016,.033,'78868a',METAL)
 k.b(0,-.083,h-.011,w+.039,.059,.023,metal,STEEL)
 if not special:
  for sign in(-1,1):k.b(sign*(w*.5-.113),-.082,.008,.081,.012,.016,dark,RUG)
 if up>1:
  for j in range(1,up):k.b(0,-.036,h*j/up-.019,w,.091,.048,paint,METAL)
 if across>1:
  for j in range(1,across):k.b((j/across-.5)*w,-.049,0,.044,.091,h,paint,METAL)
 if special:
  k.b(0,-.073,h*.717,w,.079,.065,metal,METAL)
  k.b(0,-.041,-.322,w,.085,.319,'263d4a',GLASS)
  k.b(0,-.047,h-.035,w,.094,.359,'263d4a',GLASS)
 for q in k.boxes:q[10]=6240
 return k

def compile_windows(push,data):
 w=np.load('data/world.npz');v=w['vertices']
 p=np.load('data/orbit/glazing.npz');first=p['first'];q=v[first[:,None]+np.arange(4)]
 a,b,c,d=q[:,:,:3].transpose(1,0,2)
 size=np.column_stack((np.linalg.norm(b-a,axis=1),np.linalg.norm(c-b,axis=1)))
 cent=q[:,:,:3].mean(1);cent[:,2]=q[:,:,2].min(1)
 gate=np.array([e['world'][:3]+[e['opening'][0]/2+.57,e['opening'][1]+.49] for e in data['doors']])
 seen=set();out=[];cache={}
 shells=np.array([b['base'][:2]+b['span'][:2]+[b['base'][3]] for b in data['buildings']])
 def save(x,y,z,a,w,h,ac,up,t=0):
  key=(round(w,2),round(h,2),ac,up,t)
  if key not in cache:cache[key]=push(gasket(*key))
  out.append([cache[key],x,y,z,a])
 keep=(cent[:,2]>.426)&(cent[:,2]<75.)&(cent[:,1]>-230)&(cent[:,1]<756)&(cent[:,0]>-513)&(cent[:,0]<547)
 keep&=(abs(a[:,2]-b[:,2])<.008)&(size[:,0]>.591)&(size[:,0]<15.)&(size[:,1]>1.164)&(size[:,1]<6.93)
 keep&=(np.linalg.norm(a+c-b-d,axis=1)<.018)&(abs(q[:,0,5])<.04)
 # Some original quads are double sided. Deduplicate at 2 cm precision.
 cs,ss=np.cos(shells[:,4]),np.sin(shells[:,4])
 for j in np.flatnonzero(keep):
  x,y,z=map(float,cent[j]);w,h=map(float,size[j]);nx,ny=map(float,q[j,0,3:5])
  ix=(round(x*50),round(y*50),round(z*50),round(w*12),round(h*12))
  if ix in seen:continue
  seen.add(ix)
  left=(gate[:,0]-x)*ny-(gate[:,1]-y)*nx
  dep=(gate[:,0]-x)*nx+(gate[:,1]-y)*ny
  if np.any((abs(left)<w/2+gate[:,3])&(abs(dep)<1.3)&(z<gate[:,2]+gate[:,4])&(z+h>gate[:,2]-.12)):continue
  dx=x-shells[:,0];dy=y-shells[:,1]
  u=np.abs(dx*cs+dy*ss)-.5*shells[:,2];v0=np.abs(dy*cs-dx*ss)-.5*shells[:,3]
  scores=np.minimum(np.abs(u)+np.maximum(v0,0.),np.abs(v0)+np.maximum(u,0.))
  near=int(np.argmin(scores))
  if scores[near]<3.1 and dx[near]*nx+dy[near]*ny<-.55:nx,ny=-nx,-ny
  count=int(p['values'][j,0,3])
  save(x,y,z,atan2(nx,-ny),w,h,max(1,count%16),max(1,count//16))
 normal=len(out)
 # The tower has long, unsegmented photo strips. Resolve their exact extents
 # into floor-height spandrels and vent lights using the tower's stored pitch.
 tower=data['buildings'][10]
 vtx=v[(v[:,9]==20)&(v[:,0]>150),:3].reshape(-1,3,3)
 rect=np.unique(np.round(np.concatenate((vtx.min(axis=1),np.ptp(vtx,axis=1)),axis=1),3),axis=0)
 for x,y,z,w,_,h in rect:
  if not (h>70 and 1.<w<1.77):continue
  x=float(x+w*.5);y=float(y)
  for i in range(tower['floors']):
   z=tower['base'][2]+tower['h']*i+.765
   if i==0 and y>-144 and abs(x-221)<5.32:continue
   save(x,y,z,pi if y>-145 else 0.,float(w),3.127,1,1,1)
 raw=np.array(out,'<f4')
 assert np.isfinite(raw).all()
 with gzip.GzipFile(filename=str(D/'windowtrim.gz'),mode='wb',mtime=0,compresslevel=6)as f:f.write(raw.tobytes())
 data['windowDetails']=dict(frames=normal,tower=len(out)-normal,templates=len(cache))
 print('window details',data['windowDetails'])

