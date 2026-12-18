from game import *
from collections import defaultdict
import math
g=Game(True);g.switch('play');g.hidden=True;g.mute=True
p=g.player;dest=Path(sys.argv[-1]);dest.mkdir(exist_ok=True)
def save(i):
 g.frame(.016,defaultdict(int),(0,0));g.renderer.capture(dest/(str(i)+'.jpg'));pg.display.flip()
for i in range(33):
 g.event(pg.event.Event(pg.KEYDOWN,key=pg.K_i,mod=0))
 assert p.z<80 and p.location().endswith('侧门')
 save(i)
for j,v in enumerate([(13,64,2.35,266,14),(24,43,2.3,7,8),(-163,285,2,85,12),(-267,105,8,90,4),(-344,466,2,75,10),(-15,535,2,67,7),(-378,516,2.1,285,6),(-58,276,4,0,9),(0,49,13,345,-12),(-156,51,5,359,12),(-457,121,4,190,7),(-246,287,4,310,10)]):
 p.flyto(*v);save(33+j)
print(g.renderer.ctx.error);pg.quit()
