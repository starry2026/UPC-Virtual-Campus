"""Build the local review page solely from the before and after GL captures."""
import json,sys,shutil
from pathlib import Path
from PIL import Image
def main(b):
 out=b/'楼内漫游实测';folder=out/'实景对照';folder.mkdir(exist_ok=True,parents=True)
 def take(group,i,name=None):
  source=b/group/f'{i}.jpg'
  target=out/(name+'.jpg')if name else folder/f'{group}_{i:02}.jpg'
  if not target.is_file()or target.read_bytes()!=source.read_bytes():shutil.copyfile(source,target)
  with Image.open(target)as im:
   assert im.size==((3840,2160)if group=='portfolio'else(1920,1080));im.verify()
  return target.relative_to(out).as_posix()
 rows=[[],[],[],[]]
 for idx,title,desc,e in [(0,'1 号公寓','砖墙、阳台和落水管',12),(24,'红砖与窗台','窗框收边和砖缝阴影',12),(12,'门禁与感应器','入户门、读卡器和防滑踏步',12),(25,'10 号公寓','阳台支架和开间细节',2),(26,'19 号公寓','石材分缝与窗洞边框',29),(3,'图书馆总馆','南门外立面与玻璃反射',105),(27,'总馆幕墙','幕墙竖梃及玻璃背后的层次',105),(28,'南教楼','横梁、石材与墙角遮蔽',104),(29,'文理楼','窗台和竖框',108),(30,'工科实验楼 E 座','补齐塔楼的逐层窗格',39),(7,'唐岛湾餐厅','雨棚、字牌与柱脚',110),(11,'逸夫实验楼','楼层窗带与立柱',40),(44,'六人寝室','床桌木纹、地砖和灯光反射',12)]:
  rows[0].append(dict(name=title,label=title,old=take('before',idx),image=take('after6',idx),format='1920 × 1080　/　相同机位',text='拖动分界线，查看'+desc+'的变化。',door=e))
 for j,(title,d) in enumerate([('1 号公寓',12),('10 号公寓',2),('图书馆总馆',105),('南教楼',104),('工科实验楼 E 座',39),('唐岛湾餐厅',110),('体育馆',93),('留培楼',0)]):
  rows[1].append(dict(name=title+'的日与夜',label=title,old=take('portfolio',34+j),image=take('portfolio',42+j),format='3840 × 2160　/　相同机位',text='左右拖动，比较阳光下的材质和夜间门廊、窗户的照明。',door=d))
 for j,title,desc in [(2,'海湾月夜','月面来自 NASA 月球轨道器的颜色和高程数据。'),(13,'飞船降临','飞船是独立三维模型。按 X 切换天空，再按 C 朝北观看。'),(4,'南门夜景','檐架和校名墙由近处灯具照亮。'),(33,'全国重点实验室','在桌面版按 Z 切换南门附近的实验室视角。'),(20,'图书馆月色','主楼和广场的月夜光照。'),(24,'雨中的母舰','切换天气时保留正在下降的飞船。'),(25,'雪中的母舰','远处的光束逐渐隐入雪雾。'),(27,'南门雨夜','湿路面保留灯光和天空的反射。'),(28,'南门初雪','路面覆雪，门房附近暖光保留。'),(18,'塔楼上空','母舰底部的推进器、舱口与信号灯。')]:
  rows[2].append(dict(name=title,label=title,image=take('portfolio',j,title if j in (2,13,4)else None),format='3840 × 2160　/　实机渲染',text=desc))
 for name,i,desc in [('月夜与降临',1,'25 秒，南门、总馆、母舰下降及雨雪。'),('进出门连续漫游',0,'30 秒，依次经过 1 号公寓、南教楼、图书馆总馆和体育馆连接平台。每段进出门保持连续，场景之间切换机位。')]:
  assert (out/(name+'.mp4')).stat().st_size>1000000
  rows[3].append(dict(name=name,label=name,image=rows[2][1]['image']if i else rows[0][2]['image'],video=name+'.mp4',format='1920 × 1080　/　30 帧每秒',text=desc+'　视频为无声实录，漫游程序内有声音。'))
 html=Path('facade_review.html').read_text('utf-8-sig').replace('GALLERY_DATA',json.dumps(rows,ensure_ascii=False))
 (out/'外立面与月夜.html').write_text(html,'utf8')
 print('material review',list(map(len,rows)))
if __name__=='__main__':main(Path(sys.argv[1]))
