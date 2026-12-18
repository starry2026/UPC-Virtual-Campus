import survey as sv
from shapely.geometry import Polygon,Point,LineString,box as rect
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely import affinity,prepare,contains_xy
import mapbox_earcut as ear,json,re
from relief import terrain
random.seed(5275)
atlas=Image.new('RGB',(4096,8192),'#183c4b')
at=ImageDraw.Draw(atlas)
badges=[]
exec(compile(Path('reliefletters.py').read_text('utf-8-sig'),'reliefletters.py','exec'))

solids=[];areas=[];lanes=[];stairs3=[]
def sign(txt,center,axis,width,height,z):
 idx=len(badges);badges.append(txt)
 x=idx%4*1024;y=idx//4*176
 blue=txt.endswith(('号','公寓','路','大道'))
 at.rectangle((x,y,x+1023,y+175),fill=('#215266' if blue else '#eee8dd'))
 sz=min(133,int(949/len(txt)))
 font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',sz)
 at.text((x+512,y+84),txt,font=font,fill=('#ffffff' if blue else '#1c4257'),anchor='mm')
 cx,cy=center;dx,dy=axis
 points=[(cx+dx*u,cy+dy*u,z+h) for u,h in [(-width/2,height),(width/2,height),(width/2,0),(-width/2,0)]]
 photo(points,[((x+i)/4096,(y+j)/8192) for i,j in [(4,3),(1019,3),(1019,172),(4,172)]],37)
def outline(b):
 return np.array(orient(b,sign=1).exterior.coords)[:-1,:2].copy()
def roofpoly(b,z,color,ma=14):
 v=outline(b)
 ids=ear.triangulate_float64(v,np.array([len(v)],'uint32'))
 for tri in ids.reshape(-1,3):
  face([(i,j,z) for i,j in v[tri]],color,ma)
def curtain(b,z,h,color,m=0):
 v=outline(b)
 for u,w in zip(v,np.roll(v,-1,axis=0)):
  face([(*u,z),(*w,z),(*w,z+h),(*u,z+h)],color,m)
def cover(b,z,h,col,m=0):
 curtain(b,z,h,col,m);roofpoly(b,z+h,col,m)
def roundrect(x,y,w,h,r):
 return rect(x-w/2+r,y-h/2+r,x+w/2-r,y+h/2-r).buffer(r,quad_segs=12)
