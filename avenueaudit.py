"""Check the actual triangulated asphalt, not just map centerlines. Run after geometry.py."""
import numpy as np, shapely as sh, json
from pathlib import Path
from shapely.geometry import LineString
def get(n):return json.loads(Path(n+'.json').read_text('utf8'))
a=np.load('world-source.npz')
k=max(i for i,n in enumerate(a['labels']) if n=='公共道路与人行道')
f=a['f'][slice(*a['starts'][k:k+2])]
v=a['v']
key=v[f[:,0],9]
def triangles(m):
 q=f[key==m]
 polys=sh.polygons(v[q,:2])
 return sh.STRtree(polys[sh.area(polys)>.0000001])
asphalt=triangles(38)
fp=get('footprints')
def test(l,offsets,spacing):
 n=0
 for offset in offsets:
  curve=l.offset_curve(offset) if offset else l
  points=sh.line_interpolate_point(curve,np.arange(.7,curve.length-.7,spacing))
  hits=np.unique(asphalt.query(points,predicate='intersects')[0])
  missing=np.delete(points,hits)
  assert len(missing)==0,(len(missing),missing[:4],l.bounds,offset)
  n+=len(points)
 return n
num=0;count=0;lib=0
for name,pts,w in fp['streetnames']:
 if w<=12:continue
 line=LineString(pts)
 offsets=[-3.8,0,3.8]if w<20 else [-9.3,-5.7,-2.1,2.1,5.7,9.3]
 count+=len(offsets)
 num+=test(line,offsets,1.)
for pts,w in fp['lanes']:
 line=LineString(pts)
 if line.bounds[0]>-82 and line.bounds[2]<-73 and line.length>300 or (44<line.bounds[0]<48 and line.bounds[2]<56 and line.length>94):
  lib+=test(line,[-w*.4,0,w*.4],.25)
assert count==18 and lib>5000
assert get('avenuecheck')['plazaOverlap']==0
assert not any(get('paintcheck')[k] for k in ['outside','road_wall','thresholds','road_overlap'])
print('Asphalt OK',count,'directional lanes',num,'samples;',lib,'library samples')


