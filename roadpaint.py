# Keep road marking distances along the centre path, including through the bends.
whiteLine='f1efe5'
def roadShape(g,col,kind,z=.168):
 if g.area>.001 and tarmac.covers(g):paint.append((kind,g.length,g,z,col))
def pointXY(line,s,left=0):
 (x,y),(u,v)=along(line,s)
 return x-v*left,y+u*left
def patch(line,s,shift,points,tag='arrow',color=whiteLine):
 x,y=pointXY(line,s,shift);_,(u,v)=along(line,s)
 roadShape(Polygon([(x+dx*u-dy*v,y+dx*v+dy*u)for dx,dy in points]),color,tag,.176)
def bar(line,s,offset,length,width,tag):
 a=length/2;d=width/2
 patch(line,s,offset,[(-a,-d),(a,-d),(a,d),(-a,d)],tag)
def bendArrow(line,s,offset,sign,side):
 # Deflect the arrow tip into the cross street at T junctions.
 points=[(-2.95,-.135),(.34,-.135),(1.09,.56),(1.36,.22),(1.63,1.38),(.38,1.12),(.81,.82),(.22,.135),(-2.95,.135)]
 patch(line,s,offset,[(x*sign,y*sign*side)for x,y in points])
def directional(line,s,offset,sign):
 patch(line,s,offset,[(x*sign,y) for x,y in [(-2.9,-.12),(.48,-.12),(.13,-.61),(2.85,0),(.13,.61),(.48,.12),(-2.9,.12)]])
def lineStrip(line,left,width,color,tag,mask):
 curve=line.offset_curve(left,quad_segs=6) if left else line
 for frag in parts(curve.difference(mask)):
  if frag.length>5.2:roadShape(pathBuffer(frag,width),color,tag)
def dashedSection(g,a,b,offsets):
 if b-a<7:return
 count=max(1,round((b-a)/9.8));pitch=(b-a)/count
 for k in range(count):
  t=a+pitch*(k+.5)
  seg=substring(g,t-2.25,t+2.25)
  for offset in offsets:roadShape(pathBuffer(seg.offset_curve(offset),.175),whiteLine,'divider')
stats6=[]
for name6,g6,w6 in avenues.values():
 dual=w6>20
 # Intersections are specified by their local northing, with room for the zebra crossing.
 junctions={'江山南路':[(-127,5.6),(149.5,12.8),(797,24)],'珠江路':[(-151.7,6.5),(-3.5,6),(96,7)],'太行山路':[(-21,6.5),(173,6.5),(790,14)]}[name6]
 points6=np.asarray(g6.coords)
 if points6[0,1]>points6[-1,1]:points6=points6[::-1]
 def station(y):
  return g6.project(Point(np.interp(y,points6[:,1],points6[:,0]),y))
 limits=[]
 for cy,rad in junctions:
  if cy==-127:rad=6
  k=station(cy);limits.append((max(0,k-rad),min(g6.length,k+rad)))
 limits.sort()
 # Clip the carriageway at the seafront intersection.
 head=station(-214.7)
 if g6.coords[0][1]<0:limits.insert(0,(0,head))
 else:limits.append((head,g6.length))
 excluded=unary_union([substring(g6,s,t).buffer(20,cap_style='flat')for s,t in limits if t-s>.05])
 for side in [-1,1]:
  lineStrip(g6,side*(w6*.5-.36),.17,whiteLine if dual or side<0 else 'efc260','shoulder',excluded)
  if dual:lineStrip(g6,side*.205,.15,'ffca50','median',excluded)
  if not dual and side>0:
   insideKerb=g6.offset_curve(w6/2+.14).difference(tarmac).difference(excluded)
   for c in parts(insideKerb):
    if c.length>6:curbPieces.append(pathBuffer(c,.23))
  if dual or side<0:
   curb=g6.offset_curve(side*(w6*.5+.16)).difference(excluded).difference(tarmac).difference(walkCuts.buffer(.47))
   for c in parts(curb):
    if c.length>6:curbPieces.append(pathBuffer(c,.24))
   path0=pathBuffer(g6.offset_curve(side*(w6*.5+1.86)),3.24).difference(tarmac).difference(walkPaving).difference(walls)
   if not dual:path0=path0.difference(excluded)
   else:path0=path0.difference(rect(440,-270,530,-215)).difference(rect(456,-157,473,-145))
   layer(path0,.109,'c9bfae',28)
 offsets=[-7.5,-3.9,3.9,7.5] if dual else [-1.9,1.9]
 lanes6=[(d*(2.1+3.6*i),-d) for d in (-1,1) for i in range(3)] if dual else [(-3.8,1),(0,1),(3.8,1)]
 spans=[]
 for a,b in zip([0]+[r for l,r in limits],[l for l,r in limits]+[g6.length]):
  if b-a<22:continue
  atStart=a>1;atEnd=b<g6.length-1
  lead=a+(6 if atStart else 0);tail=b-(6 if atEnd else 0)
  for s0,sgn,active in [(a,-1,atStart),(b,1,atEnd)]:
   if not active:continue
   # White bars across the full carriageway at each end of a junction.
   for shift in np.arange(-w6/2+.72,w6/2-.36,.94):
    if not dual or abs(shift)>.45:bar(g6,s0-sgn*2.04,shift,3.44,.44,'zebra')
   if dual or sgn==1:
    bar(g6,s0-sgn*5.4,(-sgn*5.88 if dual else 0),.39,10.98 if dual else 11.86,'stop')
  q0=lead+(14 if dual and atStart else 0);q1=tail-(14 if atEnd else 0)
  if q1-q0<6:q0=lead;q1=tail
  for off in offsets:
   sa=q0 if dual and off>0 else lead
   sb=q1 if off<0 or not dual else tail
   if sa-lead>1:roadShape(pathBuffer(substring(g6,lead,sa).offset_curve(off),.165),whiteLine,'solid')
   if tail-sb>1:roadShape(pathBuffer(substring(g6,sb,tail).offset_curve(off),.165),whiteLine,'solid')
   dashedSection(g6,sa,sb,[off])
  for shift,sgn in lanes6:
   if tail-lead>19 and (sgn>0 and atEnd or sgn<0 and atStart):
    arrowAt=tail-8 if sgn>0 else lead+8
    arrowY=pointXY(g6,arrowAt)[1]
    if dual and arrowY>68 and sgn>0:bendArrow(g6,arrowAt,shift,sgn,1 if shift>-4 else -1)
    elif name6=='江山南路' and arrowY>740 and g6.coords[0][1]<0:bendArrow(g6,arrowAt,shift,sgn,-1)
    elif dual and ((sgn==1 and -179<arrowY<-161 and shift>-4) or (sgn==-1 and -143<arrowY<-120 and shift>8)):bendArrow(g6,arrowAt,shift,sgn,sgn)
    else:directional(g6,arrowAt,shift,sgn)
   if tail-lead>125:
    for spot in np.linspace(lead+48,tail-48,1+int((tail-lead)/149)):directional(g6,spot,shift,sgn)
  spans.append((round(a,2),round(b,2)))
 stats6.append([name6,w6,len(lanes6),round(g6.length,2),spans])