def solid(b):solids.append(b)
exec(compile(Path('doorplan.py').read_text('utf-8-sig'),'doorplan.py','exec'))
exec(compile(Path('residences.py').read_text('utf-8-sig'),'residences.py','exec'))
endDoors={}
exec(compile(Path('thresholds.py').read_text('utf-8-sig'),'thresholds.py','exec'))
def make_floor(b,z,fl,dz,base,style,txt,idx=-1):
 b=orient(b,1);solid(b)
 h=fl*dz
 curtain(b,z-.06,h+.06,base,15)
 roofpoly(b,z+h,'808787')
 court=style=='dorm'
 for j in range(fl):
  if j>0 and not court:curtain(b.buffer(.15,join_style='mitre'),z+j*dz-.14,.215,'c8c7bc')
 border=b.buffer(.2,join_style='mitre')
 cover(border,z+h,.57,'d9d9ce',15)
 roofpoly(b.buffer(-.44,join_style='mitre') if b.buffer(-.44,join_style='mitre').geom_type=='Polygon' else b,z+h+.584,'858a87')
 # Place low roof vents only inside the usable roof polygon.
 if idx>=0 and b.area>600:
  room=b.buffer(-4.8)
  if not room.is_empty:
   rx,ry=room.representative_point().coords[0]
   for ax in (-4.4,0,4.4):
    if not room.contains(Point(rx+ax,ry)):continue
    top=z+h+.584
    box(rx+ax,ry,top,2.68,1.46,.18,'707b7d',15)
    box(rx+ax,ry,top+.18,2.33,1.2,.73,'b4bab6',27)
    for vx in (-.53,.53):
     cyl(rx+ax+vx,ry,top+.91,.445,.061,'414e50',27,16)
     for vj in range(-2,3):box(rx+ax+vx,ry+vj*.122,top+.975,.74,.036,.026,'959f9f',27)
 v=outline(b)
 candidates=[]
 picks=chooseDoor(b,v,idx,txt)
 for edgeIndex,(u,w) in enumerate(zip(v,np.roll(v,-1,axis=0))):
  X,Y=w-u;length=hypot(X,Y)
  if length<.61:continue
  dx,dy=X/length,Y/length;theta=atan2(dy,dx)
  def pt(t,s):return (u[0]+dx*t+dy*s,u[1]+dy*t-dx*s)
  def B(t,s,zz,W,D,H,c,m=0):box(*pt(t,s),z+zz,W,D,H,c,m,theta)
  def Q(t,s,zz,W,H,c,m=0):
   a,d=pt(t-W*.5,s),pt(t+W*.5,s)
   face([(*a,z+zz),(*d,z+zz),(*d,z+zz+H),(*a,z+zz+H)],c,m)
  if length<3.8:continue
  facade=length>15 and (not court or abs(dx)>.64 or length>32)
  n=max(1,int(length/(3.65 if court else 3.28)))
  step=length/n
  color=pick(['39566a','426071','4c6974'])
  mid=length*.5
  isEntry=edgeIndex in picks
  doorway=picks.get(edgeIndex,mid)
  if isEntry:candidates.append((length*(1 if abs(dx)>.62 else .75),u,w))
  if court:
   residenceWall(idx,length,n,dx,dy,fl,dz,base,doorway if isEntry else None,B,Q,pt)
  else:
   if idx==11 and length>22:
    for f in (.016,.984,.50):
     if isEntry and abs(length*f-doorway)<3:continue
     B(length*f,.44,0,1.55,1.15,h+.76,'edece5',15)
    B(mid,.22,h-1,length,.97,1.65,'e6e4da',15)
   for j in range(fl):
    zz=j*dz
    if facade and not court and (idx!=11 or j<2 or j==fl-1):
     B(mid,.19,zz+dz-.34,length,.53,.38,'e6e3da' if style!='lab' else 'bcbfbc',15)
    for i in range(n):
     t=(i+.5)*step
     if j==0 and isEntry and abs(t-doorway)<2.95:continue
     wi=step*(.59 if idx==11 else .79 if facade else .43)
     wh=dz*(.63 if facade else .49)
     sill=zz+.24*dz
     Q(t,.037,sill-.09,wi+.18,wh+.18,'b6b4a8')
     Q(t,.073,sill,wi,wh,color,3)
     if facade and not court and j>0 and idx in (3,4,8,12,14,15,36,37,39,50):
      B(t,.19,sill+wh+.031,wi+.17,.473,.085,'d6d5ca',15)
      for u1 in (-1,1):
       Q(t+u1*wi*.475,.127,sill,.065,wh,'e2e0d1',27)
      if i%3==1:
       B(t-wi*.31,.188,sill+.072,.063,.187,wh-.17,'9da8a7',27)
       Q(t-wi*.391,.124,sill+.09,.39,wh*.52,'5c747a',3)
      if idx in (36,37,39,14):
       for jj in range(3):B(t,.285,sill+wh-.18*jj,wi+.08,.367,.039,'a4b2ae',27)
     Q(t,.097,sill+.686*wh,wi,.069,'b8c3bf')
     Q(t+.10*wi,.099,sill,.067,wh,'b9c4c3')
     if facade and court and j>0 and abs(dx)>.55 and dy<.95 and length>23:
      B(t,.58,zz,step,1.22,.15,'dbd8d0')
      Q(t,1.14,zz+.19,step-.17,.8,'658183' if j%3 else '597a7a',3)
      B(t,1.15,zz+.997,step,.13,.09,trim,27)
     elif facade:Q(t,.12,sill-.07,wi+.22,.10,'d8d6ca')
   if facade and length>18:
    # Projecting trims give the window reveals a cast shadow.
    for level in range(1,fl):
     for bay in range(n):
      B((bay+.5)*step,.114,level*dz+.24*dz-.121,step*(.62 if idx==11 else .817),.34,.092,'c5c7c0',15)
    if length>28 and idx!=11:
     for down in [1.32,length-1.32]:
      if isEntry and abs(down-doorway)<4:continue
      B(down,.374,.28,.15,.16,h-.23,'a4a59e',27)
      for zz0 in np.arange(1.48,h-1,dz):B(down,.3,zz0,.21,.38,.094,'8c908e',27)
   if facade:
    for i in range(0,n+1,2 if court else (5 if idx==11 else 3)):
     if isEntry and abs(i*step-doorway)<2.7:continue
     B(i*step,.28,0,.53,.77,h+.29,('e9e5db' if i%4==0 else 'c26747') if court else 'e6e4dc',15)
    if court:
     B(mid,.44,h-.39,length+.21,1.39,.38,'b9bdb9')
     B(mid,.77,h+.5,length,.15,.41,'407573',3)
  if isEntry and not (288<u[0]<290 and 288<w[0]<290 and 14<mid+6<31):
   mid=doorway
   entryDetail(idx,txt,pt(mid,0),theta,z)
   if h>9 and length>27:
    B(mid,.32,3.34,3.3,.76,h-3.33,'374e53' if idx in (41,42,43) else '345669',3)
    for a in [-1,1]:B(mid+a*1.76,.38,3.31,.32,.96,h-2.96,'384649' if idx in (41,42,43) else ivory)
    for j in range(1,fl):B(mid,.77,j*dz,3.61,.2,.19,'344749' if idx in (41,42,43) else trim)
 rp=b.representative_point()
 if b.area>500 and b.contains(rect(rp.x-4,rp.y-3,rp.x+4,rp.y+3)):
  box(rp.x,rp.y,z+h+.56,7.8,5.8,2.46,'dbdad3',15)
  box(rp.x,rp.y,z+h+3,8,6,.23,'797e7c')
  for k in [-2,0,2]:box(rp.x+k,rp.y-3,z+h+1.34,1.44,.19,.66,'4a5557')
for script in ['labfacades.py','labs.py']:
 exec(compile(Path(script).read_text('utf-8-sig'),script,'exec'))
# Gymnasium, adjoining practice hall and the low swimming pavilion
def gym(x,y,R,H,name,minor=False):
 group(name)
 core=Point(x,y).buffer(R,quad_segs=28);solid(core)
 cover(core,.02,H*.22,'acaaa1',15)
 curtain(core.buffer(-1),H*.22,H*.621,'48717e',3)
 roofpoly(core.buffer(-1),H*.837,'627d80')
 for i in range(112):
  a=i*tau/112;c,s=cos(a),sin(a)
  box(x+R*c,y+R*s,H*.21,.85,.47,H*.626,'d9dad6',15,a)
 for j in range(3):curtain(core.buffer(-.6),H*(.43+.171*j),.22,'b8c5c8',27)
 def hub(i,k):
  t=i*tau/128
  shape=.096*cos(3*t-.48) if not minor else .103*cos(2*t+.85)
  r=R*k*(1.2+shape)
  return (x+r*cos(t),y+r*sin(t),H*(1.24-.37*k*k+.093*cos(3*t-.48)*k**3))
 for k in range(15):
  for i in range(128):
   a,b=hub(i,k/15),hub(i+1,k/15);c,d=hub(i,(k+1)/15),hub(i+1,(k+1)/15)
   face([a,c,d,b],'73939e' if k<4 else ['c5cbcd','cbd0d1','c1c7ca'][i%3],27)
   if k==3:
    e,f=(*a[:2],a[2]+.15),(*c[:2],c[2]+.15)
    if i%6==0:tube(e,f,.11,stone,27,5)
    tube(f,(*d[:2],d[2]+.15),.13,trim,27,5)
   if k==14:
    face([c,(*c[:2],c[2]-.71),(*d[:2],d[2]-.71),d],'aaaeb0',27)
    if i%4==0:tube((*hub(i,.77)[:2],H*.56),c,.16,'eff3ed',27,6)
   if i%8==0:tube(a,c,.094,'abb5b6',27,5)
 for k in (4,8,13):
  for i in range(128):tube(hub(i,k/15),hub(i+1,k/15),.104,trim,27,5)
 for i in range(3):
  ang=.16+tau*i/3
  for delta in (-.15,.15):
   outer=hub(round((ang+delta)*128/tau)%128,.992)
   foot=(x+R*1.34*cos(ang),y+R*1.34*sin(ang),.19)
   tube(foot,outer,.51,'9ba7ac',27,8,.31)
 for a in (0,pi/2,pi,1.5*pi):
  dx,dy=cos(a),sin(a);w=R*.83
  box(x+dx*(R+12.3),y+dy*(R+12.3),.015,5.9,w+.22,.095,'bbb4a7',28,a)
  for j in range(18):
   q=R+9.6-.52*j
   box(x+dx*q,y+dy*q,.041,.56,w, .25*(j+1)*(R/44),'bdb6a9',15,a)
  sportsDoor(x,y,R,a,name)
