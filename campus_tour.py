"""Editor-selected viewpoints. Keep these references in the shared manifest."""
def configure(data):
 bld=data['buildings'];plans=data['plans']
 spots=[]
 def add(k,j,n,label,detail=''):
  b=bld[k];p=plans[b['levels'][j-1]]
  r=next((r for r in p['rooms']if r[0]==n),None)
  assert not n or r,(k,j,n)
  name=p.get('titles',{}).get(str(n))or(data['labels'][r[4]] if r else '')
  spots.append(dict(b=k,f=j-1,n=n,name=label,caption=detail or name))
 def bed(k,cap,style,label):
  b=bld[k]
  for j,i in enumerate(b['levels']):
   p=plans[i]
   for n,v in p.get('titles',{}).items():
    if cap+'人间' in v and style in v:
     add(k,j+1,int(n),label);return
  raise ValueError((k,cap,style))
 add(14,1,1,'东环大阶梯','扇形组团 · 300 座')
 add(2,1,1,'南教 100 报告厅','蓝色剧场座椅与演讲台')
 add(76,1,2,'东馆阳光中庭','三层通高 · 三角形采光顶')
 add(76,2,5,'东馆报告厅','木饰声学墙与阶梯看台')
 add(5,2,1,'总馆社科书库','双面开架与贯通式阅览')
 add(3,1,1,'荟萃苑大众餐厅','圆柱、格栅与连续餐区')
 add(3,2,2,'荟萃苑取餐窗口','风味档口与排队区')
 add(4,3,3,'玉兰苑休读区','靠窗书桌与学生餐区')
 add(12,1,2,'学苑餐厅自助岛','自助菜台与餐盘架')
 bed(27,'双','双床','1 号公寓双人间')
 bed(25,'五','','5 人混合床位')
 bed(17,'六','','6 人上床下桌')
 add(14,2,8,'西环阶梯教室','采光井与两侧环廊 · 160 座')
 add(2,1,2,'南教公共教室','连排长桌与双面推拉绿板')
 add(0,1,4,'文理楼研讨室','分组桌与共享屏幕')
 add(76,3,4,'东馆展览区','玻璃围合庭院与旋梯')
 add(76,1,3,'东馆阶梯学习区','临窗木阶与阅读灯')
 add(5,3,3,'总馆北翼阅览','报刊与窗边研读')
 add(9,2,5,'唐岛湾餐厅','二层民族餐厅')
 add(3,3,3,'荟萃苑活动舞台','餐区通向三层活动区')
 bed(28,'四','','4 人独卫')
 bed(17,'八','','8 人上下铺')
 bed(41,'四','上床下桌','研究生公寓')
 add(6,1,2,'体育馆主馆','比赛场地与分区看台')
 def feature(k,j,kind,label,hint,idx=0):
  p=plans[bld[k]['levels'][j-1]]
  rooms=[r for r in p['rooms'] if r[4]==kind]
  add(k,j,rooms[idx][0],label,hint)
 feature(27,1,'desk','1 号公寓门厅','两条侧翼在天井边相接')
 feature(28,3,'quiet','2 号公寓自习角','沿内院布置的阅览桌')
 feature(28,1,'laundry','公寓洗衣房','并排滚筒洗衣机与整理台')
 feature(25,2,'shower','公寓淋浴间','公共洗浴与更衣处')
 feature(18,1,'pingpong','11 号楼乒乓球室','多球台与训练区',2)
 feature(21,1,'dance','15 号楼健美操房','练功镜与扶杆',1)
 feature(36,1,'data','综合实验楼机房','计算机与教学投影')
 feature(10,1,'maker','工科楼实训室','实验台与设备')
 feature(15,1,'studio','南堂研讨室','分组教学与展示')
 feature(76,3,'heritage','石油科教展柜','岩芯标本与地层剖面示意',0)
 feature(5,1,'service','总馆服务台','入馆后连接多个功能区')
 feature(4,1,'dining','玉兰苑一层','主通道连接取餐窗口与就餐区')
 feature(41,1,'quiet','研 3 西翼','走廊转角通往侧门与研读区')
 feature(42,1,'quiet','研 2 东翼','共享学习长桌与窗边座椅')
 add(9,1,3,'唐岛湾一层','吊灯下的多人圆桌')
 add(12,2,3,'学苑二层','临窗高桌与吧椅')
 feature(7,1,'pingpong','副馆乒乓球馆','一层 · 九张球台')
 feature(7,1,'gym','副馆篮球场','通高训练场与二层看台')
 feature(7,2,'dance','副馆健美操馆','练习垫、镜墙与扶杆')
 feature(7,3,'badminton','副馆羽毛球馆','七片场地与中央过道')
 feature(16,1,'auditorium','逸夫礼堂','会议区 · 中央阶梯和两侧通道')
 feature(16,1,'rest','逸夫楼斜廊','实验楼与会议区的连接')
 feature(44,1,'maker','工科楼 D 座','桁架结构模型陈列')
 feature(45,1,'maker','工科楼 C 座','地质标本陈列')
 add(74,2,1,'游泳馆比赛池','池岸望向 50 米泳道')
 add(74,3,1,'游泳馆看台','从地下 1 层俯瞰 8 条泳道')
 add(74,4,1,'游泳馆前台','地面入口与服务大厅')
 data['highlights']=spots
 data['districtViews']=[
  dict(name=name,caption=title,fly=cam) for name,title,*cam in [
  ('石油大学站 D 口','西北门外 · 地铁入口',-202.,739.17,1.78,279,6),
  ('北门商业街','沿街店铺与室外座位',304,733,1.78,51,3),
  ('北门候车亭','长江西路 · 公交站',308.53,692.21,1.78,117,1),
  ('街角与外摆','商铺入口与停车点',333,730,1.78,23,3),
  ('北门街景','长江西路对面',287,666,9,0,0),
  ('北门上空','校门、街区与住宅群',283,623,83,8,-12),
  ('东侧住宅','龙城御苑方向',456,-120,90,48,-12),
  ('西侧河畔','岔河与西岸',-201,349,180,285,-10),
  ('西北门上空','看向城市主干道',-146,660,55,353,-9),
  ('北侧街坊','沿路住宅与公共建筑',125,597,119,342,-17),
  ('从城里看学校','从长江西路北侧回望',-305,915,141,125,-28),
  ('校园与城市','讲堂群、田径场与周边',0,315,480,0,-38)]]

