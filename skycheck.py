import pygame as pg, time,math
from collections import defaultdict
from orbits import NAMES,DEFAULT
def test_orbit(g,dest):
 dest.mkdir(parents=True,exist_ok=True)
 g.mute=True
 (dest/'orbit.log').write_text('')
 r,p=g.renderer,g.player
 def draw(k=0):
  g.frame(1/60,defaultdict(int,{pg.K_w:k>0}),(1.7 if k else 0.,-.15 if k else 0.))
 def snap(n):
  draw();r.capture(dest/(str(n)+'.jpg'));pg.display.flip()
 def press(k,rev=False):
  g.event(pg.event.Event(pg.KEYDOWN,key=k,mod=pg.KMOD_SHIFT if rev else 0))
 def pose():return p.x,p.y,p.z,p.eye,p.pitch,p.yaw,p.flying
 def report(*args):
  rec=' '.join(map(str,args));print(rec,flush=True)
  with (dest/'orbit.log').open('a',encoding='utf8')as f:f.write(rec+'\n')
 report(r.ctx.info['GL_RENDERER'],g.size,r.ctx.info['GL_MAX_TEXTURE_IMAGE_UNITS'])
 snap('start')
 assert g.hud.action((400,586))=='sky'
 g.action('sky');assert r.skies.mode==(DEFAULT+1)%len(NAMES)
 press(pg.K_x,True);assert r.skies.mode==DEFAULT
 press(pg.K_c);g.hidden=True
 assert p.flying and abs(p.y-184)<.01
 for j in range(len(NAMES)):
  last=pose();k=(DEFAULT+j)%len(NAMES)
  if j:press(pg.K_x)
  r.ctx.finish();assert last==pose() and k==g.hud.env==r.skies.mode
  snap(k)
  press(pg.K_z);snap(1*len(NAMES)+k)
  press(pg.K_z);snap(2*len(NAMES)+k)
  press(pg.K_z);snap(3*len(NAMES)+k)
  press(pg.K_r);assert not p.flying
  snap(4*len(NAMES)+k);press(pg.K_c)
  for i in range(3):draw();pg.display.flip()
  start=pose();r.ctx.finish();t=time.perf_counter()
  for i in range(36):
   draw(i+1);pg.display.flip()
  r.ctx.finish();elapsed=time.perf_counter()-t
  distance=math.dist(start[:2],pose()[:2])
  err=r.ctx.error
  report(k,NAMES[k],round(36/elapsed,1),'fps',round(distance,2),'m',err)
  assert err=='GL_NO_ERROR' and distance>1
  p.flyto(-27,184,37,1,12.5)
 press(pg.K_x);assert r.skies.mode==DEFAULT
 press(pg.K_ESCAPE);snap('pause')
 press(pg.K_ESCAPE);g.hidden=False;press(pg.K_x);snap('flying')
 press(pg.K_r);press(pg.K_x);snap('walking')
 report('OK')