gym(-292.5,642,43,26,'体育馆')
gym(-352,566,21.3,15,'训练馆',True)
group('游泳馆')
pool=sv.blocks[74][1].buffer(2.1).buffer(-1.4)
cover(pool.buffer(1.1),5.9,.77,'ced9df',27)
roofpoly(pool.buffer(1.1),5.89,'b6c4c6',27)
roofpoly(pool.buffer(.86),.159,'c2bdb1',28)
for t,angle in [(10,-.48),(31,-.58),(53,-.76)]:
 a=LineString([(-366,677),(-355,698),(-335,719)]).interpolate(t)
 pod=affinity.rotate(roundrect(a.x,a.y,9.86,11,2.9),degrees(angle))
 Pp,Bp=local(a.x,a.y,angle-pi/2)
 Bp(0,-4.8,.12,4.3,.96,3.55,'2d484e',3)
 glazed(Bp,3.88,5.35,.18,3.27,4)
 canopy(Bp,4.76,6.15,3.64,'455d62')
 if t==31:sign('游泳馆',Pp(0,-6.24),(sin(angle),-cos(angle)),3.4,.77,3.99)
 Bp(0,-6.1,3.85,4.22,.21,1.04,'ece8de',15)
 solid(pod);curtain(pod,.13,5.82,'426679',3)
 for u in np.arange(0,pod.length,1.63):
  p=pod.exterior.interpolate(u);box(p.x,p.y,.12,.17,.19,5.82,trim)
 curtain(pod.buffer(.09),3.85,.18,trim)
 for s1 in [-1,1]:
  for off in (-2.24,2.24):
   cyl(a.x+s1*5.68*cos(angle)-off*sin(angle),a.y+s1*5.68*sin(angle)+off*cos(angle),.11,.167,5.8,trim,27,8)
for i in range(2):
 x=-358+i*9;y=691+i*13
 box(x,y,6.66,7,10,.14,'62828d',3,-.61)
 for t in [-3,-1,1,3]:box(x+t*.57,y+t*.82,6.81,7,.13,.08,trim,27,-.61)
group('体育馆连接平台')
# Recess the raised platform at both flights of stairs. Keep the exposed edges and rails together.
deckCut=unary_union([rect(-362.3,586.4,-341.7,600.25),rect(-331.2,555.9,-318.4,576.1),rect(-311.6,586.4,-273.4,599.4),rect(-349,622.4,-334,661.6)])
deck=sv.blocks[65][1].difference(deckCut)
if deck.geom_type!='Polygon':deck=max(deck.geoms,key=lambda a:a.area)
cover(deck,.07,3.59,'aaa79d',15);cover(deck.buffer(.38),3.66,.16,stone)
solid(deck)
for a,b in zip(deck.exterior.coords,list(deck.exterior.coords)[1:]):
 rib(a,b,3.81,.17,.9,'607d83')
# Red oval and athletics
group('田径场与看台')
cx,cy=-114,609
def oval(r):return LineString([(cx,cy-42),(cx,cy+42)]).buffer(r,quad_segs=40)
roofpoly(oval(46),.144,'af543b',28)
for j in range(9):
 o=oval(35.6+1.218*j)
 curtain(o,.145,.018,'eee7d5')
 for a,b in zip(o.exterior.coords,list(o.exterior.coords)[1:]):rib(a,b,.154,.078,.012,'ecddc5')
roofpoly(oval(35.38),.16,'538e4a',4)
def linepath(path,z,w=.1,c='f0e9d0'):
 for a,b in zip(path,path[1:]):rib(a,b,z,w,.015,c)
def circle(x,y,r,z):
 linepath([(x+r*cos(i*pi/24),y+r*sin(i*pi/24)) for i in range(49)],z)
def pitch(x,y,w,h,football=False):
 z=.187
 for j in range(12):pad(x,y+h*(j-5.5)/12,w,h/12+.01,('509047' if football else '528879') if j%2 else ('56964e' if football else '528879'),.176)
 a=w/2-.99;b=h/2-1
 if not football:pad(x,y,w-1.8,h-1.8,'ad604a',.181)
 linepath([(x-a,y-b),(x+a,y-b),(x+a,y+b),(x-a,y+b),(x-a,y-b)],z,.119)
 linepath([(x-a,y),(x+a,y)],z)
 circle(x,y,min(w*.114,9.15),z)
 for sign0 in (-1,1):
  r=min(a*.63,19)
  yy=y+b*sign0
  dd=min(16,b*.3)
  linepath([(x-r,yy),(x-r,yy-dd*sign0),(x+r,yy-dd*sign0),(x+r,yy)],z)
  if football:
   width=min(7.32,w*.21)
   for a0 in [-1,1]:box(x+a0*width/2,yy,.2,.127,.13,2.49,stone)
   box(x,yy,2.59,width,.17,.127,stone)
  else:
   box(x,yy+.58*sign0,.2,.14,.19,3.43,'31747c')
   box(x,yy-.8*sign0,3,1.85,.12,1.05,'e2e7de')
   box(x,yy-.08*sign0,3.18,.16,1.45,.16,'31747c')
   cyl(x,yy-1.13*sign0,3.12,.269,.071,'d96332',0,12)
