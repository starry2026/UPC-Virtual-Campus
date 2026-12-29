"""Create a detachable district layer for world.npz, WebGL and Blender.
Positions are in the game coordinate system. Polygon vertices come from the
filtered dataset. Styles, bays and details are synthetic, not tenant records.
"""
from math import *
from pathlib import Path
from collections import defaultdict,Counter
from shapely.geometry import Polygon,LineString,Point,box
from shapely.geometry.polygon import orient
from shapely import constrained_delaunay_triangles,contains_xy
from shapely.ops import unary_union
import numpy as np,json
from relief import terrain
from district_source import old_footprints,root
TYPES=['tower','office','slab','civic','hall','shop','lane']
def color(s):
 return tuple(int(s[i:i+2],16)/255. for i in (0,2,4))if isinstance(s,str)else s
def pairwise(q):
 return zip(q,q[1:]+[q[0]])
class Mesh:
 def __init__(self):
  self.v=[];self.f=[];self.units=[];self.pieces=Counter();self.labels=[]
 def mark(self,name,start,first):
  if len(self.v)==start:return
  self.units.append([name,start,len(self.v)-start,first,len(self.f)-first])
 def face(self,pts,n,c,m):
  j=len(self.v);clr=color(c)
  for q in pts:self.v.append((*q,*n,*clr,m))
  self.f.append((j,j+1,j+2))
  if len(pts)>3:self.f.append((j,j+2,j+3))
 def roof(self,poly,z,c,m):
  if poly.is_empty:return
  for t in constrained_delaunay_triangles(poly).geoms:
   if t.area<.004:continue
   q=list(orient(t,1.).exterior.coords)[:3]
   self.face([(u,v,z)for u,v in q],(0,0,1),c,m)
 def wall(self,x,y,u,v,z,Z,c,m=15):
  w=hypot(u-x,v-y)
  if w<.008:return
  self.face([(x,y,z),(u,v,z),(u,v,Z),(x,y,Z)],((v-y)/w,(x-u)/w,0.),c,m)
 def volume(self,p,l,h,c,m=15,roof=None):
  pts=list(orient(p,1.).exterior.coords)[:-1]
  for (x,y),(u,v) in pairwise(pts):self.wall(x,y,u,v,l,h,c,m)
  self.roof(p,h,roof or c,m)
 def box(self,x,y,z,w,d,h,angle,c,m=15,top=None):
  C,S=cos(angle),sin(angle)
  pts=[(x+.5*(u*C-v*S),y+.5*(u*S+v*C))for u,v in ((-w,-d),(w,-d),(w,d),(-w,d))]
  for (u,v),(a,b) in pairwise(pts):self.wall(u,v,a,b,z,z+h,c,m)
  self.face([(u,v,z+h)for u,v in pts],(0,0,1),top or c,m)
  if z>.45:self.face([(u,v,z)for u,v in pts[::-1]],(0,0,-1),c,m)
 def block(self,b,poly):
  typ=b['style'];code=TYPES.index(typ)+40
  pts=list(poly.exterior.coords)[:-1]
  xc,yc=poly.centroid.coords[0]
  ref=int(b['id']);rng=np.random.default_rng(ref*107+55)
  C=['d6c7a7','becac6','d6cbb4','bfaf9e','e2d9c5','c3cacf','b19e8e','d1d1c3'][ref%8]
  rail=['4c5d69','635d59','68808a','515956'][ref%4]
  roof=['929a9b','a29d93','8da3a6','a5a99f','85969c'][ref%5]
  high=typ in ('tower','office')
  low=typ in ('lane','shop','hall')
  H=b['h'];floors=max(1,round(H/(3.134 if typ in ('tower','slab','lane')else 3.786 if typ!='hall' else 4.51)))
  div=H/floors
  Z=terrain(xc,yc);z0=Z-.15 if not Z else Z-3.35;zt=Z+H
  front_id=None;best=0
  accent=ref%7
  # Plinth, cornice and roof line use the mapped footprint, including returns.
  curb=poly.buffer(.386 if high else .211,join_style=2)
  if curb.geom_type=='Polygon':
   self.volume(curb,z0,Z+.491,rail,15,'b7b5a5')
   self.volume(curb,zt-.28,zt+.197,C,15,roof)
  else:self.roof(poly,zt,roof,15)
  for i,((x,y),(u,v)) in enumerate(pairwise(pts)):
   w=hypot(u-x,v-y)
   if w<.05:continue
   c=(u-x)/w;s=(v-y)/w;nx,ny=s,-c;ang=atan2(s,c)
   # Bay and floor coordinates are packed for identical desktop / WebGL detail.
   n=max(1,round(w/(2.56 if typ=='office'else 3.36 if high else 3.925 if typ=='hall' else 3.12)))
   if w<2.05:self.wall(x,y,u,v,z0,zt,C);continue
   at=len(self.v)
   for X,Y,h,tx,ty in ((x,y,Z,0,0),(u,v,Z,n,0),(u,v,zt,n,floors),(x,y,zt,0,floors)):
    self.v.append((X,Y,h,nx,ny,0.,tx/128.,ty/64.,((ref+i*7)%251)/255.,code))
   self.f.extend([(at,at+1,at+2),(at,at+2,at+3)])
   self.pieces['bays']+=n*floors
   def prop(t,k,z,width,deep,height,col,mat=15,top=None):
    self.box(x+c*t+nx*k,y+s*t+ny*k,Z+z,width,deep,height,ang,col,mat,top)
   if w>9:
    prop(w*.5,.081,H+.197,w+.075,.153,.417 if high else .23,C)
    if high:
     for a in (.267,w-.267):
      prop(a,.141,.452,.488,.402,H-.161,C)
     if typ=='office':
      for a in np.arange(w/n,w-.3,(w/n)*(3 if w>50 else 2)):
       prop(a,.196,.524,.216,.467,H+.439,'bdc6bd',27)
      for j in range(3,floors,4):
       prop(w*.5,.126,j*div-.12,w+.102,.292,.222,rail)
     elif w>18.33:
      for t in range(2,n-1,4):
       u0=(t+.5)*w/n
       prop(u0,.276,.007,.891,.61,H+.563,C)
       if t+2>n:continue
       u0+=w/n*1.316
       prop(u0,.434,.369,3.217,.914,H+.08,rail,3)
       for h in range(1,floors):
        prop(u0,.966,h*div-.277,3.412,.241,.638,'d1c5ad')
      self.pieces['balconyWalls']+=1
    elif not low and w>=15.:
     for t in range(1,n,3):
      prop(w*t/n,.147,.452,.507,.363,H-.178,C)
     if n>=6:
      for h in range(1,floors):prop(.5*w,.079,h*div-.068,w+.089,.236,.145,C)
    elif typ=='hall' and w>14.:
     prop(.5*w,.225,H-1.197,w,.52,.663,('426b77','91674a','8f5945','637785')[ref%4])
   # Distinct commercial, apartment and office entrances.
   toward=(283-xc)*nx+(655-yc)*ny
   score=w*(1.29 if toward>0 else .68)
   if score>best:best=score;front_id=(i,x,y,c,s,nx,ny,w,ang)
  if front_id and front_id[7]>6.2:
   i,x,y,c,s,nx,ny,w,ang=front_id
   shops=(typ in ('shop','hall','lane')and w>10.51 and 724<yc<1060 and -417<xc<858)
   shops=shops or (w>30 and typ=='office' and 768<yc<920)
   cnt=max(1,int(w/7.445)) if shops else 1
   if shops:self.pieces['storefronts']+=cnt
   for j in range(cnt):
    v0=(j+.5)*w/cnt;W=min(w/cnt-.133,12.25 if shops else 5.141)
    def entry(local,z,k,width,d,h,col,mat=15):
     t=v0+local;self.box(x+c*t+nx*k,y+s*t+ny*k,Z+z,width,d,h,ang,col,mat)
    entry(0,.022,.474,W,1.504,.208,'b0a89a')
    entry(0,.23,.181,W-.088,.307,2.498,'37505d',3)
    for a in (-1,1):
     for t in (.875,W/2-.056):entry(a*t,.203,.373,.117,.192,2.55,'c3c3be',27)
    entry(0,.25,.389,.077,.102,2.442,'d1d0bf',27)
    if shops:
     col=['6f3d2c','345764','325e56','9b4733','b37936','576374','2d3a41'][(ref+j*3)%7]
     entry(0,2.673,.262,W,.486,.774,col)
     entry(0,2.61,.744,W,1.648,.121,col)
     entry(0,2.554,1.54,W,.121,.156,'ebd6ab')
     self.labels.append([round(x+c*v0+nx*.513,4),round(y+s*v0+ny*.513,4),round(Z+3.064,3),round(ang,6),round(W,3),ref+j])
    else:
     entry(0,2.593,.682,W+.292,1.79,.21,'bad1d5' if high else 'bd9970',27)
     if high:
      for a in (-1,1):entry(a*(W*.5-.182),.177,1.375,.138,.171,2.426,rail)
   self.pieces['entrances']+=cnt
  # Rooftop ventilation, tanks, lift enclosures and sawtooth shed roofs.
  rect=poly.minimum_rotated_rectangle
  R=list(rect.exterior.coords)
  (l,t),(u,v)=max(zip(R,R[1:]),key=lambda z:dist(*z))
  angle=atan2(v-t,u-l);ww=hypot(u-l,v-t);dd=rect.area/ww
  cc,ss=cos(angle),sin(angle)
  if typ in ('shop','lane') and poly.area/rect.area>.872 and ref%3:
   extra=min(2.383,.124*dd)
   coat=('954d42','5d7889','6b7d83','8d5545','658793')[ref%5]
   X,Y=rect.centroid.coords[0]
   def p(u,v,z):return (X+cc*u-ss*v,Y+ss*u+cc*v,zt+z)
   for a in (-1,1):
    p0=[p(-ww/2-.36,a*(dd/2+.38),.242),p(ww/2+.36,a*(dd/2+.38),.242),p(ww/2-1.104,0,extra+.31),p(-ww/2+1.104,0,extra+.31)]
    h=atan2(extra,.5*dd)
    self.face(p0 if a<0 else p0[::-1],(-ss*a*sin(h),cc*a*sin(h),cos(h)),coat,15)
    self.face([p(a*(ww/2+.36),-a*(dd/2+.38),.242),p(a*(ww/2+.36),a*(dd/2+.38),.242),p(a*(ww/2-1.104),0,extra+.31)],(a*cc*.67,a*ss*.67,.746),coat,15)
   self.pieces['pitchedRoofs']+=1
  else:
   X,Y=poly.representative_point().coords[0]
   scale=max(.12,min(1.,poly.boundary.distance(Point(X,Y))/5.73))
   self.box(X,Y,zt+.151,7.5*scale,4.13*scale,2.67 if high else 1.45,angle,C,15,rail)
   for m in range(min(7,1+int(poly.area/427))):
    d=(m+1)*3.721*(-1 if m%2 else 1)
    x,y=X+d*cc,Y+d*ss
    if not poly.contains(Point(x,y)) or poly.boundary.distance(Point(x,y))<1.965:continue
    self.box(x,y,zt+.192,3.185,1.948,1.54 if high else .878,angle,'d1d4ce',27,'949da1')
    for sign in(-1,1):
     self.box(x+.743*cc*sign,y+.743*ss*sign,zt+(1.73 if high else 1.061),1.012,.943,.062,angle,'546470',27)
    self.pieces['equipment']+=1

