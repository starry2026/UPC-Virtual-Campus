from walk import *
import json
from shapely.geometry import LineString
import survey
w=World()
def walkroute(co):
 p=Player(w);p.x,p.y=co[0];p.z=w.surface(p.x,p.y);p.eye=p.z+1.65
 if p.z>85:return False,co[0]
 for a,b in co[1:]+co[-2::-1]:
  p.vx=p.vy=0
  for k in range(int(40*hypot(p.x-a,p.y-b)+80)):
   if hypot(a-p.x,b-p.y)<.093:break
   p.yaw=atan2(a-p.x,b-p.y);p.step(1/60,1,0,False,False)
  else:return False,(round(p.x,2),round(p.y,2))
 return True,None
tests=[]
def add(name,*points):
 ok,where=walkroute(list(points))
 if not ok:print(name,'blocked',where,points[-1])
 tests.append([name,ok,points,where])
for f in ['entrypoints','labaccess','sideaccess']:
 for n,(x,y),(a,b) in json.load(open(f+'.json',encoding='utf8')):
  d=hypot(a-x,b-y)
  if type(n)==int:n='附属建筑 '+str(n+1)+' '+survey.blocks[n][0]
  r=1.08 if f=='sideaccess' else 1.52 if f=='labaccess' else 1.98 if n in ('后勤服务大厅','体测中心','国际交流及会议中心','校医院','学苑餐厅','南堂','玉兰苑餐厅','基础实验楼','基础实验楼 D 区','19号学生公寓','18号学生公寓') else 1.31
  add(n,(a,b),(x+(a-x)*r/d,y+(b-y)*r/d))
for idx,name,pt,n in json.load(open('annex_plan.json',encoding='utf8')):
 x,y=pt;u,v=n
 add(name+'侧门',(x+7.45*u,y+7.45*v),(x+2.28*u,y+2.28*v))
for name,x,y,r in [('体育馆',-292.5,642,43),('训练馆',-352,566,21.3)]:
 for k,side in enumerate('东北西南'):
  a=k*pi/2
  add(name+side,(x+(r+12)*cos(a)-2*sin(a),y+(r+12)*sin(a)+2*cos(a)),(x+(r+1.39)*cos(a)-2*sin(a),y+(r+1.39)*sin(a)+2*cos(a)))
for t,a in [(10,-.48),(31,-.58),(53,-.76)]:
 p=LineString([(-366,677),(-355,698),(-335,719)]).interpolate(t)
 add('游泳馆 '+str(t),*[(p.x-j*cos(a),p.y-j*sin(a)) for j in (8,5.9)])
add('南门',(-11.58,-211.3),(-11.58,-166))
add('北门',(274.5,687),(275,656),(275,634),(274,618),(282.5,592),(282.5,584))
add('东门',(487.6,-150),(465,-147.28),(454.54,-146.21),(454.54,-95),(454.34,-56),(452,2))
add('西北门',(-191.7,747.7),(-201,731),(-205,723.3),(-213,718),(-219,699),(-219,685),(-213,670))
add('南教楼西门',(19,78),(37.8,78))
add('总馆南门',(-58,278),(-58,302.93))
add('总馆广场',(-10,356),(-10,391.16))
add('东馆西门',(282,204),(340,204))
add('文理楼西门',(17,-145.5),(43.8,-145.5))
add('讲堂群北门',(287.5,604),(287.5,584))
add('唐岛湾餐厅西门',(166,34.8),(185,34.8))
add('唐岛湾餐厅东南楼梯',(264.03,22.6),(264.04,37.9),(260.02,37.9),(260.02,29.32),(253,29.32),(253,33.16),(220,33.16),(196,33.16))
add('荟萃苑二层',(-276,154),(-276,176.95))
add('荟萃苑三层',(-270,154),(-270,183.14))
add('研二便利店',(276.33,25.46),(285.79,25.46))
print('roundtrip',sum(r[1]for r in tests),len(tests))
Path('entrance_results.json').write_text(json.dumps(tests,ensure_ascii=False),'utf8')