pitch(cx,cy,68,106,True)
for j in range(16):
 box(-64+j*.94,609,.15,.98,116,.43*(j+1),'c8c6b9',15)
 for k in range(10):box(-64+j*.94,556.8+k*11.58,.57+j*.43,.56,10.49,.35,'508494' if k%3 else '739eaf')
box(-41,609,.05,16,154,10,'d5d3c7',15)
solid(rect(-49,532,-33,686))
for j in range(28):box(-32.9,536+j*5.38,1,.32,4.35,6.34,glass,3)
for j in range(10):
 Y=554+j*12
 box(-46,Y,10,.34,.34,6,ivory)
 tube((-46,Y,12),(-62,Y,17),.171,stone,27,6)
box(-51,609,16.27,28,124,.73,'d6d9da',27)
exec(compile(Path('sportgrounds.py').read_text('utf-8-sig'),'sportgrounds.py','exec'))
areas.extend([oval(46),rect(-65,530,-26,690)])

# Layered planted ribbons of the east library. Plan interpreted from aerial views.
exec(compile(Path('eastlibrary.py').read_text('utf-8-sig'),'eastlibrary.py','exec'))
# Recessed steps and entrance shade structure at Huicui canteen
exec(compile(Path('canteen.py').read_text('utf-8-sig'),'canteen.py','exec'))
# Individually indexed buildings
omit={9,66,54,55,58,0,2,5,6,7,10,16,38,40,52,53,65,69,72,74}
dorm={1,71,34,35,*range(17,34),41,42,43}
for i,(orig,b,t) in enumerate(sv.blocks):
 if i in omit:continue
 if i==43:b=Polygon([(293,-20.9),(420,-24),(421,-11.2),(440.6,-11.8),(441.4,-47.2),(292,-41)])
 if i==42:b=Polygon([(289.6,35.7),(411.9,31),(412.2,47.5),(427.6,46.9),(428.5,10.6),(289.1,15.7)])
 name=orig or '附房'
 if i in (34,35):name='学生公寓连廊'
 if i in (36,37):name='综合实验楼西区' if i==36 else '综合实验楼东区'
 if i in range(44,48):name='工科实验楼'+orig[-1]+'座'
 if i==39:name='基础实验楼'
 if i==11:name='留培楼'
 if i==8:name='校医院'
 if i==50:name='国际交流及会议中心'
 if i==3:name='荟萃苑餐厅'
 if i==74:continue
 if i==14: name='讲堂群'
 if i==15:name='南堂'
 if i==13:name='攀岩场'
 if i==12:name='学苑餐厅'
 group('%02d · '%(i+1)+name)
 c=b.centroid;z=terrain(c.x,c.y)
 if i==63:z=.015
 if i in (54,55,56,57,58,66,60,61,64,67,68,73,75,13,48,49):
  cover(b,z,3.77,'d8d8cc',15);curtain(b.buffer(.09),z+1.06,1.84,'41616c',3)
  cover(b.buffer(.38),z+3.74,.33,stone)
  serviceDoor(i,b,z);solid(b);continue
 if i==59 or i==70 or i==51:
  cover(b,.04,4.64,'a7afa9',15);curtain(b.buffer(.1),1.2,2,'486674',3);serviceDoor(i,b,.04);solid(b);continue
 floors={1:8,71:8,3:3,4:3,8:4,9:2,11:16,12:2,14:3,15:5,36:5,37:5,39:5,41:9,42:7,43:7,50:12,62:2,63:2}
 fl=floors.get(i,7 if 17<=i<=24 else 6 if i in dorm else 5)
 dz=3.29 if i in dorm else (4.97 if i in [4,9,12] else 3.98)
 col=('dce5eb' if i in (41,42,43) else 'ed7950' if i in (1,71) else 'd96d4c' if i<25 else 'cf6146') if i in dorm else ('e0d6be' if i in (3,9,12) else 'e5e4dd')
 if i in dorm and i not in (34,35):
  name=name.replace('学生公寓','').replace('研究生公寓','研').replace('号楼','号')
 if i==11:dz=3.36;col='465465'
 if i==14: b=b.simplify(.41)
 if i==3:
  b=b.difference(rect(-320,155,-264.74,198)).buffer(0)
  if b.geom_type!='Polygon':b=max(b.geoms,key=lambda p:p.area)
 if i in (34,35):
  curtain(b,3.75,14,'5a7078',3);roofpoly(b,17.75,ivory)
  for u,v in zip(outline(b),np.roll(outline(b),-1,axis=0)):
   if hypot(*(v-u))>20:
    for t in np.arange(.03,1,.064):
     box(*(u+(v-u)*t),3.75,.37,.26,14.2,'e8e5de',15)
  for k in range(5):curtain(b.buffer(.18),3.75+3.41*k,.57,ivory,15)
  continue
 if i==50:b=b.simplify(1)
 if i in (44,45,46,47):
  science(b,i);continue
 if i in (36,37):
  # The mapped ways continue through these footprints. Keep upper-level links.
  cuts={36:[-282,-241],37:[-169],44:[-449],45:[-359],46:[-272]}[i]
  residual=b
  for xx in cuts:
   r=5.85 if i>=44 else 4.6
   passage=rect(xx-r,-140,xx+r,60)
   room=b.intersection(passage)
   for roof0 in getattr(room,'geoms',[room]):
    if roof0.area<5:continue
    l0,y0,l1,y1=roof0.bounds
    if i<44:y0,y1=14,25
    bridge=rect(xx-r-.13,y0,xx+r+.13,y1)
    cover(bridge,5.14,fl*dz-5.14,'365969',3)
    roofpoly(bridge,5.139,'e6e4dc',15)
    for h0 in [5.14,8,12,16,19.83]:curtain(bridge.buffer(.12),h0,.51,'dadcd0',15)
    for u0 in np.arange(xx-r,xx+r,1.83):
     for v0 in (y0,y1):box(u0,v0,5.14,.12,.25,14.8,trim)
   residual=residual.difference(passage)
  for k0,part in enumerate(sorted(residual.geoms,key=lambda p:-p.area)):
   if part.area>40:make_floor(part.simplify(.35),z,fl,dz,col,'lab',name if k0==0 else '',i)
  if i in (36,37):
   for edge0 in (-1,1):
    xx=cuts[0]+edge0*7.86
    box(xx,b.bounds[1]-.26,4.98,3.67,2.2,2.13,'4a5c60')
    sign('A.B' if edge0<0 else 'C.D',(xx,b.bounds[1]-1.38),(1,0),3.42,1.96,5.05)
 else:make_floor(b.simplify(.4),z,fl,dz,col,'dorm' if i in dorm else ('lab' if i in (39,36,37,44,45,46,47) else 'teaching'),name if i!=3 else '',i)
 if i in (62,63):serviceDoor(i,b,z)
 if i in (71,1):endDoors[i]=twinEnd(i,b,fl*dz)
 if i in (44,45,46,47,36,37):
  x,y,X,Y=b.bounds
  for a0 in range(5):
   u=x+8+a0*5.7
   box(u,y+5.2,fl*dz+.62,3.16,3.08,1.32,'c2c9c7',27)
   cyl(u,y+5.2,fl*dz+1.95,1.29,.24,'68747b',27,14)
  for dy0 in [y+.32,Y-.32]:
   xs=b.intersection(LineString([(x-1,dy0),(X+1,dy0)]))
   for part in getattr(xs,'geoms',[xs]):
    if part.length>1:box(part.centroid.x,dy0,fl*dz-.41,part.length,.85,1.02,ivory,15)
 if i in (4,9):
  x,y,X,Y=b.bounds
  if i==4:
   box(x+37.72,y-1.06,9.71,40.59,1.62,4.29,'496375',3)
   box(x+37.72,y-1.93,14.16,43.1,2.18,.93,'e1ddca',15)
   box(x+37.72,y-1.79,7.78,42.1,2.18,2.07,'e6e1d3',15)
   for k in range(15):box(x+18.12+k*2.81,y-1.91,9.81,.119,.18,4.39,trim,27)
   for k in [17,58]:box(x+k,y-1.95,.01,1.43,2.16,14.6,stone,15)
   box(x+33,y-.56,13.94,47,1.43,1.47,stone)
   for r in range(12):box(x+12+3.78*r,y-.38,0,.45,.86,14,ivory)
   sign('玉兰苑餐厅',(x+29.99,y-2.94),(1,0),9.91,1.41,8.12)
   sign('MAGNOLIA DINING HALL',(x+42.47,y-2.94),(1,0),14.92,1.41,8.12)
