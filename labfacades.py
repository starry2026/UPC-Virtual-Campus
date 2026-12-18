labApproaches=[]
# Laboratory walls follow actual plan edges, with separate piers, glazing, and sills.
def labBlock(poly,height,levels,kind,mark='',front=None):
 poly=orient(poly,1);solid(poly)
 curtain(poly,-.06,height+.06,'d4d3cb',15)
 roofpoly(poly,height,'949b99')
 for inset,h,d,col in [(.15,height-.46,.7,'e0e1db'),(.26,height+.23,.1,'afb8b7'),(-.24,height,.36,'c2c2b9')]:
  curtain(poly.buffer(inset,join_style='mitre',mitre_limit=2),h,d,col,15)
 rim=outline(poly)
 dz=height/levels
 for v,q in zip(rim,np.roll(rim,-1,axis=0)):
  L=hypot(*(q-v))
  if L<1.5:continue
  dx,dy=(q-v)/L
  angle=atan2(dy,dx)
  def pt(t,a):return (v[0]+dx*t+dy*a,v[1]+dy*t-dx*a)
  def B(t,a,z,w,d,h,c,m=0):box(*pt(t,a),z,w,d,h,c,m,angle)
  def Q(t,a,z,w,h,c,m=0):
   p,r=pt(t-w/2,a),pt(t+w/2,a)
   face([(*p,z),(*r,z),(*r,z+h),(*p,z+h)],c,m)
  Y=kind=='yifu';M=L/2
  south=dx>.93
  entry=front is not None and abs(front[0]*dy-front[1]*dx-1)<.05 and L>17 and (front[2] is None or min(q[0],v[0])<front[2]<max(q[0],v[0]))
  door=M if not entry or front[2] is None else (front[2]-v[0])/dx
  deck=kind=='abcd' and south and L>=25 and v[1]<-117
  bay=6.1 if Y else 5.78
  cols=max(1,round((L-.78)/bay));pitch=(L-.78)/cols
  B(M,.1,.06,L,.24,.52,'777f7c',15)
  if L<4:continue
  for k in range(levels):
   z=k*dz;ss=z+(1.18 if Y else 1.02)
   ht=dz-(1.82 if Y else 1.58)
   B(M,.15,z+dz-.58,L,.38,.59,'e4e5dc',15)
   B(M,.21,ss-.14,L,.54,.14,'c0c6c3',15)
   for j in range(cols):
    t=.39+pitch*(j+.5)
    if entry and k==0 and abs(t-door)<2.25:continue
    w=pitch-(.57 if Y else .72)
    Q(t,.045,ss,w,ht,'243746',3)
    cells=4 if w>4 else 3
    for jj in range(cells):
     u=t+((jj+.5)/cells-.5)*w
     Q(u,.074,ss+.07,w/cells-.068,ht-.14,['426377','395565','375667','476675'][(j*3+jj//2+k)%4],3)
     if (jj+4*j+7*k)%13==0:Q(u,.086,ss+ht*.68,w/cells-.096,ht*.28,'899697')
    Q(t,.096,ss+ht*.68,w,.079,'73848a')
    B(t,.235,ss-.14,w+.06,.58,.11,'d3d5d0',15)
   if deck and k in (1,3):
    B(M,.94,z+.01,L,2.03,.29,'dedfd6',15)
    B(M,1.93,z+.29,L,.14,.35,'ecebe1',15)
    for hh in (.68,.91,1.16):B(M,1.951,z+hh,L,.048,.046,'475359',27)
    for j in range(cols*3+1):B(.38+j*pitch/3,1.95,z+.62,.046,.052,.61,'566064',27)
  for j in range(cols+1):
   t=.39+j*pitch
   if entry and abs(t-door)<2.79:continue
   B(t,.184,.52,.47 if Y else .59,.473,height-.49,'e4e4da',15)
   if deck and j%3==0:B(t,1.54,.14,.53,.87,height,'dcded9',15)
   for k in range(1,levels):Q(t,.429,k*dz-.04,.51,.039,'8b928f')
  if deck:B(M,1.03,height-.56,L,2.18,.66,'eaeae3',15)
  if entry:
   portal(pt(door,0),angle,mark,7.55 if Y else 6.5)
def portal(pos,a,label,w):
 labApproaches.append((label,list(pos),[pos[0]+sin(a)*7,pos[1]-cos(a)*7]))
 pt,B=local(*pos,a)
 def p(x,v):return pt(x,-v)
 B(0,-.56,.135,w,.53,3.75,'253d4b',3)
 for j in range(6):
  x=w*(j-2.5)/6
  B(x,-.84,.23,w/6-.074,.067,2.67,'406579',3)
  B(x-w/12,-.92,.19,.067,.144,3.41,'a5b2b3',27)
  B(x,-.904,1.16,w/6-.06,.036,.087,'dedbcb',15)
  if j in (1,2,3,4):B(x+(.41 if j%2 else -.41),-.99,.91,.037,.073,.89,'d5d5c5',27)
 for s in (-1,1):B(s*(w/2+.18),-.73,.07,.56,1.58,4.72,'d8d8d0',15)
 B(0,-1.63,3.48,w+1.58,3.52,.29,'d9dedc',15)
 B(0,-1.76,3.39,w+.81,3.03,.091,'626f71',27)
 for j in range(-2,3):B(j*1.2,-1.97,3.35,.085,2.06,.053,'f5e6be')
 B(0,-.61,3.77,w+.24,.79,1.18,'e6e2d9',15)
 if label:
  rise=.83 if label.endswith('E座') else 0
  B(0,-2.98,3.75+rise,w+.24,.26,1.18,'f0eee3',15)
  sign(label,p(0,3.135),(cos(a),sin(a)),w,1.086,3.82+rise)
 for j in range(2):B(0,-1.59,.06+j*.104,w+2.01-.46*j,4.31-.69*j,.11,'bcb8ad',28)
 for side in (-1,1):
  B(side*(w/2+.48),-2.68,.21,.188,.188,3.27,'717b80',27)
def roofhouse(x,y,z,w,d):
 box(x,y,z,w,d,2.91,'d3d4d0',15)
 box(x,y,z+2.91,w+.4,d+.41,.23,'eeeae1',15)
 for s in (-1,1):
  box(x,y+s*d*.5,z+.87,w*.68,.14,1.48,'44545c',3)
  for j in range(6):box(x,y+s*(d*.5+.085),z+.9+.24*j,w*.68,.078,.057,'879295',27)
def plant(x,y,z):
 box(x,y,z,2.83,2.79,.18,'949d9f',15)
 box(x,y,z+.18,2.46,2.38,1.16,'b6c3c1',27)
 cyl(x,y,z+1.34,1.02,.17,'465862',27,16)
 for j in range(-4,5):box(x,y+.185*j,z+1.51,1.9*sqrt(1-(.19*j)**2),.053,.052,'a4acaa',27)
def science(b,i):
 code='DCBA'[i-44];name='工科实验楼'+code+'座'
 xx={44:-449,45:-359,46:-272,47:None}[i]
 center={44:-473,45:-386,46:-298,47:-207}[i]
 height=19.9
 room=b if xx is None else b.difference(rect(xx-5.85,-140,xx+5.85,-87))
 for part in getattr(room,'geoms',[room]):
  if part.area>5:labBlock(part,height,5,'abcd',name,(0,-1,center))
 if xx:
  # A recessed glazed link over the public road, with a clear ground floor.
  link=b.intersection(rect(xx-5.98,-140,xx+5.98,-87))
  y0,y1=link.bounds[1],link.bounds[3]
  bridge=rect(xx-5.98,y0+.41,xx+5.98,y1-.41)
  cover(bridge,5.35,14.55,'364f5e',3);roofpoly(bridge,5.35,'e4e4de',15)
  for t in (5.33,8.39,12.37,16.35,19.74):curtain(bridge.buffer(.15),t,.53,'e1e2dd',15)
  for side in (-1,1):
   y=y0+.37 if side<0 else y1-.37
   for u in range(-4,5):box(xx+u*1.28,y,5.46,.084,.24,14.44,'95a1a2',27)
   box(xx+side*4.64,(y0+y1)/2,5.236,.19,y1-y0-.88,.114,'fcf2cc')
   for z in (7.4,11.35,15.3,18.68):box(xx,y,z,11.71,.276,.05,'afc0bd',27)
  for side in (-1,1):box(xx+side*5.82,y0+.35,.11,.47,1.29,5.49,'d1cebf',15)
 yDoor={44:-129.4,45:-129.5,46:-128.45,47:-126.5}[i]
 pad(center,yDoor-5.14,8.84,10.65,'b7ac9f',.158,28)
 # Keep actual plant footprints on the roof; separate intake and exhaust.
 roofhouse(center,-83,height+.02,10.32,8.8)
 for j in range(4):
  u=center-6+j*3.94
  if b.contains(rect(u-1.6,-121,u+1.6,-117)):plant(u,-119,height+.06)
 x=b.bounds[0]+12;y=-65
 for j in range(4):
  u=x+j*4.38
  if b.contains(rect(u-1.5,y-1.4,u+1.5,y+1.4)):
   cyl(u,y,height,.56,1.82,'97a6a8',27,10)
   cyl(u,y,height+1.82,.76,.28,'bec9c6',27,10)
 # End wall and elevated room at the stair landing.
 sy={44:-129.4,45:-129.5,46:-128.45,47:-126.5}[i]
 sx=center+10
 box(sx,sy+2.02,.1,6.68,5.82,22.52,'dbdcd7',15)
 box(sx,sy-.956,2.32,2.26,.17,18.38,'405865',3)
 for j in range(5):box(sx,sy-1.045,3.23+j*3.94,2.41,.17,.14,'aeb9b7',27)
 box(sx,sy+2,22.59,7.06,6.21,.24,'f1f0e8',15)
 sign(code,(sx-2.22,sy-.964),(1,0),1.62,1.78,17.37)


