from walk import *
w=World()
p=Player(w)
def move(x,y,stop=False):
 for j in range(2500):
  dx=x-p.x;dy=y-p.y
  if hypot(dx,dy)<.16:break
  p.yaw=atan2(dx,dy)
  p.step(1/60,1,0,True,False)
 p.vx=p.vy=0
 print('Goal',x,y,'reached',round(p.x,2),round(p.y,2),round(p.z,2))
 assert stop or hypot(dx,dy)<.16
for i in range(len(SPOTS)):
 p.goto(i)
 print(i,p.location(),round(p.z,2));assert p.z<83.
p.goto(0)
move(-11.58,-28)
move(0,-18);move(0,-5)
move(0,0,True);assert p.y<-2.6
move(0,-17)
move(19,-17);move(19,130);move(6,136);move(6,230);move(14,240);move(14,408,True);assert 389<p.y<395
p.goto(1);move(43.8,-145.5);assert p.z>5
move(50,-145.5,True);assert p.x<44.5
move(19,-145.5);assert p.z<.3
p.goto(0);move(-32,-211.3);move(-32,shore(-32)+1);move(-32,-380,True);assert p.y>=shore(-32)
p.goto(0);move(32,-211.3);move(32,shore(32)+1);move(32,-380,True);assert p.y>=shore(32)
p.goto(7);move(-164,-380,True);assert p.y<shore(-164)-19
p.goto(0)
p.step(.04,0,0,False,True);assert p.vz>0
for _ in range(70):p.step(.016,0,0,False,False)
assert p.on
p.goto(8);move(-292.5,701);move(-292.5,686);assert p.z>4
p.goto(16);move(-276,154);move(-276,176.95);assert 3.9<p.z<4.1
move(-276,175.22);move(-270,175.22);move(-270,183.14);assert 7.76<p.z<8
move(-270,153);assert p.z<.3
p.goto(21);move(465,-147.28);move(454.54,-146.21);move(454.54,-95);move(454.34,-56);move(452,2);move(451,52);move(450,99)
move(452,2);move(454.5,-98);move(454.5,-148);move(454.5,-196)
p.goto(10);move(275,656);move(275,634);move(274,618);move(285,591)
p.goto(27);move(-201,731);move(-205,723.3);move(-213,718);move(-219,699);move(-219,685);move(-213,670)
for x0 in [-449,-359,-272,-282,-241,-169]:
 lo,hi=(-135,-90) if x0 in (-449,-359,-272) else (-33,47)
 for dy0 in np.arange(lo,hi,.4):
  assert w.surface(x0,dy0)<1,(x0,dy0)
print('OK')

