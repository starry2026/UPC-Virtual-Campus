from walk import *
w=World()
for offset in [0,1.8,-1.8]:
 p=Player(w);p.goto(13);p.y+=offset
 print('start',p.x,p.y,p.z)
 for d in (1,-1):
  for i in range(1200):
   z=p.z
   p.step(1/60,d,0,False,False)
   assert abs(z-p.z)<.27,(p.x,p.y,p.z,z)
   if d==1 and p.x>=340 or d==-1 and p.x<=282.2:break
  print('arrived',d,p.x,p.y,p.z,p.location())
  if d==1:assert p.x>=340 and '门厅' in p.location()
  else:assert p.x<=282.2
print('ENTRY OK')
