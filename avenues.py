# Follow the two existing carriageways, joining survey fragments before offsetting.
from shapely.ops import linemerge
avenues={}
def registerRoute(label,path,width):
 start=len(roads)
 addway(label,path,width,True)
 for n,g,w,e in roads[start:]:avenues[id(g)]=(label,g,w)
def roundedBends(points):
 a=np.asarray(points,float)
 r=[a[0]]
 for p,q,t in zip(a,a[1:],a[2:]):
  d=q-p;v=t-q
  L=np.linalg.norm(d);H=np.linalg.norm(v)
  if L*H<.001:continue
  cut=min(21,.38*L,.38*H)
  for f in np.linspace(0,1,6):
   r.append(q+cut*(f*f*v/H-(1-f)**2*d/L))
 return list(LineString(r+[a[-1]]).simplify(.022).coords)
for g in linemerge([LineString(q) for n,q in outside if n=='江山南路']).geoms:
 pts=list(g.coords)
 if pts[0][1]>pts[-1][1]:pts.reverse()
 inbound=pts[0][0]>-610
 if inbound:pts=[(-610,-252)]+pts+[(-516,784),(-509,808),(-498,819)]
 else:pts=[(-629,-251)]+pts+[(-534,787),(-526,824)]
 pts=roundedBends(pts)
 registerRoute('江山南路',pts if inbound else pts[::-1],12.6)
# A single undivided corridor outside the east entrance, with a double centre line.
for n,q in outside:
 if n=='珠江路' and q[:,0].mean()>0:
  axis=[(x+max(0,min(1,(y+240)/65,(-60-y)/65))*1.18,y) for x,y in reversed(q)]
  registerRoute(n,roundedBends(axis),23.6)
 if n=='太行山路':
  halves=[list(g.coords) for g in LineString(q).intersection(rect(-1240,-255,1180,1340)).geoms]
  assert len(halves)==2
  # Keep both directional lanes at least 14.6 m apart through the tight bends.
  east,west=sorted([np.array(sorted(h,key=lambda p:p[1])) for h in halves],key=lambda h:-np.mean(h[:,0]))
  levels=sorted(set(east[:,1])|set(west[:,1]))
  X=np.interp(levels,east[:,1],east[:,0]);Y=np.interp(levels,west[:,1],west[:,0])
  middle=(X+Y)*.5;delta=np.maximum(7.5,(X-Y)*.5)
  for side in (1,-1):
   path=roundedBends(list(zip(middle+side*delta,levels)))
   registerRoute(n,path if side==1 else path[::-1],12.6)
assert len(avenues)==5,[(n,l.bounds)for n,l,w in avenues.values()]
wideSurface=unary_union([g.buffer(w*.5,cap_style='flat') for n,g,w in avenues.values()])
# Turn the two service-way survey segments beside the library into a single continuous bend.
libraryEdges=[]
for n,g,w,e in roads:
 if not e and w==5.4 and 44<g.bounds[0]<56 and 289<g.bounds[1]<333 and g.bounds[2]<56:libraryEdges.append(g)
assert len(libraryEdges)==2
for g in libraryEdges:roads[:]=[r for r in roads if r[1] is not g]
eastSide=linemerge(libraryEdges)
roadToHall=list(eastSide.coords)
if roadToHall[0][1]>roadToHall[-1][1]:roadToHall.reverse()
eastSide=LineString(roundedBends(roadToHall))
roads.append(('',eastSide,5.4,False))
# The original plaza pad concealed both side roads. Cut the paving after the asphalt is merged.
libraryPad=rect(-77,235,77,407)

