# Dimensions are in model metres. No global random draws in this module.
def residenceWall(k,L,n,dx,dy,fl,dz,c,door,B,Q,pt):
 grad=k in (41,42,43); twin=k in (1,71)
 north=dx<-.65
 long=abs(dx)>.6 and L>30
 h=fl*dz
 milk='f2f0e7';green='397267';iron='506061';sash='bec9c5'
 if grad:
  milk='e6edf0'
  graphite='626971'
  steel='36474a'
 if twin and dy<-.95 and pt(L/2,0)[0]<-215:return
 if twin and abs(pt(L/2,0)[0]+124.6)<.75 and abs(dx)<.1 and pt(L/2,0)[1]>120:return
 if k==1 and abs(pt(L/2,0)[0]+124.6)<1 and 26<L<33:
  for a in (-1,1):
   B(L/2+a*(L/2-1.13),.28,0,2.33,.73,h+.61,milk,15)
  B(L/2,.24,.02,L,.61,3.08,'565e62',3)
  B(L/2,.43,3.1,L,.91,.55,milk,15)
 if grad and not long and L<25:
  B(L*.5,.085,0,L,.19,h+.15,milk,15)
  for j in range(fl):
   Q(.51*L,.21,j*dz+.84,1.35,1.58,'485e69',3)
   Q(.51*L,.23,j*dz+1.6,1.36,.049,sash)
  return
 if not long and not grad and not twin and abs(dy)>.8 and L<25 and door is None:
  Q(L*.5,.03,.03,L,3,'426e67')
  B(L*.5,.1,h-1.65,L,.35,1.96,milk,15)
  B(L*.66,.13,.02,2.68,.34,h+.8,milk,15)
  for j in range(fl):
   Q(L*.66,.34,j*dz+.64,1.57,1.74,'385463',3)
   Q(L*.66,.36,j*dz+1.39,1.58,.06,sash)
  return
 n=max(1,round(L/(3.55 if grad else 3.67)))
 step=L/n
 if not grad and not twin:Q(L/2,.033,.025,L,3.1,'487069')
 if twin and not long and abs(dy)>.75:
  B(L/2,.09,h-2.83,L,.36,3.19,milk,15)
  for f in (.05,.94): B(L*f,.14,0,1.35,.45,h+.44,milk,15)
 if long:
  B(L/2,.16,h-.42,L+.12,.65,.74,milk,15)
  B(L/2,.3,h+.36,L+.16,.88,.16,'babdb4',27)
  if not grad:
   B(L/2,.12,h-2.64,L,.39,2.29,milk,15)
   B(L/2,.69,h-.2,L+.1,1.62,.11,'43776c',27)
  else:
   B(L/2,.13,h-1.15,L,.34,.72,milk,15)
   B(L/2,.11,.02,L,.29,.72,graphite,15)
 # Stairwell and balcony positions along each elevation
 for i in range(n):
  t=step*(i+.5); f=t/L
  near=door is not None and abs(t-door)<3.35
  riser=long and not near and ((grad and abs(f-.5)<.026) or (not grad and n>=14 and i in (n//4,3*n//4)))
  if riser:
   B(t,.49,.04,step+.62,1.1,h+1.04,steel if grad else milk,15)
   B(t,1.09,.58,step-.48,.13,h-.88,'395355' if grad else '374e55',3)
   for a in (-1,1):B(t+a*(step/2-.2),1.17,.14,.19,.24,h+.61,steel if grad else 'e5e0d4',15)
   for j in range(fl):Q(t,1.18,j*dz+.76,step-.31,.23,steel if grad else milk)
   B(t,-1.76,h+.48,step+1.04,6.12,1.97,milk if grad else 'e5e3dc',15)
   B(t,-1.76,h+2.45,step+1.25,6.22,.21,'889392')
   if not grad:
    B(t,1.39,h-.08,step+.46,.37,2.45,'629494',3)
    for j in range(5):B(t+(j-2)*step*.252,1.61,h-.08,.074,.11,2.47,green,27)
    B(t,1.4,h+2.39,step+.8,1,.19,green,27)
   continue
  openBay=long and (not grad or f<.161 or .5<f<.676 or not north and i%6 in (0,1))
  if twin and long and not near and i%4==0:
   B(t-step*.5,.63,0,.94,1.37,h-.11,'e9754a',15)
  # Painted grey panels with a white inset and a continuous light upper storey.
  zone=grad and long and (.16<=f<.453 or .705<=f<.948)
  inset=zone and (.31<f<.427 or .72<f<.837)
  if grad and openBay:B(t,.136,.09,step+.014,.34,h-.2,milk,15)
  if zone:
   for row in range(1,fl-1):
    if inset and 2<=row<fl-3:continue
    Q(t,.319 if openBay else .064,row*dz,step+.001,dz,graphite,15)
  if not near and long and (i%2==0 or grad and openBay):
   if zone:
    for row in range(fl):
     tone=graphite if 1<=row<fl-1 and not (inset and 2<=row<fl-3) else milk
     B(t-step*.5,.55,row*dz+.004,.27,1.14,dz-.008,tone,15)
   else:B(t-step*.5,.55,.12,.27 if grad else .41,1.14,h-.24,milk if grad or (i%6==0 and not twin) else c,15)
  for j in range(fl):
   if near and (not j or abs(t-door)<2.1):continue
   zz=dz*j
   bal=openBay and j>0
   w=step*(.72 if bal else .52 if grad else .57)
   z=zz+(.27 if bal else .87);wh=2.35 if bal else 1.65
   d=.354 if grad and openBay else .112
   if j==fl-1 and long and not grad:d=.37
   Q(t,d,z-.076,w+.17,wh+.152,'bebdb3')
   Q(t,d+.034,z,w,wh,('365160','415662','334957','4d6269')[(j+3*i+k)%4],3)
   Q(t,d+.067,z+.68*wh,w,.056,sash)
   Q(t-w*.065,d+.069,z,.064,wh,sash)
   if bal:
    B(t,.57,zz-.06,step+.009,1.32,.175,graphite if zone and j<fl-1 and not (inset and 2<=j<fl-3) else milk if grad or j==fl-1 else 'c9c3b8',15)
    # Full-height inward balcony door and fixed glazing, sill, gasket and handle.
    sx=t-w*.275
    Q(sx,d+.079,zz+.185,w*.392,2.302,'3c535d' if (i+j)%3 else '556973',3)
    for side in (-1,1):Q(sx+side*w*.196,d+.094,zz+.171,.059,2.38,'dcded8',27)
    Q(sx,d+.095,zz+.23,w*.397,.096,sash,27)
    Q(sx,d+.093,zz+1.047,w*.397,.064,sash,27)
    Q(sx+w*.105,d+.121,zz+1.17,.155,.049,'e5e2cf',27)
    Q(t,1.202,zz+.204,step-.19,.68,'496069' if grad else '41616a',3)
    Q(t,1.247,zz+.197,step-.08,.083,'d4d3c9',27)
    for m in (-.452,.452):Q(t+step*m,1.248,zz+.21,.066,.78,'d7d6cd',27)
    if k in (23,24,71) and j==1:
     B(t,.905,zz-.257,step+.011,1.86,.095,'acbbbc',27)
     B(t,1.813,zz-.354,step+.013,.087,.176,'506c71',27)
     for m in (-.38,.38):B(t+step*m,.923,zz-.369,.067,1.789,.124,'5e7374',27)
    if i%5==2:
     Q(t-step*.45,1.287,zz+.021,.085,dz-.033,'a1aaa6',27)
     for hh in (.23,2.17):Q(t-step*.45,1.296,zz+hh,.142,.054,'636c69',27)
    for v in (.36,.58,.81):Q(t,1.225,zz+v,step-.16,.029,'909694')
    if not grad:
     for m in (-.34,-.17,0,.17,.34):Q(t+step*m,1.242,zz+.23,.038,.74,'bdc3bb')
    B(t,1.2,zz+.97,step,.089,.085,'aab3b1',27)
    if (i+j*3)%5==1:B(t+step*.33,.76,zz+.21,.81,.48,.62,'dedbd0',15)
   elif grad and j>0 and step>3.1:
    B(t+step*.363,.32,zz+.87,.76,.64,.59,'dad9d1',15)
    Q(t+step*.363,.672,zz+.96,.59,.41,'939994')
   else:
    B(t,d+.045,z-.129,w+.26,.276,.096,'dbd6ca',15)
    if j>0 and long:
     B(t,d+.046,z+wh+.05,w+.17,.22,.066,'d1cdc4',15)
     if i%4==0 and j>0:
      B(t+w*.5+.39,d+.23,z+.08,.66,.46,.53,'c1c5be',27)
      for slit in range(4):Q(t+w*.5+.39,d+.47,z+.137+slit*.106,.536,.048,'5d696b',27)
 if long and not grad:
  for i in range(1,n-1,5):
   B(i*step,-2.25,h+.64,step*1.54,2.97,.31,'616a6e',27)
   for j in (-1,0,1):B(i*step+j*step*.49,-2.25,h+.95,.054,3,.07,'bac4bb',27)
def twinEnd(idx,b,h):
 # Build directly on the west edge rather than the bounding rectangle
 v=outline(b)
 a,d=min(zip(v,np.roll(v,-1,axis=0)),key=lambda pair:(pair[0][0]+pair[1][0])/2)
 if a[1]<d[1]:a,d=d,a
 X,Y=d-a;L=hypot(X,Y);u=X/L;v=Y/L
 p,B=local(*(a+d)*.5,atan2(v,u))
 B(0,-.25,0,L,.59,h+.24,'efefe9',15)
 for j in range(1,8):B(0,-.561,3.29*j,L,.04,.049,'b0b0a8')
 for s in (-1,1):B(s*(L/2-.9),-.61,0,1.95,.58,h-2.32,'e16d44',15)
 B(0,-.65,h-4.08,L,.65,1.95,'e16d44',15)
 B(0,-.74,.04,5.48,1.32,h+1.91,'faf8ef',15)
 for j in range(1,8):
  B(0,-1.45,.74+j*3.29,1.95,.14,2.18,'425e63',3)
  B(0,-1.55,1.73+j*3.29,1.97,.075,.084,'a6b6b0',27)
  B(0,-1.55,.74+j*3.29,.079,.075,2.2,'9da8a4',27)
 sign('18号' if idx==71 else '19号',p(-L*.283,-.63),(u,v),2.86,1.37,17.09)
 B(0,2.29,h+.49,5.7,7.18,1.36,'f5f2e9',15)
 B(0,2.29,h+1.93,5.89,7.4,.12,'b2b4ab',27)
 return np.array(p(0,-1.46)),(u,v)
def dormBridges():
 # Paired corridors at the inner ends of the western residence courts.
 for j,(i,k) in enumerate([(17,18),(20,19),(22,21),(24,23)]):
  group('%d、%d号公寓 · 过街长廊'%(10+2*j,11+2*j))
  top=sv.blocks[i][1];lower=sv.blocks[k][1]
  x=top.bounds[2]-8.2
  y1=lower.bounds[1]+20.1;y2=top.bounds[1]+1.1
  mid=(y1+y2)*.5;span=y2-y1
  box(x,mid,4.62,3.65,span,.32,'e1dfd5',15)
  face([(x-1.82,y1,4.62),(x-1.82,y2,4.62),(x+1.82,y2,4.62),(x+1.82,y1,4.62)],'b5b2ab',15)
  for side in (-1,1):
   xx=x+side*1.66
   box(xx,mid,4.92,.21,span,.71,'efe9d7',15)
   box(xx,mid,5.61,.14,span,1.91,'598082',3)
   for yy in np.linspace(y1,y2,15):box(xx,yy,5.46,.23,.094,2.25,'e8eee9',27)
   box(xx,mid,6.92,.231,span,.088,'b0beba',27)
  box(x,mid,7.48,3.95,span,.29,'e6e1d5',15)
  box(x,mid,7.77,3.71,span,.085,'718786',27)

