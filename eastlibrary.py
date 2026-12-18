# Drawing 009-011, 012, 026 and 027, Beijing Engineering Survey and Design Association.
# Coordinate frame along the west entry axis. Door line is v=8, court opens to negative v.
LIB=3.60
A=-pi/2
P0,B0=local(327,204,A)
def entuv(x,y):return ((x-327)*cos(A)+(y-204)*sin(A),-(x-327)*sin(A)+(y-204)*cos(A))
def localshape(a,b,c,d):return Polygon([P0(a,b),P0(c,b),P0(c,d),P0(a,d)])
def smooth(points,steps=3):
 v=np.asarray(points,dtype=float)
 for j in range(steps):
  q=np.roll(v,-1,axis=0);v=np.stack([.76*v+.24*q,.24*v+.76*q],1).reshape(-1,2)
 return Polygon(v)
group('图书馆东馆 · 首层与入口内院')
bulk=smooth([(309,168),(319,187),(322,211),(312,229),(350,241),(348,260),(377,258),(377,213),(397,204),(438,225),(455,192),(449,163),(415,149),(362,149),(332,155)])
court=Polygon([P0(x,y)for x,y in [(-11,-60),(11,-60),(11,-16),(16,-6),(16,8),(-16,8),(-16,-6),(-11,-16)]])
foyer=localshape(-10.3,7.8,10.3,15.5)
baseLib=bulk.difference(court.union(foyer))
hall=Polygon([(326,288),(347,314),(381,293),(374,257),(348,256),(344,274)]).buffer(2.45).buffer(-1.32)
midLib=smooth([(310,174),(326,148),(362,136),(405,142),(447,159),(463,199),(429,237),(381,258),(372,273),(349,272),(338,243),(313,228),(310,221),(329,220),(343,214),(346,200),(338,188),(319,184)],2)
topLib=smooth([(335,218),(355,175),(393,162),(430,188),(437,229),(407,264),(374,253),(367,278),(343,277),(362,245)])
crown=smooth([(371,208),(375,248),(394,256),(431,225),(427,209),(393,193),(375,196)])
east=unary_union([bulk,hall,midLib,topLib,localshape(-25,-36,25,8)])
solid(baseLib);solid(hall)
def bookskin(b,z,height,stone,unit=1.73):
 # Horizontal glazing and pale metal fascia with narrow expansion seams
 curtain(b,z-.17,height+.17,'3e5a68',3)
 lip=b.buffer(.29,quad_segs=3)
 for a,h in [(0,.54),(height-1.13,1.15)]:curtain(lip,z+a,h,stone,27)
 for a in (1.05,height-1.64):curtain(b.buffer(.075),z+a,.073,'8b9b9d',27)
 for i in np.arange(0,b.length,unit):
  pt=b.exterior.interpolate(i)
  box(pt.x,pt.y,z+.53,.106,.12,height-1.55,'8a969b',27)
 roofpoly(b,z+height,'8d9693',14)
bookskin(baseLib,LIB,6.31,'ebeae3')
# The curved hollow under the south facade is sculpted as a continuous soffit.
def vault(x,y):
 u,v=entuv(x,y)
 h=max(0,min(1,(-v+5)/15))
 return LIB+6.31-h*min(4.94,4.94*(abs(u)/24.6)**2)
