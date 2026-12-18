# Construct connected regions first, then triangulate them once. All dimensions in metres.
import shapely as shp
from shapely.ops import substring
def polyPieces(g):
 if g.is_empty:return
 if g.geom_type=='Polygon':
  if g.area>.00001:yield g
 elif hasattr(g,'geoms'):
  for piece in g.geoms:yield from polyPieces(piece)
def paveGeometry(g,h,col,mat):
 for poly in polyPieces(g):
  rings=[np.array(c.coords)[:-1,:2] for c in (poly.exterior,*poly.interiors)]
  pts=np.concatenate(rings)
  if len(pts)<3:continue
  ids=ear.triangulate_float64(pts,np.cumsum([len(r) for r in rings],dtype='uint32'))
  for i,j,k in ids.reshape(-1,3):
   a,b,c=pts[i],pts[j],pts[k]
   face([(x,y,terrain(x,y)+h) for x,y in (a,b,c)],col,mat)
def layer(g,h,col,mat):
 # Limit chord lengths on sloping ground; leave flat intersections as a single planar mesh.
 for r,step in ((rect(286,-23,448,14),1.18),(rect(78,113,985,682),2.4)):
  zone=g.intersection(r);g=g.difference(r)
  for part in polyPieces(zone):
   x,y,X,Y=part.bounds
   xx,yy=np.meshgrid(np.arange(x,X,step),np.arange(y,Y,step))
   tile=shp.box(xx.ravel(),yy.ravel(),xx.ravel()+step,yy.ravel()+step)
   shp.prepare(part)
   for piece in shp.intersection(tile[shp.intersects(part,tile)],part):paveGeometry(piece,h,col,mat)
 paveGeometry(g,h,col,mat)
def finish_surface(g,r,minarea):
 mask=shp.set_precision(g,.004)
 mask=mask.buffer(r,quad_segs=4).buffer(-r,quad_segs=4).simplify(.024)
 return unary_union([p for p in polyPieces(mask) if p.area>minarea])
def pathBuffer(line,w):
 return line.buffer(w/2,cap_style='flat',quad_segs=6)
def roadLayers():
 driveMask=unary_union([pathBuffer(l,w) for _,l,w,_ in roads if w>5])
 # Close residual slivers between the two halves at the shared junctions.
 driveMask=driveMask.union(unary_union([Polygon([(-578,142),(-556,146),(-555,163),(-577,159)]),Polygon([(-536,790),(-530,825),(-519,826),(-496,818),(-494,790)]),
                   Polygon([(475,96),(475,104.9),(484,104.3),(497,100.2),(506,99.9),(505,93),(475,92)])]))
 road=shp.set_precision(finish_surface(driveMask,.7,9),0).difference(walls.buffer(.045))
 walks=unary_union([pathBuffer(l,w) for _,l,w,_ in roads if w<=5])
 walks=walks.union(unary_union([LineString([p,q]).buffer(w/2,cap_style='flat') for p,q,w in doorLinks]))
 # Bend the pavement around junctions and trim each threshold at the facade and the kerb.
 sw=unary_union([pathBuffer(l,w+5.14) for _,l,w,e in roads if w>=7 and not e])
 sw=sw.difference(unary_union([rect(-35,152,35,159),rect(-276.64,154,-270.96,166)]))
 path=shp.set_precision(finish_surface(walks.union(sw),.38,2.6),0).difference(road.buffer(.006,quad_segs=2)).difference(walls.buffer(.05))
 path=unary_union([piece for piece in polyPieces(path) if piece.area>2.75 and not piece.buffer(-.29).is_empty])
 global clearPlaza
 clearPlaza=libraryPad.difference(road.buffer(.004,quad_segs=3))
 layer(clearPlaza,.14,'bba999',28)
 layer(road,.128,'74797a',38)
 layer(path,.106,'c4b7a5',28)
 return road,path,walks
