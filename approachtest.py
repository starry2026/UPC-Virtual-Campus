"""Drive the same public path as keyboard walking. Verify pose on both sides."""
from indoor import Inside
from walk import World,Player
from passage import gate,uv,local,SILL,turn,xy,point,width,EYE,LIFTS
from math import hypot,pi,dist
import sys,json
from pathlib import Path

def run(dest):
 p=Player(World());a=Inside();issues=[];results=[]
 for fps in (30,60,144):
  dt=1./fps
  for i,e in enumerate(a.doors):
   a.outdoors(p,i,True);err='';peak=0.;ang=0.;dF=0.
   def pose():
    o=a.pose() if a.active else p
    return (o.x,o.y,o.eye),o.yaw,o.pitch,a.zoom(p)
   def compare(last):
    nonlocal peak,ang,dF
    new=pose()
    peak=max(peak,dist(last[0],new[0]));ang=max(ang,abs(turn(last[1]-new[1])),abs(last[2]-new[2]))
    dF=max(dF,abs(last[-1]-new[-1]))
   for j in range(fps*4):
    a.prepare_step(p);last=pose()
    p.step(dt,1,0,False,False)
    crossed=a.crossed(p);compare(last)
    if crossed:break
   lat,dep=uv(e,p.x,p.y)
   if not a.active or a.entry!=e:err='entry'
   else:
    for m in range(6*fps):
     last=pose();a.move(dt,1,0,False,0,0,0)
     compare(last)
     if local(e,a.x,a.y)[1]>=(2.18 if i in LIFTS else .94):break
    if m>=6*fps-1:err='lobby'
    # Back out while continuing to look indoors.
    for m in range(6*fps):
     last=pose()
     ix=a.move(dt,-1,0,False,0,0,0)
     if ix!=None:a.walk_out(p,ix)
     compare(last)
     if not a.active:break
    if a.active:err+=' exit'
    elif ix!=i:err+=' wrongdoor'
    else:
     for h in range(int(.54*fps)):
      last=pose();a.prepare_step(p);p.step(dt,-1,0,False,False)
      a.crossed(p);compare(last)
     if a.active or uv(e,p.x,p.y)[1]>-.76:err+=' stuck'
   if peak>4.72*dt or ang>1.e-5 or dF>.4*dt:err+=' step'
   info=[fps,i,e['title'],round(lat,3),round(dep,3),round(p.z,2),round(peak/dt,3),round(ang,4),round(dF,5),err]
   results.append(info)
   if err:issues.append(info)
 print('controlled round trips',len(results)-len(issues),'/',len(results))
 for rec in issues[:25]:print(*rec)
 dest.mkdir(exist_ok=True,parents=True)
 (dest/'approach.json').write_text(json.dumps(results,ensure_ascii=False),'utf8')
 return issues
if __name__=='__main__':assert not run(Path(sys.argv[1]))

