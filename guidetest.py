from guide import *
from indoor import Inside
from walk import World,Player
from math import dist,sin,cos
from pathlib import Path
import time,sys,json
from collections import Counter
def test(out):
 out.mkdir(exist_ok=True,parents=True)
 a=Inside();p=Player(World())
 records=[];bad=[];t=time.perf_counter()
 def go(e,leaving,audit,dt=1/30):
  floor=a.floor if a.active else -1
  begin(a,p,e,leaving)
  peak=0;seen=0;err=''
  for tick in range(14500):
   if not a.guide:break
   start=a.active
   o=a.pose() if start else p;xyz=(o.x,o.y,o.eye);angle=o.yaw
   pos=a.x,a.y,a.z
   progress(a,p,dt)
   if a.active!=start:
    seen+=1
    o=a.pose() if a.active else p
    difference=dist(xyz,(o.x,o.y,o.eye))
    if difference>max(4.48*dt,.09) or abs(turn(o.yaw-angle))>dt*3.22:err+=' threshold!'
   elif a.active:difference=dist(pos,(a.x,a.y,a.z))
   else:difference=dist(xyz,(p.x,p.y,p.eye))
   peak=max(peak,difference/dt)
  if seen!=1 or a.active==leaving or a.guide:err+=' incomplete'
  if a.active and a.entry!=e or not a.active and a.bridge!=e:err+=' wrong'
  if peak>(10.4 if a.plan.get('open') else 5.35):err+=' speed'
  result=[audit,e['id'],floor,tick,round(peak,3),err]
  if err:
   bad.append(result+[a.active,round(a.x,2),round(a.y,2),[round(v,2)for v in uv(e,p.x,p.y)],a.floor,a.flight,round(a.ride,2)])
   if len(bad)<11:print('failed',bad[-1],flush=True)
  records.append(result)
 for e in a.doors:
  i=e['id']
  a.outdoors(p,i,True);go(e,False,'enter')
  if a.active:go(e,True,'exit')
 for b in a.bld:
  e=a.doors[b['doors'][0]]
  for f in range(b['floors']):
   a.enter(e['id']);a.setfloor(f)
   if a.plan['rooms']:
    r=a.plan['rooms'][len(a.plan['rooms'])//4];a.focus(r)
    if r[4]=='dorm':
     depth=(a.plan['roomDepth']+.54) if a.plan['balcony'] else 6.355
     if a.plan.get('court'):
      x,y,theta,_=a.plan['frames'][str(r[0])]
      a.x=x-sin(theta)*depth;a.y=y+cos(theta)*depth
     else:a.y=r[2]+depth*r[3]
     if a.current()!=r:raise AssertionError(('room frame',b['id'],f,r))
    if a.blocked(a.x,a.y):raise AssertionError((b['id'],f,r))
   elif b['kind']=='link':a.x=12.;a.y=0.
   elif b['kind']=='gym':a.x=10.;a.y=4.
   go(e,True,'room')
  if b['floors']>1 and a.plan['stair']:
   for target in set([b['doors'][0],b['doors'][-1]]):
    a.enter(target);a.setfloor(0)
    x,s,run,start,w,_=a.plan['stair'];a.x=x-w*.241*s;a.y=0.
    a.advance(0,(a.plan['hall']+start+run*.68)*s)
    go(a.doors[target],True,'landing')
 result={'routes':records,'issues':bad}
 (out/'guided.json').write_text(json.dumps(result,ensure_ascii=False),'utf8')
 print(Counter(k[0] for k in records),len(bad),'failures',round(time.perf_counter()-t,1),'s')
 if bad:print(Counter(k[0]+k[5] for k in bad))
 assert not bad
if __name__=='__main__':test(Path(sys.argv[1]))

