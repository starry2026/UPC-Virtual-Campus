"""Create the offline door-by-door index of first-person captures."""
from pathlib import Path
from collections import Counter
import json,sys,csv,shutil
from PIL import Image
from indoor import Inside
def main(b):
 out=b/'楼内漫游实测';pic=out/'画面';src=b/'audit'
 a=Inside();blocks=[];used=set();floor0=1
 for name in ('楼宇通行核验.csv','Blender楼层索引.csv'):
  shutil.copy2(src/name,out/name)
 frames=list(csv.reader((src/'Blender楼层索引.csv').open(encoding='utf-8-sig')))[1:]
 for n,idx in enumerate(a.data['order'],1):
  v=a.bld[idx];dorm=v['kind']=='dorm';total=v['floors']
  counts=Counter(r[4]for j in v['levels']for r in a.plans[j]['rooms'])
  ls=[];f=total+floor0-1
  assert frames[floor0-1][1]==frames[f-1][1]==v['name']
  per=str(total)+' 层  ·  '+str(len(v['doors']))+' 处入口'
  small=per
  if dorm:
   per+='  ·  '+str(counts['dorm'])+' 间模型寝室'
   small=str(total)+' 层  ·  '+str(counts['dorm'])+' 间寝室'
  frame=str(floor0)+(' – '+str(f)if f>floor0 else '')
  per+='  ·  Blender 第 '+frame+' 帧'
  floor0+=total
  def add(id,short,desc,act=None):
   used.add(id);ls.append([id,short,desc,act if act else ('bed-' if dorm else 'visit-')+str(idx)])
  if dorm:
   add('b'+str(idx),'寝室','不同公寓采用不同床位组合，可沿中央过道步行。')
   add('desk'+str(idx),'书桌与床架','书架、衣柜、书桌、爬梯与床栏。')
   if counts['dorm'] and a.plans[v['levels'][0]]['balcony']:
    add('deck'+str(idx),'阳台','从模拟寝室走到阳台，远处是原工程的校园。')
   add('foyer'+str(idx),'入楼门厅','从该公寓入口进入一层。','visit-'+str(idx))
  else:
   kind={'class':'教室','lab':'实验教室','meeting':'会议室','library':'书库'if idx==5 else '阅览室','clinic':'诊疗室','office':'办公室','guest':'客房','dining':'就餐区','gym':'球场','pool':'泳池','shop':'便利店','link':'连廊','lodge':'值班室','fitness':'连接平台'if idx==65 else '体能训练室','utility':'附属服务空间'}.get(v['kind'],'附房')
   add('b'+str(idx),kind,v['name']+' · '+kind+'，室内为模拟布局。')
  for z,j in enumerate(v['doors']):
   e=a.doors[j]
   tag=('入口 '+str(z+1)) if len(v['doors'])>1 else '门口'
   if e['side'] and e['style']==1:tag='侧门 '+str(z+1)
   text=e['title']+'  ·  '+(v['floorNames'][e['floor']] if 'floorNames' in v else str(e['floor']+1+v.get('offset',0))+' 层')
   if j in (123,124,125):text=e['title']+'  ·  模拟升降厅'
   add('gate'+str(j),tag,text,'door-'+str(j))
  if idx==27:
   for id,label in [('room','门口视角'),('play','操作界面'),('floor','楼层导览'),('directory','楼宇目录'),('hallway','公共走廊'),('stairs','楼梯'),('window','窗边'),('return','从阳台回看'),('objects','桌面用品'),('rain','窗外雨景'),('snow','窗外雪景')]:add(id,label,'1 号学生公寓 · '+label)
  if idx==25:
   add('sinks','洗漱台','一层盥洗室');add('showers','淋浴间','二层公共洗浴空间')
  if idx==5:add('study','阅览室','图书馆总馆 · 阅览室')
  if idx==14:add('lecture','多媒体教室','讲堂群 · 多媒体教室')
  if idx==9:add('cafeteria','餐饮窗口','唐岛湾餐厅 · 餐饮窗口')
  desc='楼内含 '+ '　'.join(str(a.data['labels'][t])+' × '+str(counts[t])for t in counts) if counts else '开放式空间，可从楼宇目录直接进入。'
  blocks.append(dict(i=idx,index=n,name=v['name'],cat=v['group'],small=small,summary=per,desc=desc,shots=ls))
 files={j.stem for j in pic.glob('*.jpg')}
 assert used.issubset(files)and len(blocks)==78 and len([i for i in used if i.startswith('gate')])==127
 for item in pic.glob('*.jpg'):
  with Image.open(item)as im:assert im.size==(1920,1080);im.verify()
 page=Path('roomtour.html').read_text('utf-8-sig')
 html=page.replace('BLOCK_DATA',json.dumps(blocks,ensure_ascii=False)).replace('GROUP_DATA',json.dumps(a.data['groups'],ensure_ascii=False))
 (out/'楼宇导览.html').write_text(html,'utf8')
 print('index',len(blocks),'images',len(used),'unique',len(files),'extra',files-used)
if __name__=='__main__':main(Path(sys.argv[1]))
