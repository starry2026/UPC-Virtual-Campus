# Additional sheltered entrances fitted to unobstructed ground-floor bays.
def annexes():
 plan=json.loads(Path('annex_plan.json').read_text('utf-8-sig'))
 views=json.loads(Path('data/doorviews.json').read_text('utf8'))
 for i,name,(x,y),(nx,ny) in plan:
  group(name+' · 侧门与门廊')
  a=atan2(nx,-ny);P,B=local(x,y,a)
  base=terrain(x,y)
  dorm=i in (1,71,41,42,43) or 17<=i<=33
  metal='315b59' if dorm and i not in (41,42,43) else '374f5e'
  rock='d4cbb6' if dorm else 'd8d8d0'
  z=base+.174
  # Recessed glass doors, open sheltered area in front, non-slip paved approach
  B(0,-1.94,base-.07,4.47,3.97,.257,'aaa8a2',28)
  B(0,-4.24,base+.026,3.72,.67,.128,'a5a49e',28)
  for j in range(6):
   B(0,-3.89+j*.061,z+.014,3.68,.025,.012,'66665f',27)
  B(0,-1.18,z+.018,3.87,.63,2.74,'293f47',3)
  glazed(B,3.44,1.541,z+.019,2.59,4,'9caaa9')
  for s in [-1,1]:
   B(s*1.991,-.81,base+.06,.38,1.86,2.91,rock,15)
   B(s*1.991,-.81,base+.08,.418,1.92,.45,'726e67',15)
   B(s*1.946,-1.76,base+1.37,.18,.076,.33,metal,27)
   B(s*1.946,-1.806,base+1.53,.124,.031,.106,'7dbab1',3)
   B(s*1.94,-3.3,z,.141,.141,2.64,metal,27)
   B(s*1.94,-3.3,z,.246,.246,.27,'878782',15)
   for j in range(4):B(s*1.991,-1.746,z+.65+.496*j,.374,.018,.014,'8f8d85',27)
   B(s*1.55,-1.737,z+2.34,.094,.084,.29,'ffebbc',27)
  B(0,-2.29,z+.016,2.38,.906,.021,'555b5b',0)
  for j in range(12):B(0,-2.645+j*.065,z+.038,2.32,.022,.004,'3e4446')
  canopy(B,4.69,3.61,base+2.94,metal)
  for j in range(-5,6):B(j*.39,-2.,base+3.119,.025,3.1,.037,'afbabb',27)
  B(0,-3.612,base+3.082,4.45,.163,.59,metal,27)
  label=name.replace('留学生与培训生综合楼','留培楼').replace('学生公寓','号楼').replace('号号','号')
  sign(label,P(0,-3.71),(cos(a),sin(a)),min(4.26,len(label)*.5+.23),.504,base+3.127)
  # Differentiated entry surrounds and pavements. Stay on the approach side of the nearest mapped road.
  if i in (3,4,12):
   for s in (-1,1):
    B(s*1.948,-3.254,z,.308,.318,2.76,'a67a5f',15)
    for k in range(10):B(s*1.948,-3.254,z+.22+k*.235,.321,.331,.022,'d3baa0',15)
    B(s*1.946,-3.465,z+1.67,.153,.118,.478,'fff1bb',27)
   for j in range(13):B((j-6)*.36,-2.95,base+3.19,.093,1.04,.1,'926e56',27)
  elif not dorm:
   for s in (-1,1):
    B(1.965*s,-3.25,z,.34,.32,2.78,rock,15)
    B(1.965*s,-3.423,z+.41,.161,.052,1.91,'658a8f',3)
    B(1.965*s,-3.24,z,.384,.37,.39,'687575',15)
    for k in range(6):B(2.36*s,-1.56+k*.251,z,.057,.078,2.63,'a2a29b',27)
   B(0,-3.58,base+3.688,4.92,.32,.105,'dedfdb',15)
  elif i in (41,42,43,71,1):
   for s in (-1,1):
    B(s*1.965,-3.188,z,.274,.548,2.77,'e8e5dc',15)
    B(s*1.965,-3.49,z+.265,.179,.07,2.21,'4f595d',27)
   B(0,-3.54,base+3.676,4.75,.36,.099,'adb6b8',27)
  else:
   for s in (-1,1):
    B(s*1.94,-3.3,z,.22,.22,.96,'938979',15)
    B(s*1.94,-3.3,z+.96,.267,.267,.11,'c2b9a6',15)
    for j in range(3):B(s*1.92,-1.9-j*.36,z+.058,.048,.061,2.65,metal,27)
  for j in range(9):
   d=4.55+j*.37
   cx,cy=P(0,-d)
   if any(LineString(c).distance(Point(cx,cy))<w*.5+.22 for c,w in lanes):break
   for left,right in ((-1.25,-1.07),(-1.07,1.07),(1.07,1.25)):
    pts=[P(u,-v) for u,v in ((left,d+.37),(right,d+.37),(right,d),(left,d))]
    face([(a,b,terrain(a,b)+.146) for a,b in pts],'c1b6a7' if left==-1.07 else '87827b',28)
  q=P(0,-7.45)
  views.append((label+'侧门',x,y,*q,base+1.65,degrees(atan2(-nx,-ny))%360,round(degrees(atan2(base+.21-terrain(*q),5.1))-1,2)))
 Path('data/doorviews.json').write_text(json.dumps(views,ensure_ascii=False),'utf8')
annexes()
# Explicit glazed exits at the two ends of each enclosed elevated student link.
def skybridge_exits():
 for i,k in [(17,18),(20,19),(22,21),(24,23)]:
  top=sv.blocks[i][1];bottom=sv.blocks[k][1];x=top.bounds[2]-8.2
  y1=bottom.bounds[1]+20.1;y2=top.bounds[1]+1.1
  for y,rot in ((y1+.34,pi),(y2-.34,0)):
   P,B=local(x,y,rot)
   B(0,0,4.932,3.29,.142,2.55,'263b42',3)
   glazed(B,2.5,.107,4.94,2.39,2)
   for side in (-1,1):B(side*1.46,-.08,4.94,.31,.31,2.54,'e7e5d8',15)
   B(0,-.17,7.22,.47,.064,.136,'398f69',27)
  for y in np.arange(y1+1.7,y2,3.5):box(x,y,7.414,.63,.245,.065,'fbf0c5',27)
group('宿舍连廊 · 玻璃门与过梁')
skybridge_exits()