def ribbon(b,z0,z1,arch=False):
 outer=b.buffer(1.29,quad_segs=6)
 def bottom(x,y):return vault(x,y) if arch else z0
 # Tessellated undercroft follows the arch rather than spanning it with a flat sheet
 if arch:
  for i in range(-46,69,3):
   for j in range(-42,18,3):
    shape=localshape(i,j,i+3,j+3).intersection(outer)
    if shape.is_empty or shape.area<.01 or shape.geom_type!='Polygon':continue
    pts=outline(shape);ids=ear.triangulate_float64(pts,np.array([len(pts)],'uint32'))
    for row in ids.reshape(-1,3):face([(x,y,bottom(x,y))for x,y in pts[row]],'dcd7c9',15)
  rem=outer.difference(localshape(-46,-42,71,18))
  for part in getattr(rem,'geoms',[rem]):
   if part.area>.01:roofpoly(part,z0,'e6e1d8',15)
 else:roofpoly(outer,z0,'e2dfd6',15)
 for s in np.linspace(0,outer.length,ceil(outer.length/1.63)+1)[:-1]:
  p=outer.exterior.interpolate(s);q=outer.exterior.interpolate(s+outer.length/ceil(outer.length/1.63))
  a=(p.x,p.y);b1=(q.x,q.y)
  for lo,hi,c,m in [(0,1.24,'e8e6dd',27),(1.24,4.97,'38596a',3),(4.97,6.34,'edeee9',27)]:
   def level(x,y,t):
    if t==6.34:return z1
    return bottom(x,y)+(z1-bottom(x,y))*t/6.34
   face([(*t,level(*t,k))for t,k in [(a,lo),(b1,lo),(b1,hi),(a,hi)]],c,m)
  box(*a,level(*a,1.24),.087,.094,level(*a,4.97)-level(*a,1.24),'96a3a7',27)
  box(*a,level(*a,4.97),.044,.041,z1-level(*a,4.97),'b8bcb8',27)
 roofpoly(outer,z1,'bdad93',28)
 for offset,color,mat,dz in [(.06,'819e56',4,.024),(-3.2,'c49b78',28,.055),(-6.54,'789449',4,.084)]:
  p=b.buffer(offset)
  for t in getattr(p,'geoms',[p]):
   if t.area>.2:roofpoly(t,z1+dz,color,mat)
 curtain(outer,z1,.64,'e2e2dc',27)
 curtain(b.buffer(.89),z1+.62,.61,'86a6aa',26)
 for j in np.arange(0,b.length,4.21):
  p=b.exterior.interpolate(j)
  box(p.x,p.y,z1,.058,.057,1.24,'79868a',27)
group('图书馆东馆 · 曲面拱廊与二层花园')
ribbon(midLib,LIB+6.31,LIB+12.98,False)
group('图书馆东馆 · 三层退台、校史展区和采光庭')
ribbon(topLib,LIB+12.98,LIB+19.66)
cover(crown,LIB+19.73,1.83,'e3e5dc',27)
roofpoly(crown.buffer(-.49),LIB+21.58,'81974e',4)
courtyard=smooth([(389,207),(387,239),(416,221)])
cover(courtyard.buffer(.52),LIB+21.61,.82,'eeebe1',27)
roofpoly(courtyard,LIB+22.432,'446677',3)
for x,y in [(352,177),(401,193),(407,240),(374,224)]:
 # light wells, finely divided barrel lights
 rad=6.8 if x==374 else 5.43
 if not topLib.buffer(-4).contains(Point(x,y)) or crown.distance(Point(x,y))<5.5:continue
 cyl(x,y,LIB+19.76,rad,.368,'e7e6e2',27,36)
 cyl(x,y,LIB+20.14,rad-.53,.15,'486c7b',3,36)
 for j in range(10):box(x,y,LIB+20.29,rad*1.89,.09,.114,'c6cbca',27,j*pi/10)
group('图书馆东馆 · 北侧报告厅')
for j in range(3):
 b=hall.buffer(.44*j)
 z=LIB+6.54*j
 cover(b,z,6.54,'e9e7df',27)
 curtain(b.buffer(.09),z+1.23,2.08 if j==0 else 1.01,'395560',3)
 for t in np.arange(0,b.length,2.61):
  p=b.exterior.interpolate(t);box(p.x,p.y,z,.099,.101,6.53,'c1c6c4',27)
roofpoly(hall.buffer(-.72),LIB+19.659,'8a9c5c',4)
for j in range(8):box(348+j*2.79,288,LIB+19.71,.78,17,.205,'b7b57f',0,-.35)
# Western passage bends from campus road into a daylit court (drawing 009 and 012, 026–027)
group('图书馆东馆 · 西入口起拱与连续幕墙')
def profile(u):
 a=abs(u)
 # width in depth spans 19-23m, vault touches landscape on flanks
 xx=292.9+.0129*u*u+.000011*u**4
 rear=312.6+.019*u*u+.000006*u**4
 drop=4.32*(1-exp(-(a/17.4)**2))
 return xx,rear,LIB+6.35-drop
