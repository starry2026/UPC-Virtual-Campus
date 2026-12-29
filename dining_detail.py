"""Loose furniture and fixtures for the four dining halls."""
from campus_spaces import *

def globes(H,span,n,variant):
 a=Kit('吊灯 · 餐区')
 frame='383632';z=H-.451
 a.b(0,0,z,span,.058,.061,frame,METAL)
 for s in (-1,1):a.post(.423*span*s,0,z,.018,.412,frame)
 for i in range(n):
  x=(i-.5*(n-1))*span/n
  y=.019*cos(i*.77);drop=.42+.18*(.5+.5*sin(1.98*i+variant))+.14*(H-3.88)
  a.post(x,y,z-drop,.012,drop,frame)
  a.post(x,y,z-drop-.118,.049,.14,frame)
  a.post(x,y,z-drop-.162,.111,.076,'af9055',METAL)
  if variant==1:
   for h in range(4):a.post(x,y,z-drop-.178-h*.059,.109+h*.048,.061,'706645',METAL)
   a.post(x,y,z-drop-.379,.217,.039,'ffdea0',LIGHT)
  else:
   for h in range(5):
    a.post(x,y,z-drop-.167-h*.044,.119-.012*(h-2)**2,.052,'fff2cd',LIGHT)
 return a
def divider(H,span,color,green):
 # Low timber-backed banquette. Open steel display above eye height.
 a=Kit('卡座 · 花槽屏风');metal='373941'
 a.b(0,0,.013,span,.371,.994,color,WOOD)
 a.b(0,0,1.007,span+.061,.427,.084,'d8b589',WOOD)
 for j in range(15):
  x=span*(j-7)/15
  for s in (-1,1):a.b(x,s*.2,.158,.047,.027,.841,'906642',WOOD)
 for j in range(5):a.b(span*(j-2)/4,0,1.08,.048,.066,1.583,metal,METAL)
 for z in (1.714,2.057,2.639):a.b(0,0,z,span,.076,.044,metal,METAL)
 a.b(0,0,2.645,span,.325,.064,metal,METAL)
 a.b(0,0,2.611,span-.072,.083,.041,'ffe2b4',LIGHT)
 for j in range(8):
  x=span*(j-3.5)/8
  a.post(x,0,1.073,.117,.18,'e2c9a1' if j%3 else 'a3573a',STONE)
  for i in range(4):
   a.b(x+.109*cos(i*3.57),.038*sin(i),1.247,.074,.103,.224+.091*sin(j+i),green if i%2 else '617648',CLOTH,i*1.22,.512)
 a.stop(0,0,span+.061,.451)
 return a
def round_table(seed,wood,c1,c2):
 a=Kit('餐桌 · 六人圆桌')
 a.post(0,0,.017,.442,.087,'555e5d',METAL)
 a.post(0,0,.097,.116,.637,'515757',METAL)
 a.post(0,0,.697,.847,.075,wood,WOOD)
 a.post(0,0,.772,.411,.036,'85a8aa',GLAZE)
 for i in range(6):
  t=tau*i/6+.16
  chair(a,1.103*cos(t),1.103*sin(t),t-pi/2,c1 if i%2 else c2)
  u,v=.622*cos(t),.622*sin(t)
  if (i+seed)%3:
   a.post(u,v,.772,.102,.049,'f3e8da',TILE)
   a.post(u,v,.815,.081,.016,'ccbe9e',TILE)
   a.post(u*.69,v*.69,.771,.041,.138,'bbc7bd',STEEL)
 a.post(0,0,.806,.161,.196,'c19b74',WOOD)
 a.post(.056,0,.993,.032,.211,'e5d09d',WOOD)
 a.stop(0,0,1.639,1.633);a.inc('seats',6)
 return a
def booth_set(seed,wood,c1,c2):
 # Mixed high counter and stools under the slatted ceiling at the windows.
 k=Kit('餐桌 · 高脚沿窗吧台')
 k.b(0,0,1.059,6.389,.823,.085,wood,WOOD)
 k.b(0,.249,.089,6.149,.115,1.021,c1,PAINT)
 for dx in (-2.926,0,2.926):k.b(dx,0,.018,.096,.777,1.09,FRAME,METAL)
 k.b(0,-.314,.328,6.449,.048,.06,EDGE,STEEL)
 k.stop(0,0,6.546,1.003)
 for i in range(6):
  x=1.012*(i-2.5)
  k.post(x,-.78,.011,.239,.044,'394644',METAL)
  k.post(x,-.78,.043,.044,.674,FRAME,STEEL)
  k.post(x,-.78,.694,.238,.092,c1 if (i+seed)%2 else c2,CLOTH)
  k.stop(x,-.78,.47,.467)
  if i%2:k.b(x,0,1.144,.267,.206,.028,'e2d8c9',RUG,.23)
  if i==2:k.post(x+.172,.094,1.143,.058,.196,EDGE,STEEL)
 k.inc('seats',6)
 return k

def advert(k,group,hue,accent):
 # Color-coded menu panel with three plated illustrations and pickup lamp.
 k.b(0,-.378,1.774,3.366,.054,.399,FRAME,METAL)
 for i in range(3):
  x=1.102*(i-1)
  k.b(x,-.415,1.795,1.072,.024,.352,'86674d' if group==3 else '39686e' if group==9 else '536452',PAINT)
  k.b(x-.32,-.444,1.842,.266,.028,.266,'e4dcc1',PAINT,pitch=pi/2,cyl=1)
  k.b(x-.32,-.472,1.868,.214,.029,.214,('b25b33','dfab52','7da44c')[(i+hue)%3],CLOTH,pitch=pi/2,cyl=1)
  t=['素菜','荤菜','主食','套餐','面点','汤羹']
  k.sign(x+.139,-.466,1.972,.385,.179,t[(i+hue)%len(t)],'fff0be')
 for s in (-1,1):
  k.b(1.897*s,-.366,1.761,.058,1.853,.047,'fff2c4',LIGHT)
  k.b(1.931*s,-.631,2.977,.049,1.995,.091,'d1b978',METAL)
 k.b(0,-.65,2.969,3.9,1.936,.112,accent,PAINT)
 k.b(0,-1.591,2.942,3.811,.071,.053,'ffedbc',LIGHT)

