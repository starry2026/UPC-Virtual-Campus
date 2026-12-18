"""1920x1080 walking benchmark in a hidden game window. No frame rate cap."""
from pathlib import Path
import pygame as pg
from math import sin,cos,radians,pi
from collections import defaultdict
import json,time
def bench(g,dest):
 dest=Path(dest);dest.mkdir(parents=True,exist_ok=True)
 g.switch('play');g.mute=True;g.hidden=False
 r=g.renderer;a=g.rooms;p=g.player
 rows=[]
 assert g.size==(1920,1080)
 def test(name,dt=1/84):
  t=[]
  for i in range(88):
   if i==8:r.ctx.finish();t0=time.perf_counter()
   g.frame(dt,defaultdict(int,{pg.K_w:1}),(.68*cos(i*.096),.17*sin(i*.21)))
   pg.display.flip()
   if i%8==7:
    pg.event.pump();r.ctx.finish()
    if i>7:
     t1=time.perf_counter();t.append(t1-t0);t0=t1
  assert r.ctx.error=='GL_NO_ERROR'
  rows.append(dict(name=name,fps=round(80/sum(t),1),slowest8=round(8/max(t),1)))
  print(rows[-1],flush=True)
 for mode in (2,1):
  if r.lighting.quality:r.lighting.quality=mode
  for i in [0,1,2,3]:
   a.enter(12)
   if i==0:a.jump_room()
   if i==1:a.lift(1)
   if i==2:
    a.outdoors(p,12,True);p.yaw+=.015
   if i==3:
    a.enter(105);a.jump_room()
    r.weather.set(1)
   test(str(mode)+' / '+['六人间','公寓走廊','公寓门前','雨天总馆'][i],1/105 if i==2 else 1/84)
   if i==3:r.weather.set(0)
 result={'renderer':r.ctx.info['GL_RENDERER'],'size':list(g.size),'samples':rows}
 (dest/'roomperf.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),'utf8')
 print('ROOM PERF OK',flush=True)
