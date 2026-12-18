from game import *
from walk import ENTRANCES
from math import hypot
from collections import defaultdict
dest=Path(sys.argv[-1])
dest.mkdir(exist_ok=True)
g=Game(True);g.mute=True;g.switch('play');g.hidden=True
def cycle(mod):
 g.event(pg.event.Event(pg.KEYDOWN,key=pg.K_g,mod=mod))
 g.frame(.016,defaultdict(int),(0,0))
for i,(name,_,__,x,y,z,a,b) in enumerate(ENTRANCES):
 cycle(0)
 p=g.player
 assert p.location()==name and not p.flying and p.z<80 and hypot(p.x-x,p.y-y)<.1,(i,p.location(),name)
 g.renderer.capture(dest/f'{i}.jpg');pg.display.flip()
cycle(0);assert g.gateIndex==0
cycle(pg.KMOD_SHIFT);assert g.gateIndex==len(ENTRANCES)-1
pg.quit()
print(len(ENTRANCES),'views OK')