dormBridges()
exec(compile(Path('tang.py').read_text('utf-8-sig'),'tang.py','exec'))
exec(compile(Path('living.py').read_text('utf-8-sig'),'living.py','exec'))
group('工科楼E座 · 裙房')
podium()
for x,y,w,h in [(265,-155,28,45),(234,-172,68,12),(203,-163,15,19)]:
 make_floor(rect(x-w*.5,y-h*.5,x+w*.5,y+h*.5),0,5,4.31,'e4e3da','lab','')
yifuComplex()
exhibit()
group('讲堂群 · 北入口')
box(285,581.65,.13,18,2.6,7.52,'375264',3)
for x0 in range(277,294,2):box(x0,582.98,.11,.119,.19,7.64,ivory)
box(285,584.01,4.16,20,5.14,.5,stone)
for x0 in (276,280,290,294):box(x0,585.96,.14,.44,.5,4.26,ivory)
box(285,586.52,4.27,10.25,.31,1.69,ivory)
sign('讲堂群',(285,586.7),(-1,0),9.68,1.55,4.32)
solid(rect(276,581,294,583))
def northHallDoors():
 for x in (278,282.5,287.5,292):
  p,B=local(x,583.12,pi)
  glazed(B,3.45,.13,.195,3.58,4)
  B(0,-1.82,.108,3.94,4.12,.08,'b1afa5',28)
  B(0,-.96,.191,2.98,1.31,.022,'5b6665',15)
  for j in [-1,1]:B(j,-1.96,4.118,.46,.21,.05,'ffedc1',27)
northHallDoors()

group('18、19号公寓 · 庭院步道')
pad(-176.95,105,103.48,5.8,'c7b09b',.167,28)
pad(-128.12,105,7.2,16.97,'c7b09b',.164,28)
pad(-214,105,9.8,21.8,'c1b49f',.162,28)
for x in (-210,-196,-182,-168,-154,-140):
 for y in [99.9,110.1]:
  if x not in (-210,-154):box(x,y,.047,9.4,2.15,.41,'59743f',4)
  tree(x,y,7.5)
group('北门广场与校训石')
pad(285,618,116,65,'b9afa1',.091,28)
for x in range(240,337,9):pad(x,618,.19,64,'958d7c',.095)

box(285,625,.16,15.63,5.72,.58,'756d5e',15)
group('北门广场 · 惟真惟实')
for k in range(5):
 z=[.53,.92,2.08,3.27,3.77][k];r=[.85,1,1,.89,.62][k];row=[]
 for j in range(48):
  a=tau*j/48
  x=285+7.27*r*copysign(abs(cos(a))**.685,cos(a))+.14*cos(j*.59+k)
  y=625+1.88*r*copysign(abs(sin(a))**.54,sin(a))
  if 6<=j<=18 and k in (1,2,3):y=626.93
  row.append((x,y,z+sin(4*a+.8)*.1+cos(3*a+.2)*.134))
 if k:
  for j in range(48):face([last[j-1],last[j],row[j],row[j-1]],'b2a28b',15)
 last=row
face(last,'c3b197',15)
cutletter('校训',(285,626.934),(-1,0),1.254,8.01,depth=.083,color='a32720',side='5e2c23')
solid(rect(278,623,292,627))
exec(compile(Path('entrances.py').read_text('utf-8-sig'),'entrances.py','exec'))

