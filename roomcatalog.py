"""Match campus doors to the original building registry. Distances are metres."""
from math import *
from pathlib import Path
import json,numpy as np
from shapely.geometry import Point
import survey
from walk import World
from relief import terrain
D=Path('data')/'inside';D.mkdir(parents=True,exist_ok=True)
def read(n):return json.loads(Path(n+'.json').read_text('utf-8-sig'))
def save(n,a):Path(n).write_text(json.dumps(a,ensure_ascii=False,separators=(',',':')),'utf8')
DORMS=[27,28,31,25,26,29,30,32,33,17,18,20,19,22,21,24,23,71,1,43,42,41]
CATS=['公寓','教学科研','图书与办公','餐饮与生活','体育场馆','校园配套']
LABEL={0:'文理楼',2:'南教楼',3:'荟萃苑餐厅',4:'玉兰苑餐厅',5:'图书馆总馆',6:'体育馆',7:'训练馆',8:'校医院',9:'唐岛湾餐厅',10:'工科实验楼 E 座',11:'留培楼',12:'学苑餐厅',13:'攀岩场服务房',14:'讲堂群',15:'南堂',16:'逸夫实验楼',34:'公寓东侧连廊 A',35:'公寓东侧连廊 B',36:'综合实验楼西区',37:'综合实验楼东区',38:'基础实验楼 D 区',39:'基础实验楼',40:'体测中心',48:'西区附房 A',49:'西区附房 B',50:'国际交流及会议中心',51:'会议中心北附楼',52:'南门西门房',53:'南门东门房',54:'北门西门房',55:'北门东门房',56:'北门东侧附房',57:'田径场北附房',58:'西北门门房',59:'唐岛湾餐厅北附楼',60:'东区门房',61:'小黄山附房',62:'换热站',63:'变电站',64:'东区运动场附房',65:'体育馆连接平台',66:'东门门房',67:'水源站',68:'西北运动区附房',69:'行政中心',70:'玉兰苑东附楼',72:'逸夫楼北侧附房',73:'田径场西附房',74:'游泳馆',75:'东区山地附房',76:'图书馆东馆',77:'研二楼便利店'}
LABEL.update({v:(str(i)+'号学生公寓' if i<=19 else '研究生公寓'+str(i-19)+'号楼')for i,v in enumerate(DORMS,1)})
LABEL.update({44+i:'工科实验楼 '+a+' 座'for i,a in enumerate('DCBA')})
FLOORS={0:6,1:8,2:6,3:3,4:3,5:8,6:1,7:3,8:4,9:2,10:20,11:16,12:2,14:3,15:5,16:5,34:5,35:5,36:5,37:5,38:7,39:5,40:2,41:9,42:7,43:7,44:5,45:5,46:5,47:5,50:12,62:2,63:2,69:16,71:8,76:3}
for i in range(17,34):FLOORS[i]=7 if i<=24 else 6
def usecase(k):
 if k in DORMS:return 'dorm',0
 if k in (34,35):return 'link',0
 if k in (0,2,14,15):return 'class',1
 if k in (36,37,38,39,44,45,46,47,10,16):return 'lab',1
 if k in (5,76):return 'library',2
 if k in (69,):return 'office',2
 if k in (50,):return 'meeting',2
 if k in (3,4,9,12):return 'dining',3
 if k in (8,):return 'clinic',3
 if k in (11,):return 'guest',3
 if k in (77,):return 'shop',3
 if k in (74,):return 'pool',4
 if k in (6,7):return 'gym',4
 if k in (40,65):return 'fitness',4
 if k in (52,53,54,55,58,60,66):return 'lodge',5
 if k in (62,63,67):return 'utility',5
 return 'annex',5
