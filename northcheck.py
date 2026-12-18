import json,numpy as np,shapely as sh
from shapely.geometry import LineString,Point,box,Polygon
from shapely.ops import unary_union
from collections import Counter
from walk import *
a=np.load('world-source.npz');v=a['v'];f=a['f']
fp=json.load(open('footprints.json',encoding='utf8'))
roads=unary_union([LineString(q).buffer(w/2,cap_style='flat') for q,w in fp['lanes'] if w>5])
paths=unary_union([LineString(q).buffer(w/2,cap_style='flat') for q,w in fp['lanes']])
def geo(label):
 i=list(a['labels']).index(label);pts=v[f[a['starts'][i]:a['starts'][i+1]],:3]
 return sh.union_all(sh.polygons(pts[pts[:,:,2].max(1)>.2,:,:2]))
stair=geo('荟萃苑 · 室外楼梯')
body=geo('04 · 荟萃苑餐厅')
print('entrance set back',stair.distance(roads),body.distance(roads),'overlap',stair.intersection(roads).area,body.intersection(roads).area)
print('both to any path',stair.distance(paths),body.distance(paths))
for q in [[(275,686),(275,655),(273,631)],[(295,686),(294.8,655),(297,631)],[(-191,744),(-206.75,725.1),(-213,720),(-219,700)]]:
 assert LineString(q).difference(roads).length<.01
fields=fp['courts'];court=[box(x-w/2,y-h/2,x+w/2,y+h/2)for name,k,x,y,w,h in fields]
print('sports / road',sum(p.intersection(paths).area for p in court),'overlapping',sum(p.area for p in court)-unary_union(court).area)
for k in ('篮球','排球','网球'):print(k,dict(Counter(n for n,t,*_ in fields if t==k)))
assert Counter(n for n,t,*_ in fields if t=='篮球')=={'体育馆东侧':4,'讲堂群西侧':15,'研究生公寓南侧':3,'工科楼北侧':8}
assert sum(p.intersection(paths).area for p in court)<.001
assert stair.distance(roads)>2 and body.distance(roads)>.01
world=World()
for i in (10,27):
 p=Player(world);p.goto(i)
 print('spawn',p.x,p.y)
 for _ in range(360):p.step(1/60,1,0,True,False)
 print('forward 6s',round(p.x,2),round(p.y,2))
 assert p.y<(651 if i==10 else 720)
print('OK')
