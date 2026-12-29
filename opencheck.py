"""Walk from every open-plan destination to a real exit, through both flights.
Usage: python opencheck.py <output folder> [--draft]
Draft builds just the open floors in memory and leaves release files intact.
"""
import sys,time,json
from pathlib import Path
import indoor as nav
from math import hypot
from wayfinding import open_route
from passage import xy
def draft(out):
 import roomplans as r
 data=r.catalog();data['labels']=r.LABELS
 for e in data['doors']:r.entrance(e,data['buildings'][e['b']])
 for b in data['buildings']:
  if b['kind'] in ('library','class','dining','lab') or b['id']in(7,27,28,31,41,42,43,50,69,74):
   r.tower(b,[data['doors'][i]for i in b['doors']])
  else:
   b['levels']=[len(r.PLANS)]*b['floors']
   r.PLANS.append(dict(blocks=[],exits=[[i,0,0,0,1] for i in b['doors']]))
 data['plans']=r.PLANS
 nav.ROOT=out/'preview';nav.ROOT.mkdir(exist_ok=True)
 r.save(nav.ROOT/'manifest.json',r.rnd(data))

def test(out,preview=False):
 out.mkdir(exist_ok=True,parents=True)
 if preview:draft(out)
 a=nav.Inside();rows=[];fail=[]
 for b in a.bld:
  if not a.plans[b['levels'][0]].get('open'):continue
  t=time.perf_counter()
  def travel(j,row,door,role):
   e=a.doors[door];a.enter(door);a.setfloor(j)
   if row:
    a.focus(row);nr=row[0]
   else:
    nr=0;a.x=a.plan['stair'][0] if a.plan['stair'] else 0.;a.y=0.
   info=[b['id'],j+1,nr,role,door];issue=''
   if row and a.current()!=row:issue='定位'
   if a.blocked(a.x,a.y):issue='起点'
   start=time.perf_counter();path=[] if issue else open_route(a,e);ms=round(1000*(time.perf_counter()-start),2)
   if not issue and not path:issue='无可行路径'
   length=0.;rid=None
   for x,y in path:
    length+=hypot(x-a.x,y-a.y)
    rid=a.advance(x-a.x,y-a.y)
    if rid is not None:break
    if hypot(x-a.x,y-a.y)>.001:
     issue='阻挡';break
   if not issue and (rid!=door or a.floor!=e['floor']):issue='出口'
   if issue:
    err=info+[issue,round(a.x,3),round(a.y,3),a.floor,a.flight,path[:5]]
    fail.append(err)
    if len(fail)<19:print('FAIL',err,flush=True)
   rows.append(info+[len(path),round(length,1),ms,issue])
  for j,i in enumerate(b['levels']):
   p=a.plans[i]
   for n,row in enumerate(p['rooms']):travel(j,row,b['doors'][(n+j)%len(b['doors'])],'area')
   for door in b['doors']:travel(j,None,door,'floor')
  print(b['name'],len(rows),len(fail),'failures',round(time.perf_counter()-t,2),'s',flush=True)
 (out/'open-routes.json').write_text(json.dumps(dict(routes=rows,issues=fail),ensure_ascii=False),'utf8')
 print('Total',len(rows),'Failed',len(fail),'Mean ms',round(sum(q[-2]for q in rows)/len(rows),2),'Max ms',max(q[-2]for q in rows))
 assert not fail
if __name__=='__main__':test(Path(sys.argv[1]),'--draft'in sys.argv)