def arc(u,v,dz):
 x,X,z=profile(u)
 return (x+(X-x)*v,204-u,z+dz+.13*sin(pi*v))
def span(p,q,a,b,c,m):
 face([(*p[:2],p[2]+a),(*q[:2],q[2]+a),(*q[:2],q[2]+b),(*p[:2],p[2]+b)],c,m)
for j in range(-36,36):
 u=j*.836;w=u+.836
 for k in range(8):
  v=k/8;t=(k+1)/8
  for dz,col,m in [(0,'c6bdab',15),(6.83,'98a358',4)]:
   pts=[arc(x,y,dz)for x,y in [(u,v),(u,t),(w,t),(w,v)]]
   face(pts if dz==0 else pts[::-1],col,m)
  tube(arc(u,v,-.013),arc(u,t,-.013),.011,'998e7e',27,4)
 for end in (0,1):
  p=arc(u,end,0);q=arc(w,end,0)
  if end:p,q=q,p
  for a,b,col,m in [(0,1.42,'eeebe1',15),(1.42,1.52,'65747d',27),(1.52,4.92,'416581',3),(4.92,5,'576975',27),(5,6.73,'f6f6f0',15),(6.73,6.85,'a4aba9',27),(6.85,7.78,'85bcc4',26)]:
   span(p,q,a,b,col,m)
  for dz in [1.44,4.96,7.79]:
   tube(arc(u,end,dz),arc(w,end,dz),.044,'526167',27,6)
  for a,b,r,col in [(0,1.42,.013,'a2a6a3'),(1.43,4.96,.04,'354755'),(5,6.74,.013,'a2a6a3'),(6.8,7.78,.022,'687f83')]:
   tube(arc(u,end,a),arc(u,end,b),r,col,27,6)
 for va,vb,col in [(.06,.084,'ccd0c7'),(.38,.53,'c19775'),(.89,.918,'ccd0c7')]:
  face([arc(u,va,6.88),arc(w,va,6.88),arc(w,vb,6.88),arc(u,vb,6.88)],col,28)
 if j%3==0:
  for v in (.16,.8):
   x,y,z=arc(u,v,-.058)
   cyl(x,y,z,.135,.05,'fff2cb',0,16)
for side in (-1,1):
 u=side*30.096
 span(arc(u,0,0),arc(u,1,0),0,6.83,'ebeae4',15)
 for i in range(5):
  x=side*(7.5+1.77*i)
  tube(arc(x,.34,-.04),arc(x,.63,-.04),.044,'fff0c8',0,6)
group('图书馆东馆 · 西入口草坡和下穿通道')
def mound(x,u):
 f=max(0,min(1,(abs(u)-5.65)/14))
 h=2.83*sin(f*pi*.5)**1.6*exp(-((x-305)/12)**2)*min(1,(31-abs(u))/7)
 return (x,204-u,terrain(x,204-u)+.08+h)
for s in (-1,1):
 for j in range(25):
  a=s*(5.76+j);b=a+s
  for x in range(288,322):
   pts=[mound(x,a),mound(x+1,a),mound(x+1,b),mound(x,b)]
   face(pts[::-1] if s>0 else pts,'7d9c47',4)
 for j in range(20):
  x=312+j*.62;y=204+s*(7.92+.17*j)
  ball(x,y,LIB+.69,1.12,.94,.91+.17*sin(j),'50692e' if j%2 else '63813a',4,9,.16)
# Surface follows road level at the west, flat at the threshold.
lanes.append((np.array([(276.,201.),(285.,201.),(300.,203.),(315.,204.),(334.56,204.)]),8.3))
for i in range(49):
 x=286+i
 def pt(a,t,d=0):
  w=5.65+min(1,max(0,(a-306)/17))**1.7*9.7
  return (a,204+t*w,terrain(a,204+t*w)+.19+d)
 face([pt(x,-1),pt(x+1,-1),pt(x+1,1),pt(x,1)],'a59f93' if x<313 else 'b4ab9d',28)
 for s in (-1,1):
  for t in (.63,.954):
   face([pt(x,s*t,.013),pt(x+1,s*t,.013),pt(x+1,s*t+.022,.013),pt(x,s*t+.022,.013)],'6a655f',15)
  if x<311:rib(pt(x,s)[:2],pt(x+1,s)[:2],pt(x,s)[2],.17,.118,'c2c2b9',15)
 if x>311:
  for t in range(-5,6):B0(t*.9,x-327,LIB+.197,.022,1,.011,'827d74',28)
  B0(0,x-327,LIB+.198,10,.022,.01,'847e74',28)
