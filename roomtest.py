"""Integration test of the shipping desktop model, with hidden OpenGL context."""
from pathlib import Path
import pygame as pg
from math import pi,hypot
from collections import defaultdict
import json,time
def check_inside(g,dest):
 dest=Path(dest);dest.mkdir(exist_ok=True,parents=True)
 p=g.player;a=g.rooms;t0=time.perf_counter()
 def key(k):
  g.event(pg.event.Event(pg.KEYDOWN,key=k,mod=0))
  g.event(pg.event.Event(pg.KEYUP,key=k,mod=0))
 def reach(inside):
  import roomactions
  for _ in range(10020):
   if not a.guide:break
   roomactions.walk(g,1/51,0,0,False,0,0)
  assert a.guide is None and a.active==inside,('walk incomplete',a.active,a.b and a.b['id'],a.floor,a.x,a.y,p.x,p.y)
 def frame(k=None):
  g.frame(.025,defaultdict(int,k or {}),(0,0))
  pg.event.pump()
  err=g.renderer.ctx.error
  assert err=='GL_NO_ERROR',err
 def snap(n):
  frame()
  g.renderer.capture(dest/(str(n)+'.jpg'))
  pg.display.flip()
 def click(x,y):
  g.event(pg.event.Event(pg.MOUSEBUTTONDOWN,button=1,pos=(x,y)))
  g.event(pg.event.Event(pg.MOUSEBUTTONUP,button=1,pos=(x,y)))
 snap(0);click(150,347);assert g.mode=='rooms';snap(1)
 click(318,143);frame();click(404,219);assert a.active and a.current()[4]=='dorm'
 snap(2);key(pg.K_RETURN);assert g.mode=='floorplan';snap(3)
 target=next(rect for rect,k in g.hud.buttons if k==('room',2))
 click(round((target[0]+target[2])/2),round((target[1]+target[3])/2));assert g.mode=='play' and a.current()[0]==2;snap(4)
 key(pg.K_RIGHTBRACKET);r=a.current()
 key(pg.K_LEFTBRACKET);assert a.current()!=r
 key(pg.K_PAGEUP);assert a.floor==1;snap(5)
 key(pg.K_RETURN);frame();g.action('stairs');snap(6)
 for i in range(71):frame({pg.K_w:1})
 assert a.flight==1,(a.flight,a.x,a.y)
 snap(7);key(pg.K_PAGEDOWN);key(pg.K_BACKSPACE);reach(False);assert not a.active
 snap(8)
 key(pg.K_SLASH);snap(9)
 key(pg.K_2);snap(10);key(pg.K_ESCAPE);assert g.mode=='play'
 for j in range(5):key(pg.K_g)
 assert g.gateIndex==4
 snap(11);key(pg.K_RETURN);reach(True);assert a.active and a.entry['id']==12
 snap(12);key(pg.K_ESCAPE);assert g.mode=='pause';snap(13)
 key(pg.K_ESCAPE);assert g.mode=='play';key(pg.K_BACKSPACE)
 # All real exterior approaches enter the right building and come back to their own doorway.
 seen=set();fails=[]
 for i,e in enumerate(a.doors):
  a.outdoors(p,i,True);g.nearIndex=-1
  d=a.near(p,-1)
  if d==None or d['id']!=i:fails.append([i,d and d['id']]);continue
  key(pg.K_RETURN);reach(True);assert a.active and a.entry['id']==i
  if e['b']not in seen:frame()
  seen.add(e['b'])
  key(pg.K_BACKSPACE);reach(False);assert not a.active and p.world.surface(p.x,p.y)<86
 assert not fails,('approach',fails)
 # Every floor can become the active model, including the last of each stairwell.
 for b in a.bld:
  a.enter(b['doors'][0])
  for j in range(b['floors']):
   a.setfloor(j);g.renderer.rooms.prepare((0.,0.,0.));g.renderer.rooms.sync()
   assert sum(obj[2] for obj in g.renderer.rooms.groups)>40
 for i in (12,2,24,40,60,104,105,106,121,123,124,120):
  a.outdoors(p,i,True);a.grace=0
  for _ in range(144):
   if a.active:break
   K=defaultdict(int,{pg.K_w:1})
   a.prepare_step(p);p.step(.033,1,0,False,False)
   import roomactions
   roomactions.threshold(g,.033,1)
   if _==95 and not a.active:
    # At the end of an approach an explicit Enter is also supported.
    key(pg.K_RETURN)
  assert a.active and a.entry['id']==i,('walk into',i,a.entry['id'],p.x,p.y)
 g.hidden=True
 for num,k,kind in [(14,27,'dorm'),(15,71,'dorm'),(16,43,'dorm'),(17,2,'class'),(18,5,'reading'),(19,76,'library'),(20,4,'dining'),(21,9,'food'),(22,11,'guest'),(23,50,'auditorium'),(24,8,'clinic'),(25,10,'maker'),(26,40,'fitness'),(27,6,'gym'),(28,74,'pool'),(29,77,''),(30,17,'wash'),(31,25,'shower')]:
  a.enter(a.bld[k]['doors'][0])
  if kind=='shower':a.lift(1)
  if kind=='pool':
   assert a.floor==3 and a.b['floorNames'][a.floor]=='1F'
   a.lift(-1);assert a.b['floorNames'][a.floor]=='B1'
   a.lift(-1);assert a.b['floorNames'][a.floor]=='B2'
  if kind:
   r=next((row for row in a.plan['rooms'] if row[4]==kind),None)
   assert r is not None,(a.b['name'],a.floor,kind,{row[4]for row in a.plan['rooms']})
   g.action(('room',r[0]))
  snap(num)
 # Use a room, turn, switch weather and walk out through a secondary door.
 a.enter(12);a.jump_room();g.hidden=False
 key(pg.K_9);key(pg.K_x)
 for _ in range(18):frame({pg.K_w:1})
 snap(32);key(pg.K_9);snap(33)
 first=a.entry['id'];second=next(i for i in a.b['doors'] if i!=first)
 g.action(('exit',second));reach(False)
 from passage import uv
 sx,sy=uv(a.doors[second],p.x,p.y)
 assert abs(sx)<.018 and -1.48<sy< -1.446,(sx,sy)
 snap(34);key(pg.K_RETURN);reach(True);assert a.active
 key(pg.K_f);assert not a.active and p.flying
 snap(35)
 g.event(pg.event.Event(pg.KEYDOWN,key=pg.K_y,mod=pg.KMOD_SHIFT))
 assert g.mode=='play'
 g.event(pg.event.Event(pg.KEYDOWN,key=pg.K_y,mod=pg.KMOD_SHIFT))
 key(pg.K_y);frame();assert g.mode=='rooms' and g.hud.group==6
 from roomui import items,TOPICS,highlights
 selected=[]
 for tag,name in TOPICS[1:]:
  target=next(rect for rect,k in g.hud.buttons if k==('filter',tag))
  click(round((target[0]+target[2])/2),round((target[1]+target[3])/2));frame()
  assert g.hud.tour_filter==tag and len(items(g.hud))>0
  selected.extend(highlights(a).index(b) for b in items(g.hud))
  assert next(k[1]for rect,k in g.hud.buttons if k[0]=='spot')==highlights(a).index(items(g.hud)[0])
 assert sorted(selected)==list(range(len(highlights(a))))
 g.action(('filter','all'));frame()
 for i,spot in enumerate(a.data['highlights']):
  g.action(('spot',i));frame()
  assert (a.b['id'],a.floor,a.current()[0])==(spot['b'],spot['f'],spot['n']),i
  key(pg.K_RETURN);frame();assert g.mode=='floorplan';key(pg.K_ESCAPE)
 for i,spot in enumerate(a.data.get('districtViews',[])):
  g.action(('spot',len(a.data['highlights'])+i));frame()
  assert not a.active and p.flying==(spot['fly'][2]>3) and (p.flying or p.world.surface(p.x,p.y)<80),i
 result=dict(districtViews=len(a.data.get('districtViews',[])),highlights=len(a.data['highlights']),buildings=len(seen),doors=len(a.doors),floors=sum(b['floors'] for b in a.bld),screens=36,graphics=g.renderer.ctx.info['GL_RENDERER'],time=round(time.perf_counter()-t0,2))
 (dest/'inside.json').write_text(json.dumps(result,ensure_ascii=False),'utf8')
 print(result,flush=True)

