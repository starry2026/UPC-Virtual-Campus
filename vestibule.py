"""Fascias, working entry leaves and transitions for existing thresholds."""
from roomkit import *

def entrance(e,b):
 k=Kit('入口 · '+e['title']);idx=e['id'];kind=b['kind']
 home=kind=='dorm';mini=e['style']==2
 precise=idx in (104,105,106,107,108,109,110,111,112,113,114,126) or 93<=idx<104
 up=idx in (123,124,125)
 old=idx<115 or idx in(121,126)
 w=(1.55 if mini else (1.92 if home else 2.18))
 if idx==120:w=1.31
 h=2.39 if mini else (2.46 if home else 2.64)
 frame='314d4b' if home else ('425864' if mini else '384b59')
 metal='b5bcb8' if not home else 'cbbbb0'
 # The academic entrances keep their original lintels and lettering.
 if precise:
  presets={104:(2.49,2.74),105:(2.57,2.78),106:(2.31,2.71),107:(2.61,2.79),108:(2.64,2.68),109:(2.03,2.62),110:(2.18,2.6),111:(1.94,2.47),112:(1.84,2.432),113:(1.86,2.388),114:(1.63,2.38),126:(1.87,2.48)}
  w,h=presets.get(idx,(2.16,2.45))
 if up:
  z=e['world'][2]-e['out'][2];w=1.68;h=2.44
  # Elevated atria have a ground-level lift vestibule. Keep the original walkways clear.
  k.b(0,.672,-z+2.611,w+.28,1.77,z-2.628,'b6b7b1',STONE)
  for s in (-1,1):
   k.b(s*(w/2+.231),.441,-z,.236,1.93,z+h+.344,'b6bdb8',STONE)
   k.b(s*(w/2+.23),-.556,-z+.715,.097,.081,1.613,'e9d7a4',LIGHT)
   k.b(s*w*.25,-.235,-z+.018,w*.493,.047,2.32,'748c91',STEEL,tag=2048+2*idx+int(s>0))
   k.b(s*w*.25,-.266,-z+1.39,.414,.015,.692,'3d515c',GLASS,tag=2048+2*idx+int(s>0))
  k.b(0,-.227,-z+2.385,w+.42,.51,.406,frame,METAL)
  k.tag(0,-.514,-z+2.576,w,.299,'上行  ↑  连廊' if kind=='link' else '上行  ↑  平台',GREEN)
  k.b(0,-.41,-z+.018,w+.26,.97,.058,'9c9993',STONE)
  k.b(w*.5+.124,-.553,-z+1.031,.156,.039,.326,metal,METAL)
  k.b(w*.5+.124,-.582,-z+1.177,.096,.025,.078,'73ecd5',LIGHT)
  k.b(0,.211,-z+2.929,w+.878,2.718,.133,'95a7a6',METAL)
  e['opening']=[w,h]
  return k
 if idx in(107,126):
  for s in(-1,1):
   k.b(s*(w*.5+.104),.411,.0,.197,1.067,h+.194,'b9b0a0',STONE)
   k.b(s*(w*.5+.104),-.112,.018,.212,.062,h+.081,frame,METAL)
  k.b(0,.416,h,w+.42,1.137,.192,'847d6c',METAL)
  k.b(0,.328,.002,w+.466,1.527,.085,'968e82',STONE)
 if idx==121:
  k.tag(w*.5+.255,-.23,1.726,.432,.668,'行政',GREEN)
 if idx in (43,50,51,59):
  k.b(0,.267,-1.278,w+.49,1.663,1.279,'908b80',STONE)
  for j in range(3):k.b(0,-.823-j*.298,-1.04,2.08,.344,1.005-.145*j,'9b9586',STONE)
 e['opening']=[w,h]
 if not old:
  k.b(0,.033,.019,w+.19,.14,h+.179,'526971',GLASS,tag=4096+idx)
  for side in(-1,1):
   k.b(side*(w*.5+.221),.099,.021,.44,.74,h+.29,'c8c4b7',STONE)
   for j in range(6):
    k.b(side*(w*.5+.221),-.274,.041+j*.443,.435,.01,.012,'8d8d83',STONE)
  k.b(0,-.486,h+.246,w+1.02,1.571,.13,'768584',METAL)
  k.tag(0,-.343,h-.139,w+.236,.334,b['name'],GREEN)
 # Gaskets, individually framed glass leaves and narrow push bars
 y=-.177 if home else (-.117 if mini else -.184)
 if precise:y=-.08
 for s in (-1,1):
  x=s*w*.5
  k.b(x,y+.048,.024,.079,.151,h,frame,METAL)
  k.b(x-.026*s,y-.039,.082,.036,.033,h-.061,metal,METAL)
  movable=len(k.boxes)
  k.b(s*.034,y-.014,.026,.041,.096,h-.041,frame,METAL)
  k.b(x*.5,y+.013,.112,w*.47,.029,h-.259,'629394',GLAZE)
  k.b(x*.5,y-.051,.889,w*.453,.016,.051,'cbd8ce',PAINT)
  for j in range(5):k.b(x*.5+(j-2)*w*.067,y-.054,.961,w*.043,.016,.018,'b7cdc7',PAINT)
  k.b(x*.5,y-.041,.029,w*.467,.06,.17,'636f70',STEEL)
  k.bar((s*.144,y-.202,.773),(s*.144,y-.202,1.535),.033,'d3cdba',STEEL)
  for z in (.808,1.503):k.bar((s*.144,y-.192,z),(s*.144,y-.04,z),.033,'bab8af',STEEL)
  for part in k.boxes[movable:]:part[10]=2048+2*idx+int(s>0)
  for z in (.212,1.269,2.12):k.post(x,y-.051,z,.017,.115,metal,STEEL)
  k.b(x*.591,y+.007,h-.178,.334,.112,.061,metal,STEEL)
 k.b(0,y,h-.063,w+.155,.211,.096,frame,METAL)
 k.b(0,y-.083,h-.084,w*.84,.103,.021,'ffe6af',LIGHT)
 k.b(0,y-.293,.012,w+.34,.796,.041,'a39f90',STONE)
 for j in range(7):k.b(0,y-.375-j*.041,.052,w+.141,.022,.008,'676f6c',METAL)
 k.b(0,y-.16,.05,w+.183,.113,.017,'aea79a',STEEL)
 k.b(w*.5+.108,y-.035,1.116,.127,.084,.292,'304249',METAL)
 k.b(w*.5+.107,y-.083,1.331,.08,.012,.031,'7fded3',LIGHT)
 if home:
  k.tag(-w*.5-.187,y-.059,1.546,.318,.207,'入口',GREEN)
  for s in (-1,1):
   k.b(s*(w*.5+.168),y-.116,2.037,.106,.09,.347,'fff4c4',LIGHT)
   for zz in(2.021,2.375):k.b(s*(w*.5+.168),y-.116,zz,.144,.121,.032,frame,METAL)
 from elevations import entrance_hardware
 entrance_hardware(k,e)
 return k

