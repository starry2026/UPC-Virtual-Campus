"""Capture in-engine walkthrough evidence. No generated or retouched images."""
import sys,time,json,math
from pathlib import Path
from game import Game,pg
from collections import defaultdict
from math import sin,cos,atan2,hypot,pi,radians
from PIL import Image
import numpy as np
def run(out):
 out.mkdir(exist_ok=True,parents=True)
 sys.argv.append('--roam-test')
 g=Game(True);a=g.rooms;r=g.renderer;p=g.player
 assert g.size==(1920,1080)
 g.switch('play');g.hidden=True
 r.set_sky(0);g.hud.env=0;t=time.perf_counter();ix=[]
 def snap(tag):
  camera=a.pose()if a.active else p
  r.draw(camera,2.41)
  path=out/(tag+'.jpg');r.capture(path)
  assert r.ctx.error=='GL_NO_ERROR'
  pg.event.pump()
  arr=np.asarray(Image.open(path).resize((112,63))).astype('f4')
  ix.append([tag,round(float(arr.std()),2),round(float(arr.mean()),2)])
 for i,e in enumerate(a.doors):
  a.outdoors(p,i,True);r.fx=.977
  # Keep the door header in the shot on the rising entrance stairs.
  p.pitch+=.088 if i not in (43,51,59,111,120)else .029
  snap('gate'+str(i))
  if i%40==0:print('facade',i,round(time.perf_counter()-t,2),flush=True)
 for b in a.bld:
  i=b['id'];a.enter(b['doors'][0]);r.fx=1.107
  if b['kind']=='dorm':
   snap('foyer'+str(i));a.jump_room(dorm_only=True)
   a.pitch=-.079
  elif b['kind'] in ('gym','pool'):
   a.x=-a.plan['L']/2+1.024;a.y=-a.plan['D']/2+1.162
   a.yaw=1.073;a.pitch=.066 if i==6 else -.012;r.fx=1.067
  elif a.plan['rooms']:
   kind=b['kind']
   if kind=='library':kind='library' if i==5 else 'reading'
   if i==14:kind='lecture'
   room=next((v for v in a.plan['rooms'] if v[4]==kind),a.plan['rooms'][0])
   g.action(('room',room[0]))
   a.yaw+=.045;a.pitch=-.071
  elif b['kind']=='link':
   a.x=-a.plan['L']/2+1.74;a.y=.093;a.yaw=1.564
  else:
   a.y+=.062;a.pitch=-.129
   if a.plan['D']<4.:a.pitch=-.213;r.fx=1.26
  snap('b'+str(i))
  if b['kind']=='dorm':
   a.yaw+=.916;a.pitch=-.198;a.y+=a.current()[3]*.734
   snap('desk'+str(i))
   if a.plan['balcony']:
    a.lift(3);a.jump_room(dorm_only=True)
    a.y+=a.current()[3]*7.442;a.pitch=-.268;a.yaw+=.15;r.fx=1.08
    snap('deck'+str(i))
 for tag,bi,what in [('sinks',25,'wash'),('showers',25,'shower'),('cafeteria',9,'food'),('study',5,'reading'),('lecture',14,'lecture')]:
  a.enter(a.bld[bi]['doors'][0])
  if what=='shower':a.lift(1)
  v=next(q for q in a.plan['rooms'] if q[4]==what);g.action(('room',v[0]));snap(tag)
 a.enter(12);a.lift(1);snap('hallway')
 g.action('stairs');snap('stairs')
 a.lift(-1);a.jump_room();g.hidden=False
 g.frame(.016,defaultdict(int),(0,0));r.capture(out/'play.jpg')
 g.action('floorplan');g.frame(.016,defaultdict(int),(0,0));r.capture(out/'floor.jpg')
 g.action('rooms');g.frame(.016,defaultdict(int),(0,0));r.capture(out/'directory.jpg')
 g.switch('play');g.hidden=True
 a.enter(12);a.jump_room();snap('room')
 a.lift(3);a.jump_room();a.y+=a.current()[3]*3.722;a.pitch=-.109;snap('window')
 a.y+=a.current()[3]*3.62;a.yaw+=pi;a.pitch=-.086;snap('return')
 a.enter(12);a.jump_room();a.yaw+=1.05;a.pitch=-.241;a.y+=a.current()[3]*2.675;snap('objects')
 a.enter(12);a.lift(2);a.jump_room();a.y+=a.current()[3]*4.922;a.pitch=-.038
 for j in (1,2):
  r.set_sky(5);r.weather.set(j)
  for _ in range(35):g.frame(.031,defaultdict(int),(0,0))
  r.capture(out/(('rain' if j==1 else 'snow')+'.jpg'))
 result={'files':len(list(out.glob('*.jpg'))),'time':round(time.perf_counter()-t,1),'roomshots':ix,'graphics':r.ctx.info['GL_RENDERER']}
 (out.parent/'gallery.json').write_text(json.dumps(result,ensure_ascii=False),'utf8')
 print('all shots',result['files'],result['time'],sorted(ix,key=lambda q:q[1])[:3])
 pg.quit()
if __name__=='__main__':run(Path(sys.argv[1]))
