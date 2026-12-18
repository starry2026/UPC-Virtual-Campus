import time
from collections import defaultdict
from math import sin,cos,radians
import pygame as pg
def run(g,out):
 out.mkdir(exist_ok=True,parents=True)
 g.switch('play');g.hidden=False;g.mute=True
 r=g.renderer;p=g.player;ctx=r.ctx
 rows=[]
 def report(*args):
  rows.append(' '.join(map(str,args)))
  (out/'perf.txt').write_text(chr(10).join(rows),'utf8')
 report(ctx.info['GL_RENDERER'],g.size,len(r.batches),'quality',r.lighting.quality)
 for q in (1,2):
  g.event(pg.event.Event(pg.KEYDOWN,key=pg.K_y))
  assert r.lighting.quality==q
  g.frame(.016,defaultdict(int),(0,0))
 g.qtime=0
 report('route avgFPS slowest8 distance mirrorFrames GL')
 def advance(i):
  g.frame(1/60,defaultdict(int,{pg.K_w:True}),(1.5*sin(.11*i),.25*cos(i*.13)))
  pg.display.flip()
 for j,(x,y,a,b,h) in enumerate([(-167,276.7,88,10,0),(-64,268,10,12,0),(-222,204,179,2,0),(50,261,338,-16,74),(483,-108,185,-5,9),(-107.5,80,23,-39,228)]):
  if h:p.flyto(x,y,h,a,b)
  else:
   p.goto(0);p.x=x;p.y=y;p.z=p.world.surface(x,y);p.eye=p.z+1.65;p.yaw=radians(a);p.pitch=radians(b)
  g.skipmouse=0
  keys=defaultdict(int,{pg.K_w:True})
  for i in range(6):advance(i)
  mirrors=0;ctx.finish();times=[];t=time.perf_counter();x0,y0=p.x,p.y
  for i in range(48):
   advance(i)
   mirrors+=int(r.glass.last is not None)
   if i%8==7:
    ctx.finish();tt=time.perf_counter();times.append(tt-t);t=tt
  g.frame(.016,keys,(0,0));r.capture(out/(str(j)+'.jpg'))
  report(j,round(48/sum(times),1),round(8/max(times),1),round(((p.x-x0)**2+(p.y-y0)**2)**.5,1),mirrors,ctx.error)
 assert all(row.endswith('GL_NO_ERROR') for row in rows[2:])
 report('OK')
