from game import *
from math import atan2, degrees
import math
g=Game(True)
g.renderer.fx=.8391
d=Path(sys.argv[-1]);d.mkdir(exist_ok=True)
plan=json.load(open(sys.argv[-2],encoding="utf8"))
vs=[]
for k in [11,19,23,0,5,7,16,31,29,2]:
 i,name,(x,y),(nx,ny)=plan[k]
 a=x+nx*12-ny*3.3;b=y+ny*12+nx*3.3
 vs.append((a,b,2.4,degrees(atan2(x-a,y-b)),7.5))
vs.extend([(20,44,2.4,15,11),(11,68,2.6,275,15),(-15.7,535,2,65,6),(-385,510,2.1,302,6),(-156,51,4.4,359,12),(-342,465,2.5,93,10),(-260,105,4,89,8),(20,75,3,2,9),(22,26,2,355,10)])
for j,(x,y,h,a,ang) in enumerate(vs):
 c=SimpleNamespace(x=x,y=y,eye=h,yaw=radians(a),pitch=radians(ang))
 g.renderer.draw(c,.43);g.renderer.capture(d/(str(j)+'.jpg'));pg.display.flip()
print(g.renderer.ctx.error);pg.quit()
