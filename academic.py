# Tangdao Bay main library and south teaching building. x east, y towards library.
def academicDetail():
 saved=random.getstate()
 random.seed(7316)
 stone='e5e1d6';white='f0eee6';dark='37464a';sash='778989';glass='3c5965';ledge='b5b6af';steel='a6aeac'
 def word(P,B,label,y,z,width,height,col,vertical=False):
  # Raised lettering on a facade, including the cast shadow of the strokes
  font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',52)
  l,t,r,b=font.getbbox(label)
  im=Image.new('L',(r-l+4,b-t+4))
  ImageDraw.Draw(im).text((2-l,2-t),label,font=font,fill=255)
  M=np.asarray(im)
  if vertical:M=np.rot90(M,-1)
  h,w=M.shape
  for j,line in enumerate(M):
   limits=np.flatnonzero(np.diff(np.r_[0,(line>105).astype(int),0]))
   for a,e in zip(limits[::2],limits[1::2]):
    B(((a+e)*.5/w-.5)*width,-y,z+height*(1-(j+1)/h),width*(e-a)/w,.063,height/h*1.03,col,0)
 def doors(x,y,angle,w,count,base,head):
  P,B=local(x,y,angle)
  B(0,0,base,w,.24,head-base,glass,3)
  gap=w/count
  for i in range(count):
   u=gap*(i+.5)-w/2
   for a in (-1,1):
    B(u+a*gap*.25,-.164,base+.06,gap*.5-.072,.07,2.65,'25404b',3)
    B(u+a*.17,-.28,base+.85,.048,.067,1.13,'d1c7aa',27)
    for h0 in (.93,1.89):B(u+a*.17,-.23,base+h0,.047,.14,.046,steel,27)
   B(u,-.205,base,.054,.072,2.78,sash,27)
   B(u,-.21,base+1.36,gap-.09,.049,.114,'517780',27)
   B(u,-.22,base+.01,gap-.08,.045,.12,steel,27)
  for u in np.linspace(-w/2,w/2,count+1):B(u,-.174,base,.116,.218,head-base,steel,27)
  for h0 in (base+2.73,head-.1):B(0,-.172,h0,w+.16,.23,.14,steel,27)
  for a in (-1,1):B(a*(w/2+.29),-.12,.16,.51,.73,head-.14,stone,15)
 def approach(x,y,angle,w,z=.15):
  P,B=local(x,y,angle)
  B(0,-.85,z,w,1.85,.42,'bfbab0',15)
  for j in range(4):
   d=3.22-j*.39
   B(0,-d,z,w,.399,(j+1)*.105,'b6b0a6',15)
   B(0,-d-.175,z+(j+1)*.105,w,.046,.013,'736e66',27)
  for u in (-w/2+.34,w/2-.34):
   for d,h in [(3.24,.12),(1.96,.42),(.65,.42)]:cyl(*P(u,-d),z+h,.039,.9,steel,27,9)
   for h in (.49,.9):
    tube((*P(u,-3.43),z+h+.08),(*P(u,-1.96),z+h+.42),.041,steel,27,9)
    tube((*P(u,-1.96),z+h+.42),(*P(u,-.65),z+h+.42),.041,steel,27,9)
  for a in (-1,1):
   u=a*(w*.5+1.37)
   B(u,-2,z,1.85,2.21,.44,'888683',15)
   B(u,-2,z+.44,1.98,2.36,.087,'c7c0b4',15)
   for j in range(3):ball(*P(u,-1.38-.6*j),z+.68,.92,.6,.55,'486539',4,8,.12)
 group('图书馆总馆 · 南门和阅览翼')
 # The south end and glazed side of the low western wing
 for x0,a in [(-45.5,1),(-70.5,-1)]:
  for j in range(6):
   z=4.2*j
   box(x0+a*.53,349,z+.21,.36,87.8,.85,'646f71',27)
   box(x0+a*.52,349,z+1.09,.22,87.8,3.02,glass,3)
   box(x0+a*.78,349,z+1.03,.39,87.83,.12,steel,27)
   box(x0+a*.71,349,z+3.45,.09,87.85,.08,sash,27)
  for j in range(65):
   y=305.38+j*1.36
   box(x0+a*.73,y,.19,.21,.081,25.28,sash,27)
   if j%8==0:box(x0+a*.88,y,0,.68,.59,26.45,stone,15)
  box(x0+a*.79,349,25.47,1.57,88.64,.65,white,15)
 for j in range(1,6):
  z=j*4.18
  box(-58,304.48,z+.13,23,.34,3.87,glass,3)
  box(-58,304.17,z,23.8,.49,.9,'58676d',27)
  box(-58,304.04,z+.91,23.95,.65,.137,steel,27)
  box(-58,304.14,z+3.25,23.95,.13,.076,sash,27)
 for j in range(17):box(-69.2+j*1.4,304.05,4.33,.076,.33,21.15,sash,27)
 for a in (-1,1):
  box(-58+11.41*a,304.2,.08,1.82,2.04,26.47,stone,15)
  box(-58+a*8.64,303.91,.16,.73,1.26,24.47,white,15)
 box(-58,303.98,25.16,26,2.73,1.37,stone,15)
 box(-58,302.28,4.59,21,5.74,.52,stone,15)
 box(-58,299.39,4.86,21.21,.24,.84,'545e60',27)
 for x in (-66.6,-49.4):box(x,300.25,.16,.56,.57,4.5,white,15)
 for j in range(16):box(-67.6+j*1.28,301.8,4.46,.082,4.95,.14,'987f63',27)
 P,B=local(-58,299.22)
 word(P,B,'图书馆',.02,4.96,3.85,.66,'eddbac')
 doors(-58,303.83,0,11.64,4,.57,4.45)
 approach(-58,303.53,0,13.6)
 pad(-58,296.82,17,7.62,'c5b7a5',.163,28)
 group('图书馆总馆 · 广场弧廊')
 # Curved edge follows the projected base of the tower.
 edge=[(-44,371),(-36,374.6),(-23,380.0),(-14.8,380.51),(-4.65,381.14),(1,382.6),(5,384.32),(9.6,388.7),(14,390.8),(22,390.6)]
 for j,((x,y),(X,Y)) in enumerate(zip(edge,edge[1:])):
  q=[(x,y),(X,Y),(X,394.6),(x,394.6)]
  face([(*p,6.45)for p in q],'8e9490',14)
  face([(*p,5.68)for p in q[::-1]],'d8d0be',15)
  for z,w,h,c in [(5.62,.37,.14,'817b70'),(5.76,.32,.83,stone),(6.59,.39,.11,white)]:
   rib((x,y),(X,Y),z,w,h,c,15)
  n=1 if j==3 else max(1,round(hypot(X-x,Y-y)/5.8))
  for t in np.arange(n)/n:
   u=x+(X-x)*t;v=y+(Y-y)*t
   cyl(u,v+.62,.15,.36,5.54,stone,15,16)
   cyl(u,v+.62,.15,.41,.44,'868582',15,16)
   cyl(u,v+.62,5.33,.464,.32,ledge,27,16)
  for t in np.arange(.5,n*4)/float(n*4):
   u=x+(X-x)*t;v=y+(Y-y)*t
   box(u,(v+393)/2,5.55,.096,393-v,.14,'a69a84',27)
   box(u,v+1.83,5.5,.41,.37,.064,'fff4da')
 for j in range(43):
  x=-43.4+j*1.2
  box(x,392.39,.15,.075,.19,5.45,sash,27)
 for z in (1.14,3.34,4.69):box(-18.2,392.42,z,50.8,.17,.087,steel,27)
 doors(-10,392.03,0,13.1,5,.57,4.87)
 approach(-10,391.73,0,15)
 box(-10,391.55,4.32,15.8,.53,1.02,'475558',27)
 word(*local(-10,391.23),'行政中心',.02,4.5,5.35,.69,'e1d7bb')
 group('图书馆总馆 · 塔楼幕墙和双圆顶')
 for y,a in [(392.5,-1),(425.3,1)]:
  for j in range(11):
   z=3.79+3.9*j
   box(-19,y+a*.06,z,58.98,.32,.255,'c8cbc6',27)
   if j<10:box(-19,y+a*.06,z+2.89,58.98,.23,.07,'91a1a1',27)
  for i in range(43):
   x=-49+i*59.5/42
   box(x,y+a*.27,6.48,.47 if i%6==0 else .073,.32,36.51,stone if i%6==0 else sash,27)
 for j in range(16):
  box(48.67,409,j*3.88,.38,32,.23,'c0c6c3',27)
  box(28,425.23,j*3.88,41,.38,.23,'c0c6c3',27)
 for j in range(22):box(48.88,393.3+j*1.48,.17,.19,.093,62,steel,27)
 for j in range(28):box(8+j*1.48,425.39,.19,.086,.18,62,steel,27)
 for y in (395,404,417,423):box(48.79,y,0,1.21,.7,62.96,stone,15)
 for x in (10.9,16.8,21.31,41.92,47.77):
  box(x,392.21,6.75,.29,.5,55.05,'bac4c3',27)
 for j in range(48):
  t=tau*j/48
  cyl(12.26*cos(t),410+12.26*sin(t),43,.068,18.44,sash,27,7)
 for x in (-36,-14):
  for j in range(64):
   a=tau*j/64;b=tau*(j+1)/64
   for z in (61.08,62.9):rib((x+9.5*cos(a),409+9.5*sin(a)),(x+9.5*cos(b),409+9.5*sin(b)),z,.15,.16,'a3aaa4',27)
   if j%4==0:cyl(x+9.48*cos(a),409+9.48*sin(a),61,.058,2.03,steel,27,6)
 for x in range(-49,49,3):box(x,392.43,61.1,.054,.21,2.78,'aaa99f',27)
 box(-1,392.32,63.92,100.41,.66,.18,white,15)
 for x in [-38,-16]:
  box(x,410,43.05,12,6,.49,'a0927a',15)
  for j in range(4):ball(x-4.2+j*2.83,410,44.2,1.8,2.16,1.36,'476539',4,8,.14)
 for j in range(6):
  x=14+5*j
  box(x,397.45,63.55,3.5,2.82,1.22,'b7bdb9',27)
  for dx in (-.84,.84):cyl(x+dx,397.45,64.77,.72,.09,'58686a',27,14)
 group('南教楼 · 西门与台阶')
 # Center the entry between the existing colonnade bays
 P,B=local(38.52,78,-pi/2)
 doors(38.52,78,-pi/2,9.68,4,.57,4.24)
 approach(38.23,78,-pi/2,11.45)
 pad(31.7,78,6.31,11.56,'c5b9a5',.17,28)
 for a in (-1,1):
  B(6.32*a,-2.56,.19,.66,.71,4.4,stone,15)
  B(6.32*a,-2.56,.16,.83,.87,.34,'7a7f76',15)
  B(5.17*a,-.56,1.42,.62,.13,.88,'23586b',27)
 B(0,-2.12,4.34,14.68,4.56,.22,'627275',27)
 B(0,-4.43,4.36,14.83,.31,1.09,'d7d4c9',15)
 for j in range(36):B(-6.91+.395*j,-2.2,4.223,.093,4.04,.136,'846950',27)
 for j in range(5):B((j-2)*2.54,-2.87,4.18,.44,.45,.07,'fff5d6')
 word(P,B,'南教楼',4.63,4.53,3.62,.79,'33484b')
 for yy in (62.9,93.1):
  for j in range(6):
   y=yy+(j-2.5)*1.55
   box(38.71,y,.29,.12,.082,4.21,steel,27)
   box(38.65,y,1.12,.1,1.56,.095,sash,27)
 for j in range(4):
  for a in (-1,1):box(31.45,78+a*(6.58+j*.53),.11,5.56,.21,.15,'b9aa94',15)
 # Recessed stone window surround above the west podium
 for y in [55.24,100.24]:
  box(45.07,y,10.31,1.36,1.88,14.01,stone,15)
 for z in (11.62,14.26,17.87,18.39):
  box(45.38,77.98,z,.77,44,.16,'a8b2ae',27)
 for j in range(17):
  y=58.25+j*2.43
  box(45.42,y,11.34,.29,.074,6.54,'9daaa7',27)
  box(45.31,y,19.77,.16,.073,2.84,'a3acab',27)
 # Corner name: keep the original vertical Chinese letters
 word(*local(49.39,43.02,-pi/2),'South Teaching Building',.068,17.07,.48,6.57,'525d52',True)
 group('南教楼 · 教室窗框与东西立面')
 for y,a in [(42.5,-1),(116.5,1)]:
  for j in range(5):
   z=j*4
   for i in range(14):
    x=54+6*i
    if any(abs(x-k)<3.9 for k in (63,86,113,136)) or (y>100 and abs(x-95)<4):continue
    for d in (-1,1):
     xx=x+3+1.38*d
     box(xx,y+a*.35,z+2.63,2.47,.104,.071,steel,27)
     box(xx,y+a*.34,z+.95,.063,.12,2.46,sash,27)
     box(xx,y+a*.41,z+.82,2.67,.39,.115,ledge,15)
   box(95,y+a*.47,z+3.76,87.83,.68,.19,stone,15)
  for j in range(43):
   x=52.24+2.04*j
   box(x,y+a*.365,21.01,.112,.24,2.82,steel,27)
  for z in (20.85,23.74):box(95,y+a*.38,z,87.23,.46,.17,ledge,27)
  for x in [54.6,72,99,126.8,138.3]:
   cyl(x,y+a*.86,.17,.088,19.91,'858b84',27,8)
   for z in (1.06,5.1,9.1,13.1,17.1):box(x,y+a*.5,z,.16,.83,.087,steel,27)
 for j in range(5):
  for y in np.arange(66.8,91.2,1.51):
   box(144.32,y,j*4+.39,.22,.075,3.64,sash,27)
  box(144.39,79,j*4+2.93,.19,25,.107,steel,27)
  box(144.4,79,j*4+.4,.57,25,.155,white,15)
 for j in range(4):
  box(144.46,67+j*8,.12,.63,.66,18.51,stone,15)
 # Courtyard: paved cloister, four planted quadrants and roof coping
 group('南教楼 · 内院与屋顶')
 pad(95,78.49,66,26,'c1b8a8',.164,28)
 for x in (78.6,111.4):
  for y in (73.43,83.57):
   box(x,y,.168,25.9,7.24,.28,'a9a696',15)
   box(x,y,.45,25.53,6.88,.046,'6b8849',4)
   for k in range(4):
    X=x-9.45+k*6.3
    cyl(X,y,.49,.107,3.38,'695744',0,7)
    for m in range(3):
     ball(X+.72*cos(m*2.1),y+.74*sin(m*2.1),3.53+m*.67,1.86,1.74,1.65,['557537','698338','83914a'][m],4,8,.14)
 for y in [66.82,90.21]:
  for j in range(11):box(64.75+j*6.05,y,.15,.38,.46,3.64,stone,15)
  box(95,y,3.78,66,2.83,.22,white,15)
 for y in (54,104):
  for x in (68,112):
   for j in range(3):
    u=x+j*3.5
    box(u,y-5.4,26.29,3,2.4,.97,'c6c6b9',27)
    for a in (-1,1):cyl(u+a*.74,y-5.4,27.26,.57,.12,'505d60',27,12)
   for a in (-1,1):tube((x-1.5,y-7+.25*a,26.57),(x+8.65,y-7+.25*a,26.57),.088,steel,27,8)
   for k in range(5):box(x+2*k,y-6.99,26.29,.12,1,.19,'8b8980',27)
 random.setstate(saved)
academicDetail()

