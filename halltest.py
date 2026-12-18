from game import *
g=Game(True);g.switch('play');g.hidden=True;g.mute=True
r=g.renderer;r.target=g.viewport();r.fx=.775
for i in range(6):
 g.event(pg.event.Event(pg.KEYDOWN,key=pg.K_t));assert g.player.flying
 r.draw(g.player,0);r.capture(Path('visit%d.jpg'%i));pg.display.flip()
pg.quit()
from walk import *
w=World()
def travel(x,y,X,Y):
 p=Player(w);p.x=x;p.y=y;p.z=w.surface(x,y);p.eye=p.z+1.65
 for a,b in [(X,Y),(x,y)]:
  for _ in range(1400):
   d=hypot(a-p.x,b-p.y)
   if d<.09:break
   p.yaw=atan2(a-p.x,b-p.y);p.step(1/60,1,0,False,False)
  print(a,b,round(p.x,2),round(p.y,2),round(p.z,2),'OK' if d<.09 else 'BLOCKED')
  p.vx=p.vy=0
for q in [(-58,278,-58,302.93),(-10,356,-10,391.16),(19,78,37.8,78)]:travel(*q)