exec(compile(Path('eastgate.py').read_text('utf-8-sig'),'eastgate.py','exec'))
group('入口 · 实验楼与生活区')
def entrance(x,y,dx,dy,w,name):
 angle=atan2(dy,dx)
 pt9,B9=local(x,y,angle)
 B9(0,0,.04,w,2.47,5.68,'3e5862',3)
 B9(0,-1.88,4.02,w+2.1,4.79,.39,'e7e3d8',15)
 if name!="玉兰苑餐厅":B9(0,-3.96,4.41,w+.93,.52,1.22,'e2e2dc',15)
 B9(0,-2.27,.03,w+2.34,6.14,.164,'b5ac99',28)
 for u in np.linspace(-w*.5,w*.5,9):B9(u,-1.31,.1,.11,.17,4,'c3cbc8',27)
 for side in [-1,1]:
  B9(side*w*.44,-3.65,.19,.47,.47,3.93,'d2ccc2',15)
  B9(side*w*.44,-3.65,.19,.58,.58,.38,'797973',15)
  B9(side*(w*.5+.87),-4.75,.16,1.23,1.38,.51,'958475',15)
  B9(side*(w*.5+.87),-4.75,.68,1.14,1.2,.7,'52753e',4)
 for j in (-2,-1,0,1,2):
  B9(j*w*.155,-2.83,3.958,.36,.14,.07,'fff1ca',27)
 B9(0,-3.97,4.01,w+2.14,.64,.245,'47646a',27)
 B9(0,-2.47,.196,3.86,1.68,.02,'54605e',15)
 for s in (-1,1):
  B9(s*.91,-1.51,1.14,1.71,.04,.073,'d9c399',27)
  B9(s*.91,-1.51,.23,1.71,.04,.127,'c0c5be',27)
  B9(s*.91,-1.429,.2,1.75,.059,3.13,'29404a',3)
  B9(s*.19,-1.55,1.13,.07,.104,1.12,'d2c6a8',27)
  for t in (-1,1):B9(s*.91+t*.86,-1.47,.2,.072,.083,3.15,'c6c6bb',27)
 B9(0,-1.49,3.35,3.6,.08,.083,'c6c6bb',27)
 if name!="玉兰苑餐厅":sign(name,pt9(0,-4.24),(dx,dy),min(11,w),1.13,4.46)
# Keep portals flush with their own wall. Use approach directions to choose the correct side.
def anchored(idx,x,y,dx,dy,w,title,tx,ty):
 b=sv.blocks[idx][1];vs=outline(b);edges=[]
 for a,c in zip(vs,np.roll(vs,-1,axis=0)):
  L=hypot(*(c-a))
  if L<w+1.5:continue
  u=(c-a)/L
  if u[0]*dx+u[1]*dy<.88:continue
  tt=max(w*.5+.6,min(L-w*.5-.6,np.dot(np.array([x,y])-a,u)))
  pos=a+u*tt
  edges.append((hypot(pos[0]-x,pos[1]-y),pos,u))
 _,pos,u=min(edges,key=lambda a:a[0])
 nx,ny=u[1],-u[0]
 pos=pos+np.array([nx,ny])*.35
 entrance(*pos,*u,w,title)
 chosenDoors.append((title,pos.tolist(),[tx,ty]))
 doorLinks.append((pos,np.array([tx,ty]),4.16))
anchored(8,-429.5,478,0,1,7.26,'校医院',-406,478)
anchored(15,308,421,1,0,10.73,'南堂',308,404)
anchored(12,349,-118,-1,0,9.16,'学苑餐厅',349,-97)
anchored(50,476,496,0,-1,12.36,'国际交流及会议中心',427,496)
anchored(39,134,499,-1,0,9.53,'基础实验楼',133,511)
for idx,yy,label in [(1,77,'19号学生公寓'),(71,132,'18号学生公寓')]:
 pos,u=endDoors[idx]
 entrance(*pos,*u,5.5,label)
 doorLinks.append((pos,np.array([-229,yy]),3.44))
 chosenDoors.append((label,pos.tolist(),[-229,yy]))
for x,y,dx,dy,w,label,tx,ty in [(-190,423.1,1,0,8.3,'玉兰苑餐厅',-190,405)]:
 anchored(4,x,y,dx,dy,w,label,tx,ty)
anchored(71,-179.54,144,-1,0,9.4,'后勤服务大厅',-180.12,161.52)
# D wing and track stand face their nearest open apron.
entrance(98,412.35,1,0,7.76,'基础实验楼 D 区')
entrance(-32.9,609,0,1,6.4,'体测中心')
chosenDoors.extend([('基础实验楼 D 区',[98,412.35],[98,403]),('体测中心',[-32.9,609],[-21,609])])
doorLinks.extend([(np.array(p),np.array(q),3.85)for t,p,q in chosenDoors[-2:]])
json.dump(labApproaches,open('labaccess.json','w',encoding='utf8'),ensure_ascii=False)
json.dump(utilities,open('sideaccess.json','w'))
def buildViews():
 views=[]
 def add(title,x,y,a,b,h=2.6,angle=5):
  yaw=degrees(atan2(x-a,y-b))%360
  views.append((title,x,y,a,b,terrain(a,b)+h,yaw,angle))
 add('北门',284.56,653.47,285,692,6,-4)
 add('西北门',-206.75,725.1,-190,747,5,-4)
 add('东门',462.72,-148.98,487,-152,4.5,-5)
 add('南门',0,-190,-10,-227,5,1)
 def order(item):
  m=re.match(r'^(\d+)号',item[0]);return int(m[1]) if m else 100
 for label,(x,y),(a,b) in sorted(chosenDoors+labApproaches,key=order):
  if re.fullmatch(r'\d+号',label):label+='学生公寓'
  d=hypot(x-a,y-b);ext=min(15,max(8.3,d+3))/d
  if label=='玉兰苑餐厅':add(label,x,y,-193,400,3.4,9)
  else:add(label,x,y,x+(a-x)*ext,y+(b-y)*ext)
 for t,x,y,a,b,z,ang in [('文理楼',44,-145.5,16,-145.5,5,8),('南教楼',38,78,16,78,4,7),('图书馆总馆',-58,303,-58,278,6,6),('图书馆东馆',335,204,303,204,3,4),('讲堂群北门',285,583,285,605,3,4),('体育馆',-249,642,-224,642,9,0),('训练馆',-352,545,-352,523,5,0),('游泳馆',-350,700,-366,711,3,3),('唐岛湾餐厅',186,34.8,166,34.8,4,4),('荟萃苑餐厅',-274,176,-274,143,9,0)]:
  add(t,x,y,a,b,z,ang)
 Path('data/doorviews.json').write_text(json.dumps(views,ensure_ascii=False),'utf8')
