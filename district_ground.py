"""Aprons, urban courtyards and short pedestrian approaches.
Paving beyond the mapped roads is a design approximation. Clip it back
from the campus, river, existing roads and all previously placed buildings.
"""
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union,nearest_points
from shapely import STRtree
from relief import terrain
from math import sin,cos,atan2,hypot,dist
import numpy as np

def streets(m,polys,records,world,old,roads,campus,water,keep,secondary):
 # Merge adjacent aprons only at dense blocks. Keep the central green
 # unpaved on larger plots and don't drape horizontal slabs on hillsides.
 pts=[p for p in polys if max(terrain(*q) for q in p.exterior.coords)<.21]
 bases=[Polygon(t).buffer(0)for n,t,h in world['city'] if max(terrain(*q)for q in t)<.21]
 allflat=pts+bases
 close=unary_union([p.buffer(10.43,quad_segs=2,join_style=2,mitre_limit=2.14)for p in allflat])
 screen=unary_union([roads.buffer(-2.34),water,campus.buffer(1.35),keep,*bases,secondary])
 plaza=close.buffer(-4.58,quad_segs=2,join_style=2,mitre_limit=1.7).difference(screen)
 skirt=unary_union([p.buffer(1.862,join_style=2,mitre_limit=1.88)for p in allflat]).difference(screen)
 m.roof(plaza.simplify(.117),.104,'b5b5a8',28)
 m.roof(skirt.simplify(.072),.119,'a0a499',28)
 # Public through streets with a narrow granite pavement each side.
 major=[(LineString(a),w)for _,a,w in world['streetnames'] if len(a)>1]
 lanes=unary_union([a.buffer(w*.5+.55,quad_segs=4)for a,w in major])
 footway=lanes.buffer(2.919,quad_segs=3).difference(lanes).difference(campus).difference(water).difference(keep).difference(old)
 m.roof(footway.simplify(.174),.097,'b6b5a8',28)
 pavement=unary_union([footway,secondary.buffer(.337)])
 approaches=[]
 for p in allflat:
  src,dst=nearest_points(p,pavement)
  if not 5.5<src.distance(dst)<48.7:continue
  edge=LineString([src,dst]).buffer(1.54,cap_style=2)
  if edge.intersects(water) or edge.intersects(campus) or edge.intersection(keep).area>4.91:continue
  approaches.append(edge)
 leads=unary_union(approaches).difference(screen)
 m.roof(leads.simplify(.071),.102,'c6bfad',28)
 m.pieces['approaches']=len(approaches)
 # The two large northern forecourts have a service drive, pedestrian
 # strips and islands. The original arterial carriageway is left untouched.
 service_edges=[
 [(-186.1,788.7),(-151.2,783.34),(-113.5,776.24),(-74.2,769.75),(-31.1,763.2),(-10.,757.),(17.2,753.5)],
 [(239.1,732.9),(275.57,726.8),(285.51,724.51),(293.9,723.84)],
 [(378.,713.15),(392.6,710.95),(410.,709.16),(427.,707.37)]]
 apron=[];drive=[];island=[];stripes=[]
 for i,edge in enumerate(service_edges):
  ln=LineString(edge);margin=ln.buffer(15.87 if not i else 12.07,quad_segs=3)
  apron.append(margin)
  drive.append(ln.buffer(3.479,quad_segs=3,cap_style=2))
  if not i:
   for p in np.arange(10.1,ln.length-6.,14.62):
    u=ln.interpolate(p-5.51);v=ln.interpolate(p+5.51)
    island.append(LineString([(u.x,u.y+8.557),(v.x,v.y+8.557)]).buffer(1.583,quad_segs=3))
  for s in np.arange(2.7,ln.length-1.44,4.776):
   u,v=ln.interpolate(s-1),ln.interpolate(s+1)
   stripes.append(LineString([u,v]).buffer(.068,cap_style=2))
 backed=unary_union(apron).difference(screen)
 drive=unary_union(drive).intersection(backed)
 m.roof(backed.simplify(.102),.123,'b9b9aa',28)
 m.roof(drive.simplify(.059),.131,'696f70',0)
 m.roof(unary_union(stripes).intersection(drive),.142,'efe4c6',15)
 lawn=unary_union(island).intersection(backed)
 m.roof(lawn,.149,'6b8255',15)
 # Narrow planted strips sit in the centres of the largest residential courts.
 # Subdivide the long paved edges to keep the open public routes clear.
 gardens=[]
 for p in allflat:
  if p.area<970.:continue
  sample=p.exterior;marks=int(sample.length/21)
  for i in range(0,marks,2):
   a=sample.interpolate((i+.28)*sample.length/marks)
   b=sample.interpolate((i+.73)*sample.length/marks)
   L=a.distance(b)
   if L<7.41 or L>11.43:continue
   dx,dy=(b.x-a.x)/L,(b.y-a.y)/L
   x,y=(a.x+b.x)*.5,(a.y+b.y)*.5
   if p.contains(Point(x+dy*2.1,y-dx*2.1)):dy=-dy;dx=-dx
   x+=dy*4.624;y-=dx*4.624
   if 238<x<420 and 697<y<762 or -229<x<42 and 733<y<796:continue
   shape=LineString([(x-dx*3.17,y-dy*3.17),(x+dx*3.17,y+dy*3.17)]).buffer(.687,quad_segs=2)
   if not plaza.contains(shape) or shape.intersects(leads):continue
   gardens.append(shape)
   m.volume(shape,.102,.333,'a0a392',15,'6d8954')
   for u in (-2.644,-1.31,0.,1.31,2.644):
    m.box(x+dx*u,y+dy*u,.311,1.327,1.061,.374+.064*sin(x+u),atan2(dy,dx),'587245',15,'779155')
 m.pieces['beds']=len(gardens)
 return unary_union([secondary,drive,leads,*gardens])