def build():
 root.mkdir(parents=True,exist_ok=True)
 records=json.loads((root/'neighborhood.json').read_text('utf8'))['buildings']
 world,old,roads,campus,water=old_footprints()
 m=Mesh();batches=[];areas=defaultdict(list);polys=[]
 for i,b in enumerate(records):
  p=orient(Polygon(b['outline']).buffer(0),1)
  x,y=p.centroid.coords[0]
  areas[(floor(x/260),floor(y/260))].append((i,p));polys.append(p)
 def endbatch(u,f):
  pts=np.array(m.v[u:],dtype='f4')[:,:3];a=pts.min(axis=0);b=pts.max(axis=0)
  batches.append([3*f,3*(len(m.f)-f),*((a+b)/2),*((b-a)/2+.531)])
 for region,outlines in sorted(areas.items()):
  u,f=len(m.v),len(m.f)
  for idx,p in outlines:
   start=len(m.v);first=len(m.f)
   b=records[idx];m.block(b,p)
   m.mark(b['side']+' / '+b['id'],start,first)
  endbatch(u,f)
 # Aprons are clipped to the road reservations. Small streets and alleys
 # are derived from the mapped street network, not run through the campus.
 import survey as sv
 keep=unary_union(polys)
 exclude=unary_union([old,roads,campus.buffer(1.),water,keep.buffer(.96)])
 clip=box(-1399.,-164.,1457.,1399.)
 u,f=len(m.v),len(m.f)
 secondary=[]
 for entry in sv.d['geometry']['elements']:
  t=entry.get('tags',{});hw=t.get('highway')
  if hw not in ('residential','tertiary','unclassified','service','secondary','tertiary_link'):continue
  line=LineString(sv.pt(sv.xy(entry)))
  if line.length<12 or campus.contains(line) or line.bounds[3]<0:continue
  if t.get('name')in('江山南路','珠江路','长江西路','太行山路','金沙江路'):continue
  radius=2.41 if hw=='service' else 3.31 if hw=='residential' else 4.231
  road=line.buffer(radius).intersection(clip).difference(exclude)
  if not road.is_empty and road.area>28:
   m.roof(road.simplify(.35),.149,'636769',0);m.pieces['roads']+=1;secondary.append(road)
 from district_ground import streets
 paved=streets(m,polys,records,world,old,roads,campus,water,keep,unary_union(secondary))
 m.mark('街区 / 人行道与支路',u,f);endbatch(u,f)
 base=np.load('data/world.npz')
 tr=base['trees'];treeKeep=~contains_xy(unary_union([keep.buffer(1.15),box(-232,729,-201,745),paved.buffer(.213),Polygon([(292,745),(377,732),(374,705),(289,718)])]),tr[:,0],tr[:,1])
 vertices=np.asarray(m.v,'<f4');faces=np.asarray(m.f,'<i4')
 assert vertices.shape[1]==10 and faces.max()<len(vertices) and np.all(np.isfinite(vertices))
 np.savez_compressed(root/'district.npz',vertices=vertices,indices=faces,batches=np.asarray(batches),keep=treeKeep)
 stats=dict(n=len(polys),verts=len(vertices),triangles=len(faces),hiddenTrees=int(np.sum(~treeKeep)),details={**m.pieces})
 (root/'geometry.json').write_text(json.dumps(dict(stats=stats,blocks=m.units,signs=m.labels),ensure_ascii=False,separators=(',',':')),'utf8')
 print(stats)
if __name__=='__main__':build()

