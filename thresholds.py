# Local x runs along a facade. Negative y faces out from the building.
def glazed(B,w,d,z,h,n,frame='bcc8c6'):
 for j in range(n):
  bw=w/n;x=(j+.5)*bw-w/2
  B(x,-d,z,bw-.035,.086,h,'254553' if j%2 else '31525e',3)
  for side in (-1,1):B(x+side*(bw*.5-.022),-d-.065,z,.044,.085,h,frame,27)
  for level,th in [(0,.135),(h-.085,.085),(.93,.054),(h*.806,.058)]:
   B(x,-d-.068,z+level,bw-.04,.061,th,frame if level!=.93 else 'c6ae79',27)
  handle=x+(.5*bw-.155)*(1 if not j%2 else -1)
  for level in [.73,1.43]:B(handle,-d-.165,z+level,.042,.14,.041,'a7a598',27)
  B(handle,-d-.24,z+.71,.043,.046,.77,'e9d5a8',27)
def canopy(B,w,dep,h,c):
 B(0,-dep*.48,h,w,dep+.2,.175,'ecebe4',15)
 B(0,-dep,h-.04,w+.08,.128,.283,c,27)
 B(0,-dep+.03,h+.213,w+.17,.236,.055,'c4cac4',27)
 B(0,-dep*.51,h-.066,w-.21,dep-.18,.067,'776c5b',15)
 for j in range(3):B((j-1)*w*.26,-dep*.58,h-.091,.53,.124,.028,'fff1c7',27)
 for side in [-1,1]:
  B(side*(w*.5-.08),-dep*.49,h-.055,.16,dep,.277,c,27)
def entryDetail(idx,txt,origin,theta,z):
 P,B=local(*origin,theta)
 grad=idx in (41,42,43); lab=idx in (36,37,11,14)
 c='425962' if grad or lab else ('285955' if idx>=25 else '395962')
 cl='e8e6db' if not grad else 'cad2d8'
 width=6.3 if lab else 5.83
 B(0,-.82,z+.045,width,2.16,.195,'bdb9af',28)
 B(0,-1.95,z+.119,width+.07,.47,.063,'aba798',15)
 B(0,-1.43,z+.24,2.94,.69,.018,'5f6764',15)
 B(0,-.28,z+.21,4.73,.64,2.88,'203b45',3)
 glazed(B,4.32,.659,z+.244,2.64,4)
 for s in [-1,1]:
  B(2.43*s,-.34,z+.19,.42,.92,2.87,cl,15)
  B(2.43*s,-.35,z+.12,.45,.99,.45,'767b77',15)
  B(s*2.48,-1.88,z+.16,.188,.183,2.85,c,27)
  B(s*2.48,-1.88,z+.12,.28,.28,.31,'797970',15)
  B(s*2.42,-.832,z+1.17,.224,.091,.4,'385258',27)
  B(s*2.42,-.89,z+1.34,.153,.035,.137,'a2ccc7',3)
 canopy(B,width,2.42,z+3.005,c)
 wi=min(8.85,max(2.06,len(txt)*.76))
 B(0,-2.33,z+3.18,wi+.17,.2,.87,c,27)
 sign(txt,P(0,-2.458),(cos(theta),sin(theta)),wi,.76,z+3.23)
def sportsDoor(x,y,R,a,name):
 dx,dy=cos(a),sin(a)
 p,B=local(x+dx*R,y+dy*R,a+pi/2)
 z=.041+4.5*R/44
 w=13.6 if R>30 else 7.16
 B(0,.37,z-.17,w+1.3,2.06,3.76,'344b51',3)
 B(0,-.73,z-.18,w+1.3,2.35,.18,'bdb7a8',15)
 glazed(B,w,.74,z,3.21,12 if R>30 else 6)
 canopy(B,w+1.65,3.38,z+3.41,'526976')
 for s in (-1,1):B(s*(w*.5+.34),-.49,z,.48,1.03,3.41,'e9e6da',15)
 B(0,-3.35,z+3.49,6.15,.28,1.12,'e5e4dc',15)
 sign(name,p(0,-3.51),(-dy,dx),5.91,1,z+3.56)
def serviceDoor(i,b,z):
 # Prefer a long edge with an unobstructed outward normal. Small utility buildings are unnamed.
 v=outline(b); choices=[]
 for u,q in zip(v,np.roll(v,-1,axis=0)):
  L=hypot(*(q-u))
  if L<1.7:continue
  T=(q-u)/L; N=np.array([T[1],-T[0]]);p=(q+u)/2
  access=LineString([p+N*.1,p+N*3])
  if b.intersects(access):continue
  gap=min(l.distance(Point(p+N*3)) for l in footNetwork)
  if any(j!=i and a.intersects(access) for j,(_,a,_) in enumerate(sv.blocks)):continue
  choices.append((gap-min(L*.2,4),p,T,N,L))
 if not choices:return
 _,p,t,n,L=min(choices,key=lambda k:k[0]);w=min(2.34,L*.56)
 P,B=local(*p,atan2(t[1],t[0]))
 B(0,-.16,z+.06,w+.32,.48,2.66,'50595a',27)
 for side in [-1,1]:
  B(w*.25*side,-.418,z+.12,w*.5-.04,.09,2.46,'889696',15)
  B(.107*side,-.49,z+.98,.044,.052,.34,'d3d0b9',27)
  for j in range(5):B(side*w*.25,-.482,z+.34+j*.072,w*.34,.043,.029,'48575a',27)
 B(0,-.44,z+2.72,w+.5,1.18,.14,'bdc4bf',15)
 B(0,-.59,z+.03,w+.5,1.38,.134,'a29c92',15)
 utilities.append((i,p.tolist(),(p+n*3.15).tolist()))
utilities=[]
