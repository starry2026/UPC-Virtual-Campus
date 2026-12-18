from walk import *
w=World()
p=Player(w)
def go(route):
 p.x,p.y=route[0];p.vx=p.vy=0;p.eye=1.8;p.z=w.surface(p.x,p.y);p.flying=False
 for x,y in route[1:]:
  for j in range(2600):
   dx=x-p.x;dy=y-p.y
   if hypot(dx,dy)<.18:break
   p.yaw=atan2(dx,dy)
   p.step(1/60,1,0,True,False)
  p.vx=p.vy=0
  if hypot(dx,dy)>.18:
   print('BLOCK',x,y,p.x,p.y,p.z);return False
 print('OK',route[0],route[-1]);return True
r=[(430,104.5),(344,113.45),(316,123.2),(272.7,135.87),(177.15,164.89),(85,161),(29,160),(-29,160),(-79.32,164),(-94,163),(-180,161.5),(-230,160),(-274,160.65),(-274,167.3)]
lib=r[:7]+[(0,160),(0,240),(16,244),(16,280),(0,292),(0,312)]
for a in (r,lib,[(0,130),(0,215)],[(133,162),(-29,160),(-79,164),(-78,252),(-76,302)]):
 assert go(a);assert go(a[::-1])


