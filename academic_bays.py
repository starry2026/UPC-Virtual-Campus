"""Fixtures and bays for the engineering and science wings.
The departments motivate the displayed teaching models. No actual room
assignments, laboratories or equipment inventories are implied.
"""
from plan_shapes import *
from teaching_wings import fixed_row

SCHEMES={
 'data':('计算机房','265871'),'map':('数字制图教室','315875'),
 'geo':('岩石标本陈列','735137'),'rig':('石油工程模型','8b5039'),
 'bridge':('结构模型室','3f675d'),'material':('材料展示室','235f59'),
 'studio':('分组研讨室','376376'),'tech':('工程实训室','315069'),
 'work':('教师工作室','525e63'),'model':('教学模型区','84574a')}
def demo_piece(theme):
 k=Kit('展台 · '+SCHEMES[theme][0]);tone=SCHEMES[theme][1]
 k.b(0,0,.002,3.421,1.19,.082,FRAME,STEEL)
 k.b(0,0,.075,3.323,1.121,.741,tone,PAINT)
 k.b(0,0,.804,3.517,1.316,.087,'d2cfbf',STONE)
 k.stop(0,0,3.51,1.28)
 for s in (-1,1):
  for i in range(-2,3):
   k.b(i*.646,s*.567,.147,.624,.024,.574,'c8b28d',WOOD)
   k.b(i*.646,s*.589,.592,.227,.036,.032,FRAME,METAL)
 if theme=='bridge':
  k.b(0,0,1.34,3.012,.876,.13,'5b6c74',METAL)
  for s in (-1,1):
   k.b(s*1.351,0,.894,.218,.784,.485,'afa899',STONE)
   for i in range(8):
    x=-1.454+i*.3635
    k.bar((x,s*.411,1.463),(x+.182,s*.411,1.927),.04,'994434',METAL,False)
    k.bar((x+.182,s*.411,1.927),(x+.364,s*.411,1.463),.04,'994434',METAL,False)
   k.b(0,s*.411,1.913,2.639,.057,.049,'9e523e',METAL)
 elif theme in ('geo','material'):
  for i in range(7):
   x=(i-3)*.447;cols=['ac6f4b','7d6f63','a78a62','454f5a','be855b','b2a080','755438']
   if theme=='geo':
    for j in range(4):
     k.post(x+.051*cos(i+j),.112*sin(3*i+j),.899+j*.104,.232-.027*j,.121,cols[(i+j//3)%7],STONE)
   else:
    for s in (-1,1):
     k.b(x,s*.225,.896,.304,.277,.372+.196*sin(i),cols[i],METAL,.112)
     k.b(x,s*.225,1.261+.196*sin(i),.312,.279,.017,'d1c3a7',STEEL)
   k.b(x,-.511,.901,.214,.129,.048,'fff1ce',CLOTH)
  for t in (-1,1):
   k.b(0,.602*t,.886,3.39,.027,.883,'83c1c7',GLAZE)
   k.b(1.695*t,0,.886,.024,1.22,.883,'83c1c7',GLAZE)
  k.b(0,0,1.771,3.46,1.227,.041,FRAME,METAL)
  k.b(0,0,1.743,3.131,.091,.028,SUN,LIGHT)
 elif theme in ('model','rig'):
  for t in (-1,1):
   x=.746*t
   k.b(x,0,.897,1.214,.958,.128,'96643d',WOOD)
   for i in range(5):
    for side in (-1,1):
     k.b(x,side*(.39-.046*i),1.115+.237*i,1.11-.14*i,.032,.051,'97603c',WOOD)
   for s in (-1,1):
    for m in (-1,1):k.bar((x+.546*s,.437*m,1.014),(x+.149*s,.129*m,2.357),.042,'a66437',METAL)
   k.b(x,0,2.34,.443,.443,.178,'415158',METAL)
   k.post(x,0,1.053,.042,1.218,'52545b',METAL)
 else:
  k.b(0,0,.912,2.725,.962,.229,'52776b',METAL)
  for s in (-1,1):
   k.b(s*1.04,0,1.128,.581,.812,.612,'698b81',METAL)
   k.b(s*1.04,-.417,1.334,.442,.039,.285,'202f32',SCREEN)
  for v in (-1,0,1):k.b(.042,v*.22,1.157,1.556,.064,.079,'c3c7b8',STEEL)
  k.bar((-.736,0,1.531),(.736,0,1.531),.183,'aaa9a1',STEEL)
 return k
def education(theme,w,d,H):
 name,tone=SCHEMES[theme];k=Kit('教学 · '+name)
 # A glass side panel, two entrances and projecting corridor sign.
 partition(k,-w/2,0,w/2,0,H,[(1.062,2.709),(w-2.703,w-1.085)],tone,True)
 for s in (-1,1):
  partition(k,w*.5*s,.01,w*.5*s,d,H,(),tone,False)
  k.b(w*.5*s,0,2.721,.164,.462,.289,tone,PAINT)
 partition(k,-w/2,d,w/2,d,H,(),tone,True)
 k.tag(0,-.13,2.52,2.766,.362,name,tone,CHALK)
 k.b(0,d-.222,.621,6.428,.139,2.131,'a59d8c',METAL)
 k.b(0,d-.329,.696,6.25,.121,1.969,'295553',BOARD)
 k.b(0,d-.418,.789,3.97,.057,1.802,'d3e2db',PAINT)
 k.sign(0,d-.467,1.894,2.849,.389,name,'1e4d5b')
 k.sign(0,d-.471,1.268,2.076,.142,'中国石油大学（华东）','425c6c')
 for mx in (-1,0,1):
  for p in np.arange(1.47,d-.34,3.541):light(k,mx*w*.306,p,H-.194,2.141,.311)
 k.b(0,d*.62,H-.671,.597,.423,.271,'d4d7d3',METAL)
 k.post(0,d*.62,H-.412,.027,.265,FRAME)
 k.b(.149,d*.62+.223,H-.592,.116,.063,.094,'e5efcd',LIGHT)
 if theme in ('data','map'):
  for i,y in enumerate(np.arange(2.733,d-1.279,1.887)):
   for s in (-1,1):
    x=s*w*.218
    table(k,x,y,w*.302,.879,.758,'c39f74')
    for m in (-1,0,1):
     u=x+w*.094*m
     monitor(k,u,y+.019,.76,0,(i+m)%3!=2)
     chair(k,u,y-.779,0,tone,.947)
     k.inc('seats')
 elif theme in ('studio','work'):
  for s in (-1,1):
   for y in np.arange(3.166,d-1.783,3.537):
    x=w*.226*s
    table(k,x,y,w*.251,1.137,.772,'c7a273')
    for t in (-1,1):
     for i in (-1,1):
      chair(k,x+.729*i,y+.967*t,pi if t>0 else 0,tone)
      k.b(x+.729*i,y+.248*t,.785,.399,.257,.037,'e0e0d6',RUG,.078)
      if theme=='work':monitor(k,x+.729*i,y-.034*t,.782,pi if t>0 else 0,True)
      k.inc('seats')
    if theme=='work':cabinet(k,(w*.5-.322)*s,y,-s*pi/2,2.23,1.876,True)
 else:
  for t in (-1,1):
   for j,y in enumerate(np.arange(3.019,d-1.586,3.275)):
    k.add(demo_piece(theme),t*w*.225,y,0,pi if t<0 else 0)
 for s in (-1,1):
  poster(k,s*(w*.5-.104),d-1.44,1.727,-s*pi/2,2.174,.942,'学术交流' if s<0 else '教学展示')
 return k

def bay(f,x,y,s,theme,w=13.261,d=11.461):
 k=f.shell;ang=0 if s>0 else pi
 typ='data' if theme in ('data','map')else 'studio' if theme=='studio' else 'office' if theme=='work' else 'maker'
 ki=f.add(education,theme,w,d,f.H,x=x,y=y,r=ang)
 f.zone(SCHEMES[theme][0],typ,(x-w*.5,min(y,y+d*s),x+w*.5,max(y,y+d*s)),(x+s*(1.911-w*.5),y+1.274*s,.629-ang,-.116),ki)

def auditorium(f,x,y,w,d,name,tint):
 # Aisles at the centre and sides, stepped seating behind the speaker.
 k=f.shell;H=f.H;u=x-w/2;v=x+w/2
 partition(k,u,y,v,y,H,[(.918,3.32),(w*.5-1.246,w*.5+1.246),(w-3.32,w-.918)],tint,False)
 for a in (u,v):
  partition(k,a,y,a,y+d,H,(),tint,False)
  for i in np.arange(y+1.,y+d,1.63):
   k.b(a+(.154 if a==u else -.154),i,.37,.121,1.514,H-.738,'99673f',WOOD)
   k.b(a+(.224 if a==u else -.224),i,H-.421,.037,1.534,.062,'ffdb9f',LIGHT)
 partition(k,u,y+d,v,y+d,H,(),tint,False)
 n=round((d-6.98)/1.061);m=int((w-5.51)/1.196)
 rise=min(.096,(H-2.797)/(n-1))
 for i in range(n):
  yy=y+d-5.509-i*1.033;z=i*rise
  k.b(x,yy,.001,w-.472,1.036,.064+z,'b08557',WOODFLOOR)
  k.b(x,yy+.476,z+.069,w-.493,.069,.008,'f1c181',METAL)
  f.step(u+.196,yy-.516,v-.196,yy+.516,z+.064)
  for s in (-1,1):
   row=Kit();fixed_row(row,0,0,0,m,.585,tint,'b87f49',i,True)
   k.add(row,x+s*(m*.2925+1.012),yy,z+.064,-pi/2)
 for i in range(5):
  h=(n-1)*rise*(1-(i+1)/5)+.006;Y=yy-.703-.323*i
  k.b(x,Y,0,w-.471,.325,h,'b88759',WOODFLOOR);f.step(u+.195,Y-.161,v-.195,Y+.161,h)
 k.b(x,y+d-1.888,.0,w-1.01,3.366,.267,'b17e49',WOODFLOOR);k.stop(x,y+d-1.888,w-1.01,3.32)
 k.b(x,y+d-.221,.244,w-.361,.218,H-.483,'ac7953',WOOD)
 k.b(x,y+d-.421,.779,w*.701,.214,2.437,'224d62',SCREEN)
 k.sign(x,y+d-.548,2.246,6.26,.564,name,'e5eff6')
 k.sign(x,y+d-.549,1.461,4.663,.202,'中国石油大学（华东）','f1d6a5')
 podium=Kit();lectern(podium,0,0,pi);k.add(podium,x+w*.242,y+d-2.98,.264,0)
 for yy0 in np.arange(y+1.52,y+d-1.,2.699):
  k.b(x,yy0,H-.309,w-.295,.377,.152,'bd9d75',WOOD)
  for r in (-1,0,1):light(k,x+r*w*.276,yy0,H-.293,2.391,.262)
 f.zone(name,'auditorium',(u,y,v,y+d),(x,yy+.077,.019,-.136))

