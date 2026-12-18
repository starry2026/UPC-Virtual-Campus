from northcheck import *
from math import *
for label in ['荟萃苑 · 三层弧面与石材檐带','荟萃苑 · 餐厅字标','东门 · 珠江路侧门房','东门 · 校名石与铜字','东门 · 人行檐廊','求索园东南 · 物探81级景观石','求索园 · 能源报国@石大','工科楼A座南 · 蕴','室外健身区 · 田径场西侧','室外健身区 · 玉兰苑西侧']:
 p=geo(label)
 print(label,'min distance',round(p.distance(roads),2),'road overlap',round(p.intersection(roads).area,2))
 assert p.intersection(roads).area<.001
for q in [[(482,-151.6),(454.6,-148)],[(454.6,-199),(454.6,-148),(454.5,-56),(451.4,52),(450,101)]]:
 d=LineString(q).difference(roads)
 print('road discontinuity',d.length)
 assert d.length<.01
p=Player(world);p.goto(21)
for i in range(298):p.step(1/60,1,0,True,False)
print('East',p.x,p.y)
assert p.x<457
p.yaw=0;p.vx=p.vy=0
for i in range(1830):p.step(1/60,1,0,True,False)
print('turn right',p.x,p.y)
assert p.y>48
print('East OK')
