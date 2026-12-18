"""Validate all sky / precipitation combinations, shelter switching, motion and frame times."""
import sys,time,math
from collections import defaultdict
import pygame as pg
from orbits import NAMES,WEATHER,DEFAULT
def check_weather(g,dest):
 dest.mkdir(parents=True,exist_ok=True)
 g.mute=True;r,p=g.renderer,g.player
 def log(*args):
  s=' '.join(map(str,args));print(s,flush=True)
  with (dest/'weather.log').open('a',encoding='utf8') as f:f.write(s+'\n')
 (dest/'weather.log').write_text('')
 log(r.ctx.info['GL_RENDERER'],g.size)
 def frame(w=False):
  g.frame(1/60,defaultdict(int,{pg.K_w:w}),(1.4 if w else 0,0))
 def cap(n):
  frame();r.capture(dest/(str(n)+'.jpg'));pg.display.flip()
 def key(k,reverse=False):
  g.event(pg.event.Event(pg.KEYDOWN,key=k,mod=pg.KMOD_SHIFT if reverse else 0))
 def pose():return p.x,p.y,p.z,p.eye,p.yaw,p.pitch,p.flying
 def climate(j):
  g.action(('weather',j));r.weather.set(j,True)
  assert g.hud.weather==r.weather.target==j
 def env(i):
  for _ in range(len(NAMES)):
   if g.hud.env==i:break
   key(pg.K_x)
  assert g.hud.env==i==r.skies.mode
 cap('start')
 for j in (1,2,0):
  pt=(210+139*j,473);assert g.hud.action(pt)==('weather',j)
  g.event(pg.event.Event(pg.MOUSEBUTTONDOWN,pos=tuple(round(a*1.5) for a in pt),button=1))
  assert r.weather.target==j
  for _ in range(8):g.frame(.11)
  assert tuple(r.weather.phase)==(j==1,j==2)
 key(pg.K_c);g.hidden=True
 snap=pose()
 for i in (5,6,7,8,0,1,2,3,4):
  env(i)
  for j in (0,1,2):
   climate(j);cap(3*i+j);assert pose()==snap
  err=r.ctx.error;assert err=='GL_NO_ERROR',err
  log(i,NAMES[i],err)
 key(pg.K_9);assert r.weather.target==0
 key(pg.K_9,True);assert r.weather.target==2
 key(pg.K_ESCAPE);g.hidden=False;cap('pause')
 key(pg.K_ESCAPE);g.hidden=True;g.qtime=0;g.skyuntil=0
 spots=[(-76.5,218,1.68,1,-4),(-167,276.7,1.76,88,7),(-11.58,-211.3,2.15,0,6),(-58,276,3.5,0,10),(-23,-135.16,25.6,270,1),(25,35,2.1,0,3),(488,-129,2.,1,-8),(50,261,74,338,-16)]
 for i in (0,5):
  env(i)
  for k,spot in enumerate(spots):
   p.flyto(*spot)
   for j in (0,1,2):
    climate(j);cap(30+i//5*24+k*3+j)
   assert r.ctx.error=='GL_NO_ERROR'
 log('24 comparisons per sky OK')
 env(7)
 for j in (0,1,2):
  climate(j)
  for i in (0,1,7):
   p.flyto(*spots[i]);g.skipmouse=0
   for _ in range(3):frame();pg.display.flip()
   start=pose();r.ctx.finish();begin=time.perf_counter()
   for _ in range(32):frame(True);pg.display.flip()
   r.ctx.finish();elapsed=time.perf_counter()-begin
   err=r.ctx.error;assert err=='GL_NO_ERROR' and math.dist(start[:2],pose()[:2])>1.,err
   log('fps',WEATHER[j],i,round(32./elapsed,1),err)
 key(pg.K_0);assert p.flying and abs(p.x+76.5)<.005 and abs(p.y-218.)<.005
 key(pg.K_r);assert not p.flying;g.hidden=False
 key(pg.K_9);cap('walking')
 key(pg.K_f);key(pg.K_9);cap('flying')
 assert r.ctx.error=='GL_NO_ERROR'
 log('OK')


