# Project a doorway on the facade facing a mapped walk or a named approach.
chosenDoors=[];doorLinks=[]
def chooseDoor(b,vs,idx,txt):
 if idx in (8,12,15,39,50,3,4,34,35,1,71) or not txt:return {}
 if idx not in (*range(17,34),41,42,43,11,14,36,37):return {}
 options=[]
 targets={41:(353,54),42:(349,2),43:(350,2),11:(381,-148)}
 for k,(a,c) in enumerate(zip(vs,np.roll(vs,-1,axis=0))):
  L=np.linalg.norm(c-a)
  if L<12:continue
  T=(c-a)/L;N=np.array([T[1],-T[0]])
  for t0 in ([np.dot(np.array(targets[idx])-a,T)] if idx in targets else [L*.28,L*.5,L*.72]):
   t=max(5.4,min(L-5.4,t0))
   p=a+T*t
   if b.intersects(LineString([p+N*.3,p+N*4.8])):continue
   best=None
   if idx in targets:
    q=np.array(targets[idx]);d=np.linalg.norm(q-p)
    if np.dot(q-p,N)<1:continue
    best=(d,q)
   else:
    for line in footNetwork:
     if line.distance(Point(p))>30:continue
     q=np.asarray(line.interpolate(line.project(Point(p))).coords[0]);d=np.linalg.norm(q-p)
     if np.dot(q-p,N)<max(2,d*.7):continue
     if best is None or d<best[0]:best=(d,q)
   d,q=best if best is not None else (38,p+N*5)
   cost=d+abs(t-L*.5)*.108-min(6,L*.085)
   if best is not None and any(o!=idx and poly.intersects(LineString([p+N*.35,q])) for o,poly in localObstacles):continue
   options.append((cost,k,t,p,q))
 if not options:return {}
 _,k,t,p,q=min(options,key=lambda v:v[0])
 chosenDoors.append((txt,p.tolist(),q.tolist()))
 doorLinks.append((p,q,3.15))
 return {k:t}
footNetwork=[LineString(p) for t,p in sv.ways if not t.get('tunnel') and t.get('highway') not in ('secondary','primary')]
localObstacles=[(o,b)for o,(_,b,_)in enumerate(sv.blocks) if o in (*range(17,34),1,3,4,8,11,12,15,36,37,39,41,42,43,50,71)]