# Main residential wings are drawn independently from the mapped courtyard returns.
WINGS={1:(-219,65,-105,90),71:(-218,120,-124,144),27:(-142,349,-106,395),28:(-142,268,-106,317),31:(-142,189,-106,235),41:(290,62,444,85),42:(289,14,428,34),43:(292,-43,441,-21),5:(-70,306,15,427),0:(44,-165,148,-67),2:(39,44,145,116),6:(-335,599,-249,685),7:(-373,545,-331,587),9:(187,27,258,85),10:(193,-166,250,-129),16:(-168,-154,-40,-32),40:(-49,539,-33,683),65:(-344,587,-306,613),69:(14,396,49,426),76:(328,159,435,258),77:(285.7,22.,291,29),52:(-26.1,-194,-17.9,-186),53:(17.9,-194,26.1,-186),54:(253.4,649,267.6,658.5),55:(301.5,648,315.7,657.2),58:(-200,707.8,-190.1,715),66:(460.3,-139.5,463.1,-136.5),72:(-69.5,-31,-62.5,-23.6)}
for k in (18,19,21,23):
 x,y,u,v=survey.blocks[k][1].bounds;WINGS[k]=(x,y,u,y+20)
def height(k):
 if k in DORMS:return 3.29
 if k in (34,35):return 3.41
 if k==14:return 4.568
 if k==3:return 3.88
 if k in (4,12):return 4.52
 if k==9:return 5.41
 if k==11:return 3.36
 if k==5:return 4.16
 if k==6:return 19.76  # 17 m to the underside of the truss.
 if k==16:return 4.422
 if k==7:return 5.291
 if k==74:return 4.56
 if k==76:return 6.55
 if k==40:return 4.65
 if k in (52,53,54,55,58,60,66,67,73,75,72):return 3.45
 return 3.98
