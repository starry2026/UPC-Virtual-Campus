"""Small specialized teaching labs, distinct from public lecture rooms."""
from roomtypes import *

def practical(W,D,H,kind,theme):
 title={'data':('数字制图机房','计算机房','语音机房'),'archive':('会务资料室',)*3,
        'maker':('工程模型室','地质标本室','机械实训室')}[kind][theme]
 k=Kit(title);base(k,W,D,H,TILE);wallSides(k,W,D,H)
 bayEnd(k,W,D,H);roomDoor(k,W,H,BLUE,1)
 for u in (-1,1):
  for v in range(3):light(k,u*1.817,1.536+v*3.158,H-.137,1.71,.253)
 k.tag(0,D-.231,2.315,2.613,.41,title,BLUE)
 for a in(-1,1):
  if kind=='archive':
   for j in range(4):
    u=a*W*.284;v=1.779+1.688*j
    cabinet(k,u,v,0,2.809,2.149,True,j+theme)
    for r in (-1,0,1):k.tag(u+.891*r,v-.228,1.182,.405,.144,'档案',GREEN)
   continue
  if kind=='data':
   for j in range(4):
    x=a*W*.259;y=1.906+1.757*j
    table(k,x,y,2.734,.792,.778,'b99775','768487')
    k.b(x,y+.307,.315,2.663,.093,.414,'8f9a9e',METAL)
    k.b(x,y+.336,.815,2.71,.084,.204,'809393',METAL)
    for i in(-1,0,1):
     u=x+.906*i
     monitor(k,u,y+.014,.784,0,(j+theme+i)%3>0)
     chair(k,u,y-.601,pi,'4c6f91' if theme else '52606b')
     k.b(u+.316,y-.233,.782,.072,.106,.036,INK,PAINT)
     k.b(u-.329,y+.011,.01,.186,.475,.473,'434e56',METAL)
     k.b(u-.331,y-.227,.061,.144,.015,.313,'28333c',METAL)
     for n in range(5):k.b(u-.333,y-.239,.136+.027*n,.117,.009,.008,'4b6269',METAL)
     if theme==2:
      for s in (-1,1):k.b(u+s*.26,y,.879,.057,.099,.146,'364c56',CLOTH)
     k.inc('computers')
   k.b(a*W*.29,D-.769,.041,1.98,.773,.813,'b7bdbb',METAL)
   k.stop(a*W*.29,D-.769,2.,.78)
   continue
  for j in range(3):
   x=a*2.098;y=1.982+j*2.437
   table(k,x,y,2.804,1.297,.887,'7b898b','425c66')
   k.b(x,y,.068,2.678,1.182,.702,'9daaad',PAINT)
   for t in(-1,0,1):
    k.b(x+t*.877,y-.606,.112,.849,.021,.623,'567490',PAINT)
    k.b(x+t*.877,y-.629,.603,.123,.014,.041,EDGE,METAL)
   if theme==1:
    for i in range(9):
     u=x+(i%3-1)*.842;v=y+(i//3-1)*.39
     k.b(u,v,.888,.723,.334,.063,'dfca9e',WOOD)
     for h in range(3):
      k.post(u+.179*(h-1),v+.056*cos(i),.953,.068+.031*sin(i+j+h),.138+.054*cos(i*3+h*7+j*4),('a57d59','6b7274','ae956f','7b624a','c7bfaa')[(h+j+i)%5],STONE)
     k.b(u,v-.103,.951,.347,.075,.017,CHALK,PAINT)
    for i in(-1,1):
     k.b(x+i*1.33,y,.886,.034,1.21,.613,'a9bac3',GLAZE)
     k.b(x,y+i*.589,.886,2.663,.032,.613,'a9bac3',GLAZE)
    k.b(x,y,1.492,2.702,1.191,.036,'a7c4cf',GLAZE)
   elif theme==0:
    for i in (-1,1):
     x1=x+i*.668
     k.b(x1,y,.887,1.145,.896,.146,'456778',PAINT)
     for t in(-1,1):
      for r in(-1,1):k.bar((x1+.42*t,y+.332*r,1.028),(x1+.118*t,y+.1*r,2.31),.032,'d1a34a',METAL)
     for v in range(6):
      for r in (-1,1):k.b(x1,y+(.33-.036*v)*r,1.043+.192*v,.865-.092*v,.039,.046,'757d83',METAL)
     k.b(x1,y,2.308,.365,.293,.125,'596972',METAL)
     k.post(x1,y,1.025,.026,1.278,'c05138')
   else:
    k.b(x,y,.885,1.984,.833,.146,'1d6868',METAL)
    k.b(x-.627,y,1.021,.587,.736,.633,'688f8b',METAL)
    k.b(x+.701,y,1.021,.471,.687,.508,'68918e',METAL)
    for h in range(3):
     k.b(x+.073,y+.242*(h-1),1.058,1.079,.067,.064,'bfc9c7',STEEL)
    k.bar((x-.487,y,1.368),(x+.516,y,1.368),.124,'b8c1c4',STEEL)
    k.b(x-.622,y-.372,1.278,.356,.026,.261,'182d37',SCREEN)
    for h in(-1,1):k.post(x+.731+.079*h,y,1.531,.046,.073,'a94a37' if h>0 else '52a471',METAL)
   k.inc('exhibits')
  poster(k,(W/2-.092)*a,D-.993,1.594,-a*pi/2,1.619,.922,'实训须知')
 return k

