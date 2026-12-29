"""Audit every generated threshold, sleeping place, main aisle and vertical connection."""
from indoor import *
import numpy as np,csv,gzip,sys,time
from collections import Counter
def audit(dest):
 a=Inside();dest.mkdir(parents=True,exist_ok=True);bad=[];counts=Counter()
 models=np.frombuffer(gzip.open(ROOT/'geometry.gz','rb').read(),'<f4').reshape(-1,12)
 report=[]
 def ck(value,*ids):
  if not value:bad.append((b['id'],a.floor,*ids))
 def line(x,y,what):
  dx=x-a.x;dy=y-a.y
  ex=a.advance(dx,dy)
  ck(ex==None and abs(a.x-x)+abs(a.y-y)<.01,what,round(a.x,2),round(a.y,2),round(x,2),round(y,2))
 for b in a.bld:
  sumroom=Counter();beds=0;t=time.perf_counter()
  for idx in b['doors']:
   a.enter(idx);e=a.entry;a.grace=2
   ck(not a.blocked(a.x,a.y),'进门',idx)
   x,y=a.x,a.y
   p=a.plan
   if p.get('open'):
    line(x+.218*sin(a.yaw),y+.218*cos(a.yaw),('通厅',idx))
   elif p['hall']:
    if abs(y)>p['hall']:line(x,0,('门厅',idx))
    else:line(0,0,('端门',idx))
   elif b['kind']=='pool':
    line(x,y-.431,('池边',idx))
   elif b['kind']=='gym':
    line(x*.825,y*.825,('场边',idx))
   else:line(0,0,('室内',idx))
   line(x,y,('离开',idx));a.grace=0
   back=a.advance(-sin(a.yaw)*1.51,-cos(a.yaw)*1.51)
   if idx in LIFTS:
    ck(a.riding==-1,'升降厅',idx)
    while a.riding:a.lift_tick(.015)
    back=a.advance(-sin(a.yaw)*1.567,-cos(a.yaw)*1.567)
   ck(back==idx,'出门匹配',idx,back)
   counts['doors']+=1
  for f,pi0 in enumerate(b['levels']):
   a.setfloor(f);a.grace=1;a.x=a.y=0;counts['floors']+=1
   p=a.plan
   if p.get('featureStair'):
    x,bot,top,w=p['featureStair'];a.x=x
    a.y=(top-.82 if f else bot+.82)
    v=bot+.82 if f else top-.82
    line(x,v,'中庭大楼梯');ck(a.floor==1-f and abs(a.z-(1-f)*b['h'])<.01,'中庭终点',a.floor)
    a.setfloor(f);counts['atrium']+=1
   if p['hall'] and not p.get('open'):
    line(-p['L']/2+.761,0,'西廊');line(p['L']/2-.761,0,'东廊')
   for n,x,y,s,k,ki in p['rooms']:
    counts['rooms']+=1;sumroom[k]+=1
    if p.get('open'):
     row=p['rooms'][n-1];a.focus(row)
     ck(not a.blocked(a.x,a.y) and a.current()==row,'区域定位',n)
     counts['open']+=1
     if k!='dorm':continue
    if p.get('court'):
     x,y,r,_=p['frames'][str(n)];c=cos(r);t=sin(r)
     def frame(u,v):return (x+u*c-v*t,y+u*t+v*c)
     retreat=frame(0,-p['hall'])
    else:
     def frame(u,v):return (x+u*s,y+v*s)
     retreat=x,0.
    a.x,a.y=retreat
    line(*frame(0,1.18),('房门',k,n))
    r=a.current();ck(r!=None and r[0]==n,'门牌',k,n)
    if k=='dorm':
     q=a.data['kits'][ki];geom=models[q['at']:q['at']+q['n']]
     num=q['metrics']['bunks'];beds+=num
     ck(num in (2,4,5,6,8) and num==q['metrics']['desks'] and set(geom[geom[:,9]==4,10]).issuperset(range(91,91+num)),'床桌',n)
     counts[str(num)+'人间']+=1
     ck(bool(q['metrics'].get('bath'))==(b['id'] in (27,28,31,41,42,43)),'卫浴',n)
     if q['metrics'].get('bath'):
      line(*frame(0,1.064),('卫浴入口',n));line(*frame(1.26,1.064),('独卫',n));line(*frame(0,1.064),('独卫返回',n))
     # Walk through the centre aisle to the window or balcony.
     line(*frame(0,6.453),('寝室中央',n))
     for x1 in (-.354,.354):
      ck(not any(a.blocked(*frame(x1,d))for d in [1.229,3.54,5.672]),'椅侧',n)
     if p['balcony']:
      line(*frame(0,p['roomDepth']+.596),('阳台门',n))
      ck(a.blocked(*frame(0,p['roomDepth']+1.145)),'栏杆',n)
      counts['balconies']+=1
     counts['dorm']+=1;counts['bunks']+=num;counts['desks']+=num
    line(*retreat,('退至走廊',n))
   if p['stair'] and f<b['floors']-1:
    x,s,r,t,w,d=p['stair'];v=w*.241*s;u=(p['hall']+r+t+.718)*s
    a.x=x-v;a.y=0;line(x-v,u,'上半层');ck(abs(a.z-(f+.5)*b['h'])<.003,'平台标高')
    line(x+v,u,'转角');line(x+v,0,'上楼')
    ck(a.floor==f+1 and a.flight==None and abs(a.z-(f+1)*b['h'])<.001,'上层终点')
    line(x+v,u,'下半层');line(x-v,u,'下楼拐角');line(x-v,0,'下楼')
    ck(a.floor==f and a.flight==None and abs(a.z-f*b['h'])<.001,'下层终点')
    counts['stairs']+=1
   a.lift(1);ck(a.floor==min(f+1,b['floors']-1),'换层上')
   a.lift(-1);ck(a.floor==max(0,min(f+1,b['floors']-1)-1),'换层下')
  counts['buildings']+=1
  report.append([b['name'],a.data['groups'][b['group']],len(b['doors']),b['floors'],sum(sumroom.values()),sumroom['dorm'],beds,beds,'、'.join(a.data['labels'].get(k,'')+' × '+str(n)for k,n in sumroom.items()) or a.data['labels'].get(b['kind'],'独立大厅'),'复核' if any(i[0]==b['id'] for i in bad)else '通过'])
 save=dest/'楼宇通行核验.csv'
 with save.open('w',encoding='utf-8-sig',newline='')as g:
  w=csv.writer(g);w.writerow(['楼宇或附属空间（模拟布局）','类别','进出口','可访问楼层数','室内位置','寝室','床位','学习位','模拟分区','通行核验']);w.writerows(report)
 print(counts,'failures',len(bad))
 for issue in bad[:12]:print(issue)
 (dest/'audit.json').write_text(json.dumps(dict(counts=counts,failures=bad),ensure_ascii=False),'utf8')
 return counts,bad
if __name__=='__main__':
 counts,failures=audit(Path(sys.argv[1]));assert not failures

