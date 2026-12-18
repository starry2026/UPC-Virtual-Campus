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
  sumroom=Counter();t=time.perf_counter()
  for idx in b['doors']:
   a.enter(idx);e=a.entry;a.grace=2
   ck(not a.blocked(a.x,a.y),'进门',idx)
   x,y=a.x,a.y
   p=a.plan
   if p['hall']:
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
   if p['hall']:
    line(-p['L']/2+.761,0,'西廊');line(p['L']/2-.761,0,'东廊')
   for n,x,y,s,k,ki in p['rooms']:
    counts['rooms']+=1;sumroom[k]+=1
    a.x=x;a.y=0.
    line(x,y+s*1.18,('房门',k,n))
    r=a.current();ck(r!=None and r[0]==n,'门牌',k,n)
    if k=='dorm':
     q=a.data['kits'][ki];geom=models[q['at']:q['at']+q['n']]
     ck(q['metrics']['bunks']==q['metrics']['desks']==6 and set(geom[geom[:,9]==4,10]).issuperset(range(91,97)),'床桌',n)
     # Walk past all three pairs of bunks, then turn around near the radiator.
     line(x,y+s*6.453,('寝室中央',n))
     for x1 in (x-.354,x+.354):
      ck(not any(a.blocked(x1,y+s*d)for d in [1.229,3.54,5.672]),'椅侧',n)
     if p['balcony']:
      line(x,y+s*8.012,('阳台门',n))
      ck(a.blocked(x,y+s*8.446),'栏杆',n)
      counts['balconies']+=1
     counts['dorm']+=1;counts['bunks']+=6;counts['desks']+=6
    line(x,0,('退至走廊',n))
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
  report.append([b['name'],a.data['groups'][b['group']],len(b['doors']),b['floors'],sum(sumroom.values()),sumroom['dorm'],6*sumroom['dorm'],6*sumroom['dorm'],'、'.join(a.data['labels'].get(k,'')+' × '+str(n)for k,n in sumroom.items()) or a.data['labels'].get(b['kind'],'独立大厅'),'复核' if any(i[0]==b['id'] for i in bad)else '通过'])
 save=dest/'楼宇通行核验.csv'
 with save.open('w',encoding='utf-8-sig',newline='')as g:
  w=csv.writer(g);w.writerow(['楼宇或附属空间（模拟布局）','类别','进出口','可访问楼层数','带独立房号的房间','六人寝室','上铺','下桌','模拟分区','通行核验']);w.writerows(report)
 print(counts,'failures',len(bad))
 for issue in bad[:12]:print(issue)
 (dest/'audit.json').write_text(json.dumps(dict(counts=counts,failures=bad),ensure_ascii=False),'utf8')
 return counts,bad
if __name__=='__main__':
 counts,failures=audit(Path(sys.argv[1]));assert not failures

