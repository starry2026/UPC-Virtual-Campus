from game import *
g=Game(True);g.switch('play');g.hidden=True;g.mute=True
r=g.renderer;r.target=g.viewport();r.fx=.75
for i in range(6):
 g.event(pg.event.Event(pg.KEYDOWN,key=pg.K_u));assert g.player.flying
 r.draw(g.player,0);r.capture(Path('tour%d.jpg'%i));pg.display.flip()
pg.quit()
import survey as sv
from shapely.geometry import Polygon,Point,LineString
from walk import *
import json
fp=json.load(open('footprints.json',encoding='utf8'))
places=json.load(open('data/places.json',encoding='utf8'))
w=World()
for i,k in [(17,18),(20,19),(22,21),(24,23)]:
 b=sv.blocks[i][1];q=sv.blocks[k][1];x=b.bounds[2]-8.2
 assert b.contains(Point(x,b.bounds[1]+1.1)) and q.contains(Point(x,q.bounds[1]+20.1))
 for yy in sorted(range(int(q.bounds[1]+24),int(b.bounds[1]-3)),key=lambda v:abs(v-(q.bounds[1]+b.bounds[1]+20)/2)):
  if all(w.surface(x+j*.2,yy)<.45 for j in range(-27,28)):break
 else:raise Exception(i)
 for sign in [-1,1]:
  p=Player(w);p.x=x-5*sign;p.y=yy;p.z=w.surface(p.x,p.y);p.eye=p.z+1.65;p.yaw=sign*pi/2
  for _ in range(194):p.step(1/60,1,0,False,False)
  assert sign*(p.x-x)>4.6
 print(i,k,'underpass OK',round(x,2),yy)
for i in [1,71,*range(17,34),41,42,43]:
 n,b,t=sv.blocks[i];key=n.replace('号学生公寓','号公寓').replace('研究生公寓','研')
 x,y=next((x,y)for name,x,y,r in places if name==key)
 assert b.contains(Point(x,y)) and any(Polygon(q).contains(Point(x,y)) for q in fp['buildings']),(n,x,y)
print('22 map pins OK')