# Frame the east service road and west library link. The central plaza is pedestrian paving.
for l0 in [eastSide]+[g for n,g,w,e in roads if w==5.4 and -77<g.bounds[0]<-75 and 289<g.bounds[1]<291]:
 for offset in [-2.43,2.43]:
  lineStrip(l0,offset,.115,'e6dfcf','service_edge',unary_union([Point(p).buffer(4.2) for p in [l0.coords[0],l0.coords[-1]]]))
for n,g,w,e in roads:
 if n=='凤华路':
  for y0 in [221,309,369,429]:
   pos=g.project(Point(g.centroid.x,y0))
   for shift in (-1.89,1.89):directional(g,pos,shift,1)
# The ends of the pedestrian strip transition to narrow service lanes.
for stem in (-1,1):
 for dx0 in np.arange(.25,2.94,.45):
  pad(stem*(46+dx0),290.18,.208,4.74,'d8d0b7',.169,28)
# Align railings to the actual curved bridge deck, behind the footway.
for n6,g6,w6 in avenues.values():
 if n6!='江山南路':continue
 for side,offset in [(1,6.67),(-1,-9.63)]:
  path=g6.offset_curve(offset).intersection(rect(-616,208,-515,380))
  for l6 in parts(path):
   N=ceil(l6.length/3.9)
   samples=[tuple(l6.interpolate(i/N,normalized=True).coords[0])for i in range(N+1)]
   for a6,b6 in zip(samples,samples[1:]):
    rib(a6,b6,.05,.27,.27,'b7b2a7',27)
    for h6 in [.59,.89,1.15]:rib(a6,b6,h6,.082,.076,'858f92',27)
   for x6,y6 in samples:
    box(x6,y6,.13,.152,.152,1.13,'859299',27)
    box(x6,y6,1.16,.196,.196,.119,'e6decc',27)
# Finish the north-west turn and the opposite pavement at the Zhujiang T.
for stripeNo in range(9):
 y6=787.64+stripeNo*.91
 roadShape(rect(-486.4,y6-.212,-483.1,y6+.212),whiteLine,'zebra',.181)
pavementT=pathBuffer(LineString([(473,106.74),(484,106.05),(498,101.98),(508,101.67)]),3.14)
layer(pavementT.difference(tarmac).difference(walkPaving),.112,'c9bfae',28)
plazaOverlap=clearPlaza.intersection(tarmac).area
assert plazaOverlap<.0001
Path('avenuecheck.json').write_text(json.dumps(dict(routes=stats6,plazaOverlap=plazaOverlap),ensure_ascii=False),'utf8')