tarmac,walkPaving,walkCuts=roadLayers()
paving=unary_union([paving,tarmac,walkPaving])
entryCuts=unary_union([LineString([p,q]).buffer(2.35) for p,q,w in doorLinks]+[LineString([p,q]).buffer(2.5) for _,p,q in labApproaches])
manual=[(274.68,663.03),(294.62,663.53),(-202.12,730.69),(469.25,-149.85),(454.56,-130.8)]
reserved=reserved.union(unary_union([Point(p).buffer(6.6) for p in manual]+[rect(248,641,321,675),rect(-223,713,-186,735),rect(444,-160,476,-138),rect(-37,149,37,171),rect(289,-20,444,11)]))
roadWidths={id(l):w for n,l,w,e in roads}
inner=tarmac.buffer(-.16,quad_segs=3)
shp.prepare(tarmac)
paint=[]; curbPieces=[]; flakes=0
def strokes(line,z,width,color,mode):
 global flakes
 for l in parts(line):
  if l.length< (10.5 if mode=='edge' else 15.6):
   flakes+=1;continue
  if not l.is_simple:continue
  if mode=='edge':runs=[l]
  else:
   count=int((l.length+1.3)/6.15)
   gap=l.length/count
   runs=[substring(l,(i+.5)*gap-1.48,(i+.5)*gap+1.48) for i in range(count)]
  for part in runs:
   geom=pathBuffer(part,width)
   if geom.area<width*part.length*.97 or not tarmac.covers(geom):continue
   paint.append((mode,part.length,geom,z,color))
def roadTrim(name,ln,w,ext,quiet):
 global flakes
 near=[drive[j].buffer(roadWidths[id(drive[j])]*.5+.91,quad_segs=4) for j in treeidx.query(ln.buffer(16)) if drive[j] is not ln]
 mask=reserved.union(unary_union(near))
 if name=='凤华路':mask=unary_union(near)
 for side in (-1,1):
  if not ext:
   kerb=ln.offset_curve(side*(w*.5+.13),quad_segs=6)
   for p in parts(kerb.difference(mask).difference(walkCuts.buffer(.56)).difference(entryCuts).difference(walls.buffer(.27)).difference(tarmac)):
    if p.length<5.2:continue
    curbPieces.append(pathBuffer(p,.24))
  if (name or ext) and not quiet and ln.length>17:
   edge=ln.offset_curve(side*(w*.5-.38),quad_segs=6)
   strokes(edge.intersection(inner).difference(mask),.158,.117,'dddcd3','edge')
 if (name or ext) and not quiet and ln.length>30:
  if name=='凤华路':
   # Both halves carry one-way traffic. Crosswalks interrupt the separator only.
   strokes(ln.intersection(inner).difference(mask).difference(reserved),.159,.15,'ebe9df','dash')
  else:strokes(ln.intersection(inner).difference(mask),.159,.139,'dfbf72' if not ext else 'e4e0d2','dash')
def finishPaint():
 import collections
 stats=collections.Counter()
 pools={}
 for kind,length,shape,z,color in paint:
  stats[kind]+=1
  pools.setdefault((z,color),[]).append(shape)
 for (z,color),parts0 in pools.items():layer(unary_union(parts0),z,color,27)
 for cur in polyPieces(unary_union(curbPieces)):
  if cur.area<1.15 or any(terrain(a,b)>.04 for a,b in cur.exterior.coords):continue
  cover(cur,.069,.128,'cac8bc',15)
 stats['edge_min']=round(min(a[1] for a in paint if a[0]=='edge'),2)
 stats['dash_min']=round(min(a[1] for a in paint if a[0]=='dash'),2)
 stats['filtered']=flakes
 stats['outside']=round(sum(a[2].difference(tarmac).area for a in paint),4)
 stats['thresholds']=round(walkPaving.intersection(walls).area,4)
 stats['road_overlap']=round(tarmac.intersection(walkPaving).area,4)
 stats['road_wall']=round(tarmac.intersection(walls).area,4)
 print('Paint',stats)
 Path('paintcheck.json').write_text(json.dumps(stats),'utf8')