for s in (-1,1):
 for x in (290,316,325):
  y=204+s*(6.29 if x==290 else 8.26 if x==316 else 13.89);z=terrain(x,y)+.1
  cyl(x,y,z,.072,3.2,'46505a',27,12)
  cyl(x,y,z+3.2,.19,.088,'f9e6ad',0,16)
  cyl(x,y,z+3.29,.231,.063,'64717b',27,16)
for j in range(34):
 for s in (-1,1):
  t=j*pi/34
  def wedge(r,a):return (333-r*sin(a),204+s*r*cos(a),LIB+.214)
  for r in (7.3,7.62,11.7):
   face([wedge(r,t),wedge(r+.13,t),wedge(r+.13,t+pi/34),wedge(r,t+pi/34)],'766d60',28)


# Open double door and a short vestibule. Interior reading rooms are outside the walkthrough.
group('图书馆东馆 · 玻璃门厅与内门')
B0(0,11.55,LIB+.025,20.48,8.13,.186,'cec9bd',28)
for u in (-6.83,6.83):
 B0(u,7.91,LIB+.21,6.98,.16,4.21,'3b5f6c',3)
 for j in range(5):B0(u+(j-2)*1.57,7.79,LIB+.18,.093,.16,4.26,'9ca6a5',27)
 B0(u,7.72,LIB+1.48,6.94,.042,.117,'e8e4d2')
 solid(localshape(u-3.48,7.73,u+3.48,8.11))
for u in (-3.45,3.45):
 B0(u,7.86,LIB+.16,.23,.52,4.43,'b9c0bf',27)
 B0(u,9.36,LIB+.21,.091,2.64,3.4,'668f97',26)
 B0(u,9.36,LIB+3.62,.138,2.66,.11,'b5b8b8',27)
 solid(localshape(u-.09,7.86,u+.09,10.66))
B0(0,7.82,LIB+3.69,7.02,.24,.69,'416578',3)
B0(0,6.39,LIB+4.37,22.32,4.38,.384,'d5dbd7',27)
B0(0,4.31,LIB+4.17,22.32,.31,1.03,'c8cbca',27)
for j in range(23):
 B0(-10.94+j*.993,4.13,LIB+4.17,.02,.04,1.03,'798289',27)
for j in range(-8,9):
 B0(j*1.24,7.89,LIB+4.59,1.21,.19,1.62,'34586a',3)
 B0(j*1.24+.602,7.77,LIB+4.57,.05,.095,1.67,'53636c',27)
for s in [-1,1]:
 for x in (4.23,5.68,7.13,8.58):
  B0(s*x,7.66,LIB+.27,1.34,.06,3.44,'233e47',3)
  B0(s*(x-.59),7.59,LIB+.3,.058,.06,3.42,'9da7a8',27)
  B0(s*x,7.6,LIB+1.37,1.33,.061,.091,'ddddce')
  B0(s*(x-.39),7.53,LIB+1.11,.042,.087,.82,'b5b0a3',27)

sign('图书馆东馆',P0(0,4.085),(cos(A),sin(A)),5.81,.86,LIB+4.7)
B0(0,11.3,LIB+5.74,20.5,8.5,.51,'e0dcd2',15)
for u in (-6,0,6):B0(u,11.44,LIB+5.696,.43,6.2,.055,'fff3d3')
for u in (-7.4,-3.7,0,3.7,7.4):
 B0(u,15.26,LIB+.22,3.65,.23,4.64,'355769',3)
 B0(u,15.09,LIB+.2,.106,.16,4.8,'abb4b0',27)
 B0(u,15.03,LIB+1.45,3.65,.06,.15,'d6ded7')
solid(localshape(-10.2,14.99,10.2,15.43))
for u in (-14,14):
 B0(u,6.23,LIB+.04,4.15,1.67,.58,'ada99d',15)
 for j in (-1,0,1):ball(*P0(u+j*1.21,6.23),LIB+1,.95,.71,.7,'5b7842',4,8,.11)
