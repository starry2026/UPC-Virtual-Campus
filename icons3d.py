# Campus landmarks. Each group becomes a separate editable Blender object.
def globe():
 group('地球仪广场 · 天球与经纬支架')
 x,y=158.5,330.12;z=terrain(x,y)
 for k in range(4):
  cyl(x,y,z+.185+.095*k,8.48-.43*k,.101,'c3b8a5' if k<3 else 'dfd4ba',28,72)
 cyl(x,y,z+.58,2.17,.19,'584d40',27,52)
 cyl(x,y,z+.76,1.81,.19,'9c9386',27,52)
 Z=z+3.02;R=1.89
 ball(x,y,Z,R,R,R,'b4b6b5',27,40)
 def sphere(t,a,r):return (x+r*cos(t)*cos(a),y+r*cos(t)*sin(a),Z+r*sin(t))
 def seam(points,r,col):
  for a,b in zip(points,points[1:]):tube(a,b,r,col,27,5)
 for k in range(12):
  a=k*pi/6
  seam([sphere(t,a,R+.006)for t in np.linspace(-pi/2,pi/2,31)],.011,'7c7b72')
 for k in range(-4,5):
  t=k*pi/12
  seam([sphere(t,a,R+.006)for a in np.linspace(0,tau,57)],.009,'757369')
 cyl(x,y,Z-.075,2.062,.153,'b1a581',27,72)
 for j in range(3):
  a=pi*j/3+.31
  seam([sphere(t,a,2.061)for t in np.linspace(0,tau,70)],.052,'9f9781')
  for s in [-1,1]:
   u=x+s*cos(a)*1.58;v=y+s*sin(a)*1.58
   box(u,v,z+.78,.25,.25,.08,'877c65',27)
   tube((u,v,z+.81),sphere(-.84,a+(pi if s<0 else 0),2.06),.065,'746f60',27,7)
 for j in range(72):
  a=j*pi/36
  box(x+cos(a)*2.064,y+sin(a)*2.064,Z-.05,.019,.025,.1 if j%3==0 else .055,'564736',27,a)
 solid(Point(x,y).buffer(2.18))
def energy():
 group('求索园 · 能源报国@石大')
 x,y=200,320;z=terrain(x,y)
 P,B=local(x,y,.41)
 B(0,0,z-.51,15.27,1.37,.98,'b31822',0)
 B(0,-.04,z+.43,15.38,1.52,.076,'e92b25',0)
 for i,ch in enumerate('能源报国@石大'):
  u=(i-3)*2.01
  for j,(h,c) in enumerate([(.16,'b70d19'),(.17,'f0a316'),(.14,'cc1420'),(.168,'fff6eb' if ch!='@' else 'c81a20')]):
   cutletter(ch,P(u,.315-[0,.16,.33,.47][j]),(cos(.41),sin(.41)),z+.49,1.96 if ch!='@' else 2,2.13,h,c,c)
 solid(Polygon([P(i*7.67,j*.744)for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]))
def boulder():
 group('求索园东南 · 物探81级景观石')
 x,y=174.8,187.4;P,B=local(x,y,.69);z=terrain(x,y)
 # Surveyed bounding dimensions from the university release, irregular surface estimated.
 rng=random.Random(810)
 rock=[]
 for k in range(15):
  row=[]
  for j in range(56):
   a=j*tau/56
   longitudinal=((k/14)*2-1)
   H=1-(abs(longitudinal)**8)*.59
   def sp(v):return copysign(abs(v)**.54,v)
   u=longitudinal*6.46+.14*sin(2*a+1.8*k)
   v=.69*sp(cos(a))*H+rng.uniform(-.06,.06)
   h=1.46+1.35*sp(sin(a))*H+.088*sin(.72*k+a)+rng.uniform(-.092,.091)
   row.append((*P(u,v),z+h))
  if k:
   for j in range(56):
    t=rng.choice(['81837f','93948c','9d9b8e','888a85','94968d'])
    face([rock[-1][j-1],rock[-1][j],row[j],row[j-1]],t,15)
  rock.append(row)
 for row in (rock[0],rock[-1]):face(row,'82837d',15)
 B(0,0,z-.51,13.42,1.76,.72,'787b71',15)
 solid(Polygon([P(i*6.7,j*.91)for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]))
def yun():
 group('工科楼A座南 · 蕴')
 x,y=-216.9,-135.57;P,B=local(x,y,-.13)
 B(0,0,.012,5.92,3.06,.127,'a6a28e',15)
 for s in [-1,1]:
  B(s*1.34,0,.139,1.78,1.85,1.96,'b2a794',15)
  B(s*1.34,0,2.094,1.82,1.89,.058,'c6bca9',15)
  B(s*1.34,0,2.149,.85,1.07,.79,'b38743',27)
 B(0,0,.91,1.28,1.11,.62,'9b9481',15)
 def q(t,r,v):return (*P(cos(t)*r,v),2.935+sin(t)*r)
 for t,T in zip(np.linspace(0,pi,37),np.linspace(0,pi,37)[1:]):
  for v in [-.535,.535]:face([q(t,.917,v),q(t,1.765,v),q(T,1.765,v),q(T,.917,v)],'c1944b',27)
  for r in [.917,1.765]:face([q(t,r,-.535),q(T,r,-.535),q(T,r,.535),q(t,r,.535)],'af7936',27)
 for j in range(5):
  u=-.68+j*.29
  tube((*P(u,.16),4.3),(*P(u+.31,.05),6.32+j*.28),.046,'846643',27,8)
 for i in range(4):
  z=4.28+i*.896;u=.31+i*.236;W=1.03-i*.118
  def at(a,v):return (*P(u+W*a,v),z-.71*a)
  A=[(-2.04,.11),(1.94,.13),(1.33,.37),(.71,.41),(.59,.99),(1.14,1.12),(1.34,1.23),(-.91,1.35),(-1.46,1.17),(-.33,1.04),(-.36,.45)]
  poly=np.array([(a,b-.71*a)for a,b in A]);ix=ear.triangulate_float64(poly,np.asarray([len(poly)],'uint32'))
  def vertex(j,v):a,b=poly[j];return (*P(u+W*a,v),z+b)
  for side in [-.46,-.28]:
   for ids in ix.reshape(-1,3):face([vertex(j,side)for j in ids],'a7a49d',27)
  for j in range(len(A)):face([vertex(j-1,-.46),vertex(j,-.46),vertex(j,-.28),vertex(j-1,-.28)],'666861',27)
 solid(rect(x-2.33,y-1.16,x+2.33,y+1.16))
globe();energy();boulder();yun()
areas.append(rect(-270,414,-249,452))

