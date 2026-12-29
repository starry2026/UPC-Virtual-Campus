"""Check the saved geometry, not the design inputs. All values are model quantities."""
from collections import Counter
from math import sin,cos,hypot
from pathlib import Path
from statistics import mean,median
import csv,sys,json,re,hashlib,gzip
from indoor import ROOT

def read(path):
 return json.loads(path.read_text(encoding='utf8'))
def store(out,name,table):
 with (out/name).open('w',newline='',encoding='utf-8-sig') as file:
  writer=csv.writer(file);writer.writerows(table)
def inspect(out,light=True):
 out.mkdir(exist_ok=True,parents=True)
 d=read(ROOT/'manifest.json');bs=d['buildings'];plans=d['plans'];kits=d['kits']
 report={'说明':'仅统计当前模型。门位偏差为内外两套局部坐标间的水平距离，不是与实地测绘的误差。'}
 gates=[['楼宇','入口名称','内部编号','进入层','室外门换算X / m','室外门换算Y / m','室内门X / m','室内门Y / m','水平差 / m']]
 spans=[];ids=set()
 def level(b,i):
  return b['floorNames'][i] if 'floorNames'in b else str(i+1+b.get('offset',0))+'F'
 for e in d['doors']:
  assert e['id'] not in ids
  ids.add(e['id'])
  b=bs[e['b']];p=plans[b['levels'][e['floor']]]
  X,Y,_,t=b['base'];x,y=e['world'][:2];dx=x-X;dy=y-Y
  u=dx*cos(t)+dy*sin(t);v=dy*cos(t)-dx*sin(t)
  (i,a,c,n,m),=[g for g in p['exits']if g[0]==e['id']]
  err=hypot(u-a,v-c);spans.append(err)
  gates.append([b['name'],e['title'],i,level(b,e['floor']),*[round(z,3) for z in (u,v,a,c,err)]])
 store(out,'门位比对.csv',gates)
 report['门位']={'入口数':len(spans),'中位数米':round(median(spans),3),'均值米':round(mean(spans),3),'最大值米':round(max(spans),3),'1米内':sum(t<=1 for t in spans)}
 assert max(spans)<2.5
 records=[['楼宇','层','区域索引','名称','分类','该教室座位或寝室床位','从楼层图选择方式']]
 floors=Counter();uses=Counter();homes=Counter();room_types=set();sizes=Counter();classroom=Counter()
 for b in bs:
  assert b['floors']==len(b['levels'])
  for j,idx in enumerate(b['levels']):
   p=plans[idx];key=b['kind'];floors[key]+=1
   assert len(p['rooms'])==len(p.get('areas',p['rooms']))
   for n,x,y,s,kind,ki in p['rooms']:
    assert 0<=ki<len(kits) and p['rooms'][n-1][0]==n
    title=p.get('titles',{}).get(str(n),d['labels'].get(kind,kind));u=kits[ki]['metrics']
    uses[kind]+=1;qty=''
    if kind=='dorm':
     room_types.add(ki);qty=u['bunks'];homes[qty]+=1;assert qty==u['desks']
    elif key=='class' and kind in ('class','lecture','tiered','auditorium','studio'):
     qty=u.get('seats','')
     if qty:
      classroom[qty]+=1
      found=re.search(r'(\d+)座',title)
      if found:assert int(found[1])==qty,(b['name'],title,qty)
      if b['id']==14:sizes[qty]+=1
    records.append([b['name'],level(b,j),n,title,d['labels'].get(kind,kind),qty,'区域' if p.get('open') else '房间'])
 store(out,'各层房间与功能区.csv',records)
 report.update(楼宇=len(bs),楼层=sum(floors.values()),独立平面数=len(plans),可选房间或功能区=sum(uses.values()),按用途分层数=dict(floors),各类空间计数=dict(uses),定制平面楼宇=sum(bool(plans[b['levels'][0]].get('open'))for b in bs))
 report['公寓']={'楼宇':sum(b['kind']=='dorm'for b in bs),'房间':sum(homes.values()),'床位':sum(a*b for a,b in homes.items()),'按床位数分组':dict(sorted(homes.items())),'不同家具及装修组合':len(room_types)}
 report['教学楼有座位统计的教室']=dict(sorted(classroom.items()));report['讲堂群分座位数统计']=dict(sorted(sizes.items()))
 assert sizes=={160:30,300:6} and floors['dining']==10
 report['东馆各层平面投影面积平方米']=[round(plans[i]['footprintArea'],1) for i in bs[76]['levels']]
 def counts(b,j):
  tally=Counter()
  for ki,*_ in plans[bs[b]['levels'][j]]['pieces']:tally.update(kits[ki]['metrics'])
  return tally
 report['主馆座位']=counts(6,0)['seats'];report['游泳馆']={'泳道':counts(74,1)['lanes'],'看台座位':counts(74,2)['seats']}
 assert report['主馆座位']==5600 and report['游泳馆']=={'泳道':8,'看台座位':183}
 report['新增街区']=read(ROOT.parent/'district'/'geometry.json')['stats']
 report['室内选点']=len(d['highlights']);report['室外选点']=len(d['districtViews'])
 for q in d['highlights']:
  p=plans[bs[q['b']]['levels'][q['f']]];assert p['rooms'][q['n']-1][0]==q['n']
 if light:
  w,h,n,tag=read(ROOT/'irradiance.json')
  assert hashlib.sha256(gzip.decompress((ROOT/'geometry.gz').read_bytes())).hexdigest()==tag
  assert max(w,h)<=16384
  report['室内光照']={'宽':w,'高':h,'采样':n,'几何校验':'SHA-256 一致'}
 (out/'关键空间统计.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),'utf8')
 print({i:v for i,v in report.items() if i not in ('各类空间计数','按用途分层数','新增街区','说明')})
if __name__=='__main__':inspect(Path(sys.argv[1]),'--layout-only' not in sys.argv)