def catalog():
 W=World()
 visits=read('entrance_results');views=read('data/doorviews')
 buildings=[];doors=[]
 for k in range(78):
  kind,cat=usecase(k)
  outer=survey.blocks[k][1].bounds if k<76 else WINGS[k]
  x,y,u,v=WINGS.get(k,outer)
  X,Y=(x+u)*.5,(y+v)*.5
  h=height(k);z=terrain(X,Y)+.214
  if k in (34,35):z=3.85
  if k==76:z=3.79
  if k in (52,53):z=.42
  if k==65:z=3.82
  if k==69:z=.57
  if k in (6,7):z=.041+4.5*(43 if k==6 else 21.3)/44.
  if k==0:z=5.424
  if k==2:z=.57
  if k==9:z=.17
  if k==5:z=.57
  if k==3:z=.15
  angle=pi*.5 if v-y>u-x else 0.
  if k in (27,28,31):angle=pi/2
  if k==74:angle=.791
  if k in (54,55):angle=-.079
  if k==58:angle=-.66
  if k in (41,42,43):angle=-.034
  if k==66:angle=.035
  length=max(u-x,v-y);depth=min(u-x,v-y)
  if k==74:length,depth=66.,36.
  if k in (27,28,31):depth=17.7
  if k in (34,35):depth=7.88
  if k in (52,53,54,55,58,66):length,depth=u-x,v-y
  if k==77:length,depth=6.57,4.98
  # End rooms are kept behind the main wall line; individual terminal stair towers stay outside.
  mask=[min(x,outer[0])-3.7,min(y,outer[1])-3.7,max(u,outer[2])+3.7,max(v,outer[3])+3.7]
  if k==1:mask=[-223,61,-102,93]
  if k in (52,53,54,55,58,66):mask=[x-1.3,y-1.3,u+1.3,v+1.3]
  rec=dict(id=k,name=LABEL[k],group=cat,kind=kind,base=[X,Y,z,angle],mask=mask,span=[length,depth],h=h,floors=FLOORS.get(k,1),doors=[])
  if k==74:
   rec.update(floors=4,floorNames=['B3','B2','B1','1F']);rec['base'][2]-=3*h
  buildings.append(rec)
 def place(k,anchor,away,idx=-1,txt=None,offset=.66,floor=0,style=0,spawn=None,side=False):
  x,y=anchor;dx,dy=np.asarray(anchor)-np.asarray(away)
  ll=hypot(dx,dy);dx/=ll;dy/=ll
  reloc={24:.78,25:.78,26:.78,27:.742,28:.8,29:1.438,30:1.384,31:.78,32:1.38,33:.75,34:.75,101:.443,102:.443,103:.443,105:.218,108:.136,109:.153,110:.245,112:.302,113:.302,114:.089}
  offset+=reloc.get(len(doors),0.)
  x1=x-dx*offset;y1=y-dy*offset
  goal=buildings[k]['base'][2]+floor*buildings[k]['h']
  if spawn is not None:a,c=spawn
  elif idx>=0:a,c=visits[idx][2][-1]
  else:a,c=x1-dx*1.38,y1-dy*1.38
  candidates=[]
  for dist in [1.43,1.85,1.12,2.19,2.62,3.27,4.15,5.28,6.4,8.32,10.2,13.3]:
   for lat in [0.,.41,-.41,.85,-.85,1.37,-1.37,2.1,-2.1,3.15,-3.15]:
    X=x1-dx*dist+lat*dy;Y=y1-dy*dist-lat*dx
    z=W.surface(X,Y)
    if z>=86:continue
    sc0=abs(dist-1.64)+abs(lat)*1.82+abs(goal-z)*.53
    candidates.append((sc0,X,Y,z))
  if W.surface(a,c)<86:candidates.append((-.84,a,c,W.surface(a,c)))
  if not candidates:raise ValueError((k,anchor,away))
  cost,a,c,z=min(candidates)
  if k not in (34,35,65) and abs(goal-z)>.39:goal=z+.067
  rec=buildings[k]
  door=dict(id=len(doors),b=k,title=txt or rec['name'],world=[x1,y1,goal,atan2(-dx,dy)],out=[a,c,z,atan2(dx,dy)],floor=floor,style=style,side=bool(side),route=idx)
  # A separate approach keeps the camera clear of the existing vestibules on exit.
  shortlist=[]
  for dist in [4.68,3.76,5.52,2.98,2.53,1.97,1.31,6.72,8.91,10.31,12.54]:
   for lat in [0.,.53,-.53,1.,-1.,1.71,-1.71,2.43,-2.43,3.5,-3.5]:
    X=x1-dist*dx+lat*dy;Y=y1-dist*dy-lat*dx;Z=W.surface(X,Y)
    if Z>86 or any(W.surface(X+i,Y+j)>86 for i,j in ((0,.18),(0,-.18),(.18,0),(-.18,0))):continue
    shortlist.append((abs(dist-4.65)+abs(lat)*1.68+abs(z-Z),X,Y,Z,atan2(x1-X,y1-Y)))
  door['approach']=list(min(shortlist)[1:]) if shortlist else door['out']
  if k==66:
   u,v=x1+1.86,y1-3.68
   if W.surface(u,v)<84:door['approach']=[u,v,W.surface(u,v),atan2(x1-u,y1-v)]
  rec['doors'].append(len(doors));doors.append(door)
 main=read('entrypoints')
 ids=[11,14,*range(17,34),36,37,41,42,43,8,15,12,50,39,1,71,4,71,38,40]
 assert len(ids)==len(main)
 for i,(k,(title,pt,to)) in enumerate(zip(ids,main)):
  place(k,pt,to,i,txt=title if i==32 else None,offset=.71 if k not in (71,1)else .13,style=1 if k in DORMS else 0,side=i==32)
 for i,(k,(name,pt,to)) in enumerate(zip((44,45,46,47,10,16,16,16),read('labaccess'))):
  place(k,pt,to,i+35,txt=LABEL[k] if i!=7 else name,offset=.84,side=i>=6)
 for i,(k,pt,to) in enumerate(read('sideaccess')):place(k,pt,to,i+43,offset=.48,style=2)
 for i,(k,name,(x,y),(dx,dy)) in enumerate(read('annex_plan')):
  place(k,(x,y),(x+dx,y+dy),60+i,txt=LABEL[k]+'侧门',offset=1.6,style=1,side=True)
 for j,(k,x,y,r)in enumerate(((6,-292.5,642,43),(7,-352,566,21.3))):
  for i,label in enumerate('东北西南'):
   a=i*pi/2;u=cos(a);v=sin(a)
   place(k,(x+u*r-2*v,y+v*r+2*u),(x+u*(r+3)-2*v,y+v*(r+3)+2*u),93+4*j+i,LABEL[k]+label+'门',.84,side=i!=(0 if j==0 else 3))
 for i in range(3):
  x,y=visits[101+i][2][-1];u,v=visits[101+i][2][0]
  vec=np.array([x-u,y-v]);vec/=np.linalg.norm(vec)
  place(74,(x+vec[0]*1.17,y+vec[1]*1.17),(u,v),101+i,'游泳馆 · '+'西中东'[i]+'门',.29,side=i!=1,floor=3)
 for r,k,x,y,s,t in [(108,2,38.32,78,36,78),(109,5,-58,303.84,-58,295),(110,5,-10,391.84,-10,385),(111,76,341.2,204,334,204),(112,0,44.54,-145.5,40,-145.5),(113,14,287.5,583.2,287.5,591),(114,9,186.87,34.8,180,34.8),(115,9,257.6,29.32,260,29.32),(116,3,-276,178.1,-276,168),(117,3,-270,184.14,-270,169),(118,77,286.51,25.46,282,25.46)]:
  floor={115:1,116:1,117:2}.get(r,0)
  place(k,(x,y),(s,t),r,visits[r][0],0.,floor,spawn=(259.22,29.32)if r==115 else None,side=r in (110,113,115,117))
 # Campus service rooms, including the two small south gate buildings.
 for k,x,y,ax,ay in [(52,-22,-186,-22,-182),(53,22,-186,22,-182),(54,260.15,649.08,259.83,645),(55,308.24,647.96,307.92,644),(58,-197.35,708.59,-199.76,705.5),(66,461.738,-139.63,461.86,-143),(69,-4.76,391.98,-4.76,386),(72,-66,-23.53,-66,-17),(65,-347.105,604.48,-353.105,608.23)]:
  place(k,(x,y),(ax,ay),style=2,offset=.16)
 for k in (34,35):
  x,y,z,_=buildings[k]['base']
  place(k,(x-3.9,y),(x-10,y),txt=LABEL[k]+' · 二层',offset=.02,style=3)
 # A walk-up alternative to the elevated Huicui dining entrances.
 place(3,(-306.55,229.63),(-312.5,230.61),txt='荟萃苑餐厅一层',offset=.23,style=1,side=True)
 assert all(t['doors'] for t in buildings)
 for rec in buildings:
  rec['doors'].sort(key=lambda j:(doors[j]['side'],doors[j]['floor']))
 for i,v in enumerate(views):
  if i<4:continue
  k=min(doors,key=lambda e:hypot(v[1]-e['world'][0],v[2]-e['world'][1]))['id']
  if i==54:k=buildings[74]['doors'][0]
  if '行政中心' in v[0] and '图书馆' not in v[0]:k=121
  doors[k].setdefault('hot',[]).append(i)
 return dict(buildings=buildings,doors=doors,order=DORMS+[i for i in sorted(range(78),key=lambda i:(buildings[i]['group'],i))if i not in DORMS],groups=CATS)
if __name__=='__main__':
 d=catalog();save('room-survey.json',d)
 print('buildings, thresholds',len(d['buildings']),len(d['doors']))
 for p in d['doors']:
  x,y,z,t=p['world'];a,c,h,r=p['out']
  if hypot(x-a,y-c)>3 or abs(z-h)>.5 or (x-a)*sin(r)+(y-c)*cos(r)<.25:print('review',p['id'],p['title'],*[round(v,2)for v in [x,y,z,a,c,h]])


