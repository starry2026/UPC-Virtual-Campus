"""Independent mesh checks at eye, shoulder and foot height, without collision proxies."""
from indoor import *
from collections import Counter,defaultdict
import numpy as np,sys,gzip
def main(dest):
 a=Inside();raw=np.frombuffer(gzip.open(ROOT/'geometry.gz').read(),'<f4').reshape(-1,12)
 issues=[];runners={};checked=Counter()
 def intersects(q,x1,x2,y1,y2,z1=.12,z2=2.018):
  dims=q[:,3:6]*.5;s,t=q[:,6],q[:,7]
  v0,v1,v2=dims.T
  d=v1*abs(np.cos(t))+v2*abs(np.sin(t))
  X=v0*abs(np.cos(s))+d*abs(np.sin(s));Y=v0*abs(np.sin(s))+d*abs(np.cos(s));Z=v1*abs(np.sin(t))+v2*abs(np.cos(t))
  mask=(q[:,0]+X>x1)&(q[:,0]-X<x2)&(q[:,1]+Y>y1)&(q[:,1]-Y<y2)&(q[:,2]+Z>z1)&(q[:,2]-Z<z2)
  return q[mask]
 def geom(k):
  t=a.data['kits'][k]
  return raw[t['at']:t['at']+t['n']]
 def transform(ki,x,y,z,r,n):
  v=geom(ki);q=v.copy();c=cos(r);s=sin(r)
  q[:,0]=x+v[:,0]*c-v[:,1]*s;q[:,1]=y+v[:,0]*s+v[:,1]*c;q[:,2]+=z;q[:,6]+=r
  return q
 def test(boxes,what,desc):
  checked[what]+=1
  if len(boxes):
   issues.append([what,desc,len(boxes),np.round(boxes[:3,:10].astype('f8'),3).tolist()])
 for e in a.doors:
  a.enter(e['id']);p=a.plan;d,x,y,u,v=next(t for t in p['exits'] if t[0]==e['id'])
  q=np.concatenate([transform(*it)for it in p['pieces'] if it[5]==0 or abs(it[1]-x)<p.get('W',5)*1.2])
  if u==0:
   cy=y-.844*v
   t=intersects(q,x-.351,x+.351,cy-1.,cy+.999)
  else:
   cx=x-.844*u
   t=intersects(q,cx-.999,cx+.999,y-.351,y+.351)
  test(t,'portal',d)
  if p['hall'] and v:
   test(intersects(q,x-.32,x+.32,min(y,0),max(y,0)),'entry corridor',d)
 for j,p in enumerate(a.plans):
  if p['rooms']:
   q=np.concatenate([transform(*it) for it in p['pieces']])
   test(intersects(q,-p['L']/2+.55,p['L']/2-.55,-.45,.45),'hall',j)
  for n,x,y,s,k,ki in p['rooms']:
   if ki in runners:continue
   runners[ki]=True
   q=geom(ki)
   test(intersects(q,-.34,.34,-.151,1.244 if k!='dorm'else 8.036 if p['balcony']else 6.485),'room '+k,ki)
 print('geometry',dict(checked),'issues',len(issues),Counter(r[0]for r in issues))
 for it in issues[:10]:print(it[0:3],it[3][0][:6])
 dest.mkdir(parents=True,exist_ok=True)
 (dest/'clearance.json').write_text(json.dumps(dict(checks=checked,issues=issues)),'utf8')
 if issues:raise AssertionError('clearance')
if __name__=='__main__':main(Path(sys.argv[1]))