def exitframe(opening=2.117,h=2.548):
 k=Kit('出入口')
 w=opening
 for s in(-1,1):
  k.b(s*w/2,0,0,.108,.176,h,FRAME,METAL)
  k.b(s*w*.491,.342,.017,.06,.746,h-.112,GLASSC,GLAZE)
  k.b(s*w*.491,.716,.02,.078,.08,h-.121,FRAME,METAL)
  k.bar((s*w*.442,.61,.807),(s*w*.442,.61,1.39),.044,EDGE)
 k.b(0,0,h-.105,w+.141,.241,.105,FRAME,METAL)
 k.b(0,.611,.002,w+.05,1.198,.012,'435759',RUG)
 k.tag(0,.149,h-.172,1.168,.234,'出  口    EXIT',GREEN,CHALK,pi)
 return k

def cabin():
 k=Kit('升降厅 · 双向轿厢')
 k.b(0,.765,-.086,1.924,1.99,.086,'857e71',STONE)
 k.b(0,.765,.0,1.72,1.817,.01,'b5b1a8',TILE)
 k.b(0,.765,2.382,1.924,1.98,.113,'cccfca',METAL)
 k.b(0,.765,2.354,1.406,1.234,.033,'fff2d8',LIGHT)
 for s in (-1,1):
  k.b(s*.956,.765,.0,.054,1.974,2.395,'99a6aa',STEEL)
  for y in (-.015,.389,.793,1.197,1.601):
   k.b(s*.922,y,.132,.014,.393,2.184,'afb7b6',STEEL)
  k.bar((s*.863,.084,.81),(s*.863,1.428,.81),.039,'ccd2cc',STEEL)
  for y in (.143,1.366):k.bar((s*.863,y,.81),(s*.93,y,.81),.023,'626c6d',STEEL)
  for y in (-.156,1.701):
   k.b(s*.851,y,0,.211,.083,2.381,'627477',STEEL)
   k.b(0,y,2.274,1.849,.091,.104,'617476',METAL)
   tag=(6100 if y>0 else 6110)+int(s>0)
   k.b(s*.381,y,.016,.759,.051,2.257,'9eacac',STEEL,tag=tag)
   k.b(s*.744,y,.016,.015,.055,2.257,'747d7e',METAL,tag=tag)
  for z in (.017,2.281):k.b(s*.91,.771,z,.044,1.875,.081,'586366',STEEL)
 k.b(.904,1.388,.94,.031,.321,.633,'343f43',METAL)
 for i in range(3):
  k.b(.881,1.395,1.092+i*.086,.032,.072,.052,'eff2e7' if i<2 else '83fff5',LIGHT)
 k.tag(0,1.649,2.298,.641,.125,'到达  ·  前行',GREEN)
 k.tag(0,-.096,2.298,.641,.125,'出  口    EXIT',GREEN,CHALK,pi)
 return k