# Faceted skylights over the stepped roofs and planters around the gallery.
group('图书馆东馆 · 采光顶与屋面种植带')
def skylight(x,y,z,r,skew):
 def K(i,t):
  a=tau*i/42
  R=r*t*(1+.164*cos(3*a+skew))
  return (x+R*cos(a),y+.815*R*sin(a),z+.26+1.66*(1-t*t))
 for i in range(42):
  for j in range(6):
   a,b,c,d=K(i,j/6),K(i+1,j/6),K(i+1,(j+1)/6),K(i,(j+1)/6)
   if j==0:face([a,c,d],'6898a7',3)
   else:face([a,b,c,d],'5b8498',3)
   if i%2==0:tube(a,d,.068,'cacdc7',27,5)
   tube(d,c,.046,'c2cccc',27,5)
  a,b=K(i,1),K(i+1,1)
  rib(a[:2],b[:2],z-.039,.46,.39,'ecede6',27)
skylight(357.5,164,LIB+13.062,8.8,.11)
skylight(365,212,LIB+19.747,7.7,.21)
skylight(350,286,LIB+19.845,8.2,.27)
for b,upper,z in [(midLib,topLib,LIB+13.09),(topLib,crown,LIB+19.77)]:
 for t in np.arange(0,b.length,2.78):
  u=b.exterior.interpolate(t)
  v=b.centroid
  x=u.x*.96+.04*v.x;y=u.y*.96+.04*v.y
  if upper.distance(Point(x,y))<2.3 or not b.contains(Point(x,y)) or int(t/16)%3==1:continue
  cyl(x,y,z-.11,.61,.39,'708347',4,7)
  ball(x,y,z+.53,.72,.61,.55,'658046' if int(t)%2 else '88a444',4,7,.135)
# Warm slats and ceiling strips set the vestibule apart from the curtain wall
group('图书馆东馆 · 门框与门厅照明')
for side in (-1,1):
 B0(3.51*side,7.51,LIB+.224,.28,.48,4.12,'d8ddda',27)
 B0(3.52*side,7.203,LIB+.33,.061,.085,3.55,'ffe8aa')
 for j in range(16):
  B0(side*(4.24+.36*j),14.906,LIB+.22,.16,.148,4.01,'b38962')
 B0(side*2.58,14.91,LIB+.22,.08,.17,4.2,'c1c6bf',27)
 B0(side*1.41,14.86,LIB+.99,.063,.076,1.03,'c0b481',27)
 B0(side*6.45,11.88,LIB+.24,3.93,.83,.41,'a77c51')
 B0(side*6.45,11.88,LIB+.65,4.09,.89,.12,'be9466')
for j in range(7):B0(-3+j,10.61,LIB+5.543,.096,5.97,.156,'fff6cf')
B0(0,14.87,LIB+3.48,6.6,.28,.21,'a7b5bd',27)


group('图书馆东馆 · 西路缓坡与门厅细部')
for i in range(13):
 x=273+i
 for j in range(-6,6):
  face([(a,b,terrain(a,b)+.183) for a,b in [(x,204+j),(x+1,204+j),(x+1,205+j),(x,205+j)]],'85898c',38)
for s in (-1,1):
 for j in range(6):
  u=s*(3.84+j*1.18)
  B0(u,5.88,LIB+4.12,.05,3.27,.095,'f0e3b4')
 for j in range(7):
  u=s*(3.8+j*.96)
  B0(u,7.565,LIB+.24,.936,.08,.22,'788080',27)
 B0(3.12*s,8.23,LIB+.21,.091,1.19,3.13,'74a2ae',26)
 B0(3.12*s,7.651,LIB+.21,.069,.081,3.14,'bcb9b0',27)
 B0(3.12*s,7.71,LIB+1.14,.099,.102,.98,'ced0cc',27)
 B0(2.39*s,13.91,LIB+.21,.36,.68,.98,'b6bdba',27)
 B0(2.39*s,13.91,LIB+1.2,.35,.68,.06,'304757',3)
 for i in range(9):
  B0(3.28*s,4.31+i*.37,LIB+4.02,.12,.29,.078,'f9edc9')
