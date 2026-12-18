from pathlib import Path
import json
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from walk import SPOTS,Player,World
def inspect(path):
 f=json.loads(Path(path).read_text('utf8'))
 walls=unary_union([Polygon(p)for p in f['buildings']])
 hits=[];surface=[]
 for i,(q,w) in enumerate(f['lanes']):
  ln=LineString(q)
  if ln.intersection(walls).length>.01:hits.append(i)
  if ln.buffer(w/2,cap_style='flat').intersection(walls).area>.1:surface.append(i)
 outside=[Polygon(b) for n,b,h in f.get('city',[])]
 # The seafront arterial predates lanes[] and is part of the base mesh.
 coast=Polygon([(-2150,-265.216),(-2150,-214.72),(2150,-214.72),(2150,-265.216)])
 coast_pavement=Polygon([(-2150,-274.716),(-2150,-265.216),(2150,-265.216),(2150,-274.716)])
 return dict(coast_road=sum(b.intersection(coast).area>.01 for b in outside),coast_walk=sum(b.intersection(coast_pavement).area>.01 for b in outside),paths=len(f['lanes']),crossing=len(hits),edge=len(surface),external=len(outside),oncampus=sum(b.intersection(Polygon(f['bounds'])).area>.1 for b in outside),colliding=sum(b.intersection(c).area>.1 for i,b in enumerate(outside)for c in outside[:i]))
if __name__=='__main__':
 import sys
 for path in sys.argv[1:]+['footprints.json']:print(path,inspect(path))
 p=Player(World())
 for i in range(len(SPOTS)):
  p.goto(i);p.launch();p.land();assert p.world.surface(p.x,p.y)<80
 print(len(SPOTS),'spawn, takeoff and landing OK')

