"""Prepare the additional ONLY, off-campus footprint layer.
Run with the rectangular extract of the TGE GeoParquet mirror and no network.
An extract row is source / tile ID / height / variance / WGS84 exterior.
This file converts spatial data to local metres. The input data remain separate
from the original campus, OSM roads and the hand-modelled 82 neighbouring blocks.
"""
from pathlib import Path
from collections import Counter
from math import *
import sys,json
import numpy as np
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
from shapely import prepare
from shapely.geometry.polygon import orient
import survey as sv
from relief import terrain
root=Path('data')/'district'

def old_footprints():
 world=json.loads(Path('footprints.json').read_text('utf8'))
 old=unary_union([Polygon(r).buffer(4.1,join_style=2)for n,r,h in world['city']])
 roads=unary_union([LineString(r).buffer(.5*w+3.15)for *_,r,w in world['streetnames']+world['lanes'] if len(r)>1])
 campus=unary_union([sv.site,Polygon(world['bounds']).buffer(0),*[Polygon(v).buffer(0)for v in world['buildings']]])
 coast=Polygon(world['water']).buffer(10.)
 return world,old,roads,campus,coast
def biggest(p):
 polys=[g for g in getattr(p,'geoms',[p]) if g.geom_type=='Polygon' and not g.is_empty]
 return max(polys,key=lambda v:v.area) if polys else None
def generate(source):
 world,old,roads,campus,coast=old_footprints()
 extent=box(-1410,-174.,1460,1404)
 # Limit to the original ground plane. Retain water and campus setbacks.
 ban=unary_union([old,roads,coast,campus.buffer(10.),box(-2160,-620,2160,-175)])
 prepare(ban)
 groups=[];removed=Counter()
 raw=json.loads(Path(source).read_text('utf8'))
 for src,i,h,sd,geo in raw:
  if src!='ours2':removed['otherSource']+=1;continue
  q=sv.pt((np.array(geo)-sv.p0)*[111320*cos(radians(sv.p0[1])),110990])
  q=biggest(Polygon(q).buffer(0))
  if q is None or not extent.contains(q):removed['extent']+=1;continue
  if q.area<64 or not isfinite(h) or h<2.5:removed['tooSmall']+=1;continue
  # Simplify digitization noise without replacing a footprint by its envelope.
  q0=q.simplify(1.02,preserve_topology=True)
  if abs(q.area-q0.area)<.13*q.area:q=q0
  if ban.intersects(q):
   if q.intersection(ban).area>.163*q.area:removed['conflict']+=1;continue
   q=biggest(q.difference(ban.buffer(.42)))
   if q is None or q.area<63.:removed['setback']+=1;continue
  if q.buffer(-1.93).is_empty:removed['tooNarrow']+=1;continue
  x,y=q.centroid.coords[0]
  if any(abs(terrain(u,v)-terrain(x,y))>2.91 for u,v in q.exterior.coords):removed['slope']+=1;continue
  groups.append((src,i,h,sd,q))
 out=[];exclusion=[]
 for src,i,h,sd,q in sorted(groups,key=lambda x:(-x[4].area,x[1])):
  if any(r.intersects(q)for r in exclusion):removed['duplicate']+=1;continue
  poly=orient(Polygon(q.exterior.coords),1.)
  exclusion.append(poly.buffer(.79))
  x,y=poly.centroid.coords[0];rec=poly.minimum_rotated_rectangle
  p=list(rec.exterior.coords);sides=sorted([dist(u,v)for u,v in zip(p,p[1:])])
  wide,narrow=sides[-1],sides[0]
  block='北侧' if y>684 and -512<x<965 else '西侧' if x<-420 else '东侧'
  seed=int(i)%41
  if h>37:
   style='office' if narrow>26 or poly.area>1900 or seed%7==4 else 'tower'
  elif h>=15:style='slab' if wide/max(1,narrow)>1.86 else 'civic'
  elif wide>56 or poly.area>1036:style='hall'
  elif h<9.1:style='shop'
  else:style='lane'
  out.append(dict(id=str(i),area=round(poly.area,2),sourceHeight=round(h,2),variance=round(sd,2),
        h=round(max(3.8,min(h,112.)),2),outline=[[round(u,3),round(v,3)]for u,v in list(poly.exterior.coords)[:-1]],
        style=style,side=block))
 root.mkdir(parents=True,exist_ok=True)
 meta=dict(dataset='GlobalBuildingAtlas LoD1, TGE GeoParquet e120_n40_e125_n35',source='ours2',
  license='CC BY-NC 4.0',crs='Tangdaowan local metre grid (survey.pt)',surveyOrigin=sv.p0.tolist(),
  selectionStats=dict(raw=len(raw),omitted=dict(removed),kept=len(out)),
  heights='Estimated by the dataset. Footprints simplified and clipped to the virtual scene. Facades are procedural.',
  buildings=out)
 (root/'neighborhood.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':')),'utf8')
 print(meta['selectionStats'])
 print(Counter(o['side']for o in out),Counter(o['style']for o in out))
if __name__=='__main__':generate(sys.argv[1])