buildViews()
json.dump(chosenDoors,open('entrypoints.json','w',encoding='utf8'),ensure_ascii=False)
group('体育馆 · 铺地与台阶扶手')
for xx,yy,rr in [(-292.5,642,43),(-352,566,21.3)]:
 for q in range(4):
  a=q*pi/2
  p9,B9=local(xx,yy,a)
  B9(rr+14.28,0,.042,9.32,rr*.85,.107,'b6b1a3',28)
  for yy1 in [0,-rr*.402,rr*.402]:
   tube((*p9(rr+9.71,yy1),1.23),(*p9(rr+.66,yy1),1+4.5*rr/44),.058,'a0a8a6',27,7)
   for jj in [0,4,8,12,17]:
    u,v=p9(rr+9.6-.52*jj,yy1)
    cyl(u,v,.08+.25*(jj+1)*rr/44,.049,1,'9ea3a5',27,7)
group('基础实验楼 · 南北连廊')
for x in [-60,15,132]:
 b=rect(x-5,432,x+5,473);curtain(b,4.12,13.78,'416674',3);roofpoly(b,17.9,trim)
 for j in range(5):curtain(b.buffer(.18),4.17+j*3.39,.45,stone)
# Library plaza and shaded approach
for i in range(16):
 for a in [-1,1]:
  x=33*a;y=277+6*i
  if abs(y-290)<5.6:U(7,11);continue
  box(x,y,.12,5.5,5.6,.51,'66803b',4)
  tree(x,y,U(7,11))

print('signs',len(badges))

# Campus terrain, transport and paths, anchored at the gate and avenue.
group('小黄山 · 林地与起伏')
for x in range(78,984,6):
 for y in range(114,681,6):
  P=[(xx,yy,terrain(xx,yy)) for xx,yy in [(x,y),(x+6,y),(x+6,y+6),(x,y+6)]]
  if max(a[2] for a in P)<.001:continue
  face(P,lawn,4)
group('求索园 · 圆形广场')
gx,gy=158.5,330.12
gz=terrain(gx,gy)
for rad,h,c0 in [(17,.139,'c2b7a4'),(13,.15,'e1d3b9'),(7,.172,'91765f'),(6.35,.183,'e3d3b3')]:
 cyl(gx,gy,gz-.8,rad,.8+h,c0,28,64)
exec(compile(Path('icons3d.py').read_text('utf-8-sig'),'icons3d.py','exec'))
exec(compile(Path('flagcourt.py').read_text('utf-8-sig'),'flagcourt.py','exec'))
group('公共道路与人行道')
def pavement(coords,width,c,h):
 for a,b in zip(coords,coords[1:]):
  l=hypot(*(b-a))
  if l<.06:continue
  t=(b-a)/l
  n=np.array([t[1],-t[0]])*.5*width
  count=ceil(l/(3.2 if max(a[0],b[0])>75 else 24))
  for i in range(count):
   u=a+(i*l/count-.24)*t;w=a+((i+1)*l/count+.24)*t
   face([(xx,yy,h+terrain(xx,yy)) for xx,yy in [u+n,w+n,w-n,u-n]],c,28 if width<5 else 0)
solids.extend([rect(-70.5,305,-45.5,417),rect(-49,391,48.5,425),rect(54.5,413,141.5,438),rect(36,42,144,118),rect(45,-164,150,-65)])
exec(compile(Path('district.py').read_text('utf-8-sig'),'district.py','exec'))
exec(compile(Path('streets.py').read_text('utf-8-sig'),'streets.py','exec'))
exec(compile(Path('streetlife.py').read_text('utf-8-sig'),'streetlife.py','exec'))
exec(compile(Path('garden.py').read_text('utf-8-sig'),'garden.py','exec'))
exec(compile(Path('lots.py').read_text('utf-8-sig'),'lots.py','exec'))
exec(compile(Path('frontage.py').read_text('utf-8-sig'),'frontage.py','exec'))
assert len(badges)<=184
atlas.save('data/signs.png')
keep=unary_union(solids+areas)
walkways=unary_union([LineString(c).buffer(w*.5+.6,quad_segs=2) for c,w in lanes])
prepare(keep);prepare(walkways);prepare(sv.site)
def allowed(x,y):
 return not (contains_xy(keep,x,y) or contains_xy(walkways,x,y))
def natural(x,y):
 return (-206<y<310 and abs(x)<45 or y<-211 or (abs(x)<155 and -54<y<125) or (abs(x)<86 and y<355) or (abs(x)<144 and y<-70))
trees=[(x,y,terrain(x,y)+z,*v) for x,y,z,*v in trees if (natural(x,y) or not contains_xy(sv.site,x,y)) and (abs(x)<35 or y<-216 or allowed(x,y))]
random.seed(93)
for j in range(7750):
 x=U(-551,964);y=U(-188,759)
 if natural(x,y) or not contains_xy(sv.site,x,y) or not allowed(x,y):continue
 if y>575 and 225<x<352 or x>270 and x<495 and 121<y<330 or -80<x<76 and y<432:continue
 if x<490 and U(0,1)<.46:continue
 tree(x,y,U(5.5,15.7),terrain(x,y))
