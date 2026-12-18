# Infill ball-stop meshes along exposed court boundaries. Keep through routes clear.
def court_edges():
 from shapely.ops import linemerge
 group('运动场边界 · 立柱与防护网')
 shapes=[sv.polyfix(q) for k,(tag,q,_) in enumerate(sv.L) if k in (113,121,396,436)]
 shapes.append(Polygon([(-10.1,558.5),(62.4,558.5),(62.4,696.8),(-11.9,696.8)]))
 clear=unary_union([LineString(c).buffer(w*.5+.49) for c,w in lanes]+[walls.buffer(.35)])
 new=[]
 for court in shapes:
  ring=LineString(court.exterior.coords).simplify(.6)
  for a,b in zip(ring.coords,list(ring.coords)[1:]):
   edge=LineString([a,b]);L=edge.length
   if L<2.65:continue
   path=edge.difference(clear)
   # Independent opening on every long side
   if L>14:path=path.difference(edge.interpolate(.5,normalized=True).buffer(1.87))
   for line in getattr(path,'geoms',[path]):
    if line.length<1.8:continue
    p,q=np.array(line.coords)[[0,-1]]
    n=ceil(line.length/3.42)
    steps=np.linspace(p,q,n+1)
    new.append([p.tolist(),q.tolist()])
    for j,(x,y) in enumerate(steps):
     box(x,y,.04,.116,.116,3.65,'285451',27)
     box(x,y,.07,.25,.25,.32,'9d9e96',15)
     box(x,y,3.69,.15,.15,.046,'a6b9af',27)
     if not j:continue
     u,v=steps[j-1],steps[j]
     for h in (.26,1.92,3.6):rib(u,v,h,.061,.059,'35625d',27)
     for h in np.arange(.46,3.58,.203):
      face([(*u,h),(*v,h),(*v,h+.014),(*u,h+.014)],'537876',27)
     for r in np.linspace(0,1,18)[1:-1]:
      x1=u*(1-r)+v*r; x2=x1+(v-u)*.0044
      face([(*x1,.28),(*x2,.28),(*x2,3.61),(*x1,3.61)],'3c716a',27)
 fence.extend(new)
 Path('court_edges.json').write_text(json.dumps(new),'utf8')
 print('Additional ball fence',len(new),sum(LineString(s).length for s in new))
court_edges()

