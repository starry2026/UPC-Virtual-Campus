from walk import *
w=World()
for x,y,X,Y in [(-29,-120.65,-54,-120.65),(-29,-50.33,-36.8,-50.33),(-113,-164,-113,-156),(-473,-138,-473,-132),(-386,-140,-386,-132),(-298,-139,-298,-131),(-207,-137,-207,-129),(221,-100,221,-126),(-449,-135,-449,-90),(-359,-135,-359,-90),(-272,-135,-272,-90)]:
 p=Player(w);p.x=x;p.y=y;p.z=w.surface(x,y)
 assert p.z<1,(x,y)
 p.yaw=atan2(X-x,Y-y)
 for j in range(800):
  p.step(1/60,1,0,True,False)
  if hypot(X-p.x,Y-p.y)<.16:break
 print(x,y,X,Y,round(p.x,2),round(p.y,2),'OK' if j<799 else 'BLOCKED')