for coords,wd in lanes:
 if wd<7:continue
 ln=LineString(coords)
 for j in np.arange(6,ln.length,11.7):
  a,b=ln.interpolate(j),ln.interpolate(j-1)
  for k in [-1,1]:
   x=a.x+(b.y-a.y)*(wd*.5+2.4)*k;y=a.y+(a.x-b.x)*(wd*.5+2.4)*k
   if allowed(x,y) and not natural(x,y) and not(220<x<349 and y>570):tree(x,y,U(6.4,11),terrain(x,y))
sight=unary_union([LineString([a,b]).buffer(wd)for a,b,wd in [((455,-204),(453,96),4.4),((461,-148),(491,-154),10),((158,304),(159,335),4),((211,299),(200,320),9),((186,168),(174.8,187.4),6),((-211,-154),(-217,-135),6),((-24,-138),(-57,-125),10),((166,-46),(212,-126),9),((-389,472),(-429,478),8),((-189,746),(-209,720),9),((298,384),(308,421),11),((347,-90),(349,-118),11),((397,486),(476,496),12),((272,204),(340,204),12)]])
prepare(sight)
trees=[t for t in trees if not contains_xy(sight,t[0],t[1]) and hypot(t[0]-gx,t[1]-gy)>17 and not(-388<t[0]<-247 and 512<t[1]<733 or -296<t[0]<-264 and 130<t[1]<181 or -261<t[0]<-214 and 68<t[1]<144 or -214<t[0]<-126 and 101.4<t[1]<108.6 or -211<t[0]<-151 and 389<t[1]<426 or -161<t[0]<-135 and 311<t[1]<347 or -390<t[0]<-319 and -168<t[1]<-123 or 156<t[0]<192 and 24<t[1]<71 or 10<t[0]<55 and 500<t[1]<535)]
# Low tree belts tie the edge to the city beyond the mapped area
for j in range(925):
 x=U(-820,1040);y=U(-155,982)
 if x<-565 or y>745 or (x>483 and y<98) or (x>575 and y>594 and not contains_xy(sv.site,x,y)):
  tree(x,y,U(7,16))
trees=[t for t in trees if (abs(t[0])<37 and t[1]<360 or (t[1]<-218 and abs(t[0])<499) or not contains_xy(citymask,t[0],t[1]) and not contains_xy(walkways,t[0],t[1]))]
roadTreeClear=wideSurface.buffer(1.28).union(rect(-588,201,-520,384)).union(rect(-535,779,-479,826)).union(rect(-598,127,-540,172))
prepare(roadTreeClear)
trees=[v for v in trees if not contains_xy(roadTreeClear,*v[:2])]
exec(compile(Path('landscape.py').read_text('utf-8-sig'),'landscape.py','exec'))
# Game data uses these same outlines for minimap and collision.
trees=[t for t in trees if not (279<t[0]<344 and 186<t[1]<222)]
trees=[t for t in trees for x,y in [t[:2]] if not (-170<x<-31 and -166<y<-22 and (walls.distance(Point(x,y))<1.22 or -130<y<-111 and x>-56 or -86<y<-42 and x>-57 or -122<x<-104 and y<-148) or -318<x<-308 and -168<y<-128 or 216<x<227 and -133<y<-75 or -140<y<-121 and any(abs(x-X)<5 for X in [-473,-386,-298,-207]) or -524<x<-186 and -136<y<-51 and walls.distance(Point(x,y))<1.18)]
exec(compile(Path('academic.py').read_text('utf-8-sig'),'academic.py','exec'))
exec(compile(Path('forecourt.py').read_text('utf-8-sig'),'forecourt.py','exec'))
# Retain a clear envelope for each corridor. Plant the courtyard in the hedges.
trees=[t for t in trees if not (-219<t[0]<-125 and 92<t[1]<118)]
state0=random.getstate()
for x0 in (-202,-195,-184,-176,-167,-160,-147,-138):
 for y0 in (99.9,109.72):tree(x0,y0,8.4+2.6*(.5+.5*sin(x0+y0)),.095)
random.setstate(state0)
frontClear=unary_union([LineString([p,q]).buffer(4.4 if t in ("基础实验楼 D 区","14号") else 2.4) for t,p,q in chosenDoors]+[LineString([p,q]).buffer(1.2) for _,p,q in utilities]+[rect(-258,623,-211,661),rect(-365,530,-339,549),rect(-313,682,-272,705),rect(-311,580,-274,605),rect(-347,623,-331,660),rect(275,581,296,609)])
prepare(frontClear)
trees=[v for v in trees if not contains_xy(frontClear,*v[:2]) and not (250<v[0]<319 and 649<v[1]<668 and 267<v[0]<301)]
# Place avenue trees in the planting strip beyond the sidewalk.
for name0,l0,w0,ext0 in roads:
 if ext0 or not name0 or w0<7:continue
 for side0 in (-1,1):
  for dist0 in np.arange(11,l0.length-6,14.8):
   (xx,yy),(ux,uy)=along(l0,dist0)
   xx+=uy*side0*(w0/2+3.62);yy-=ux*side0*(w0/2+3.62)
   if not (-495<xx<-75 and 48<yy<505 or 195<xx<469 and 370<yy<565):continue
   p0=Point(xx,yy)
   if not allowed(xx,yy) or walls.distance(p0)<3 or paving.distance(p0)<.72 or frontClear.distance(p0)<2.1 or contains_xy(treeclear,xx,yy):continue
   if any(hypot(xx-x1,yy-y1)<5 for x1,y1,*_ in trees):continue
   tree(xx,yy,6.28+sin(xx*1.8+yy),terrain(xx,yy))
exec(compile(Path('court_edges.py').read_text('utf-8-sig'),'court_edges.py','exec'))
def listed(b):return list(b.exterior.coords)
json.dump({'training':training,'parking':lots,'machines':machines,'fence':fence,'courts':courts,'bounds':listed(sv.site),'city':cityplan,'water':listed(river),'streetnames':streetnames,'buildings':[listed(b) for b in solids],'sports':[listed(b) for b in areas],'lanes':[(a.tolist(),w) for a,w in lanes],'stairs':stairs3,'signs':badges},open('footprints.json','w',encoding='utf8'),ensure_ascii=False)
print('areas, routes, trees',len(solids),len(lanes),len(trees))



