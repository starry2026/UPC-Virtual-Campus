"""Illustrative teaching exhibits in the third-floor petroleum gallery."""
from campus_spaces import *
def sample_case(kind):
 k=Kit('展柜 · '+('地层剖面','岩芯观察','油藏构造','钻探工具')[kind])
 k.b(0,0,0,3.449,1.22,.161,'434e4e',STONE)
 k.b(0,0,.147,3.33,1.103,.573,'906842',WOOD)
 k.b(0,0,.706,3.523,1.291,.113,'e8dbc1',STONE)
 k.b(0,.556,.813,3.516,.073,1.373,'254b59',PAINT)
 k.b(0,-.594,.829,3.482,.039,1.329,'a6c9c7',GLAZE)
 k.b(0,0,2.176,3.549,1.296,.099,'5b675d',METAL)
 for s in (-1,1):
  k.b(1.711*s,0,.806,.067,1.155,1.412,'b1c5c7',GLAZE)
  k.b(1.718*s,-.586,.816,.041,.043,1.36,'ac8b60',METAL)
  k.b(0,.384*s,2.129,3.126,.067,.041,'fff0cb',LIGHT)
  k.b(0,-.617,.826,3.5,.036,.041,'846043',METAL)
 labels=['地层剖面','岩芯观察','油藏构造','钻探工具']
 k.tag(0,-.577,.418,1.874,.272,labels[kind],'294c53','ffe5a0')
 k.stop(0,0,3.568,1.32)
 stone=['8f5032','bd8551','846858','7e7a6e','d2b683','b69f7e','8c5546','cea660']
 if kind in (0,2):
  for i in range(31):
   u=(i-15)*.1
   bump=(.084*cos(i*.365)+.058*sin(i*.154)) if not kind else .268*(1-(u/1.55)**2)
   for j in range(8):
    t=.859+j*.104+bump*.76
    c=stone[(j+kind)%8]
    if kind==2 and j in (3,4) and abs(u)<.71:c='2b3330'
    k.b(u,0,t,.1,.763,.106,c,STONE)
   k.b(u,.37,.818,.099,.043,1.175,'dfcda5',PAINT)
 else:
  for i in range(8):
   u=(i-3.5)*.376
   if kind==1:
    for j in range(4):
     k.post(u,.014,.832+.249*j,.13,.243,stone[(i*2+3*j)%8],STONE)
     k.b(u,-.219,.875+.249*j,.196,.017,.029,'ecdec6',CLOTH)
   else:
    k.post(u,.008,.829,.062,1.043,'9a9d98',STEEL)
    for n in range(3):
     k.post(u,.008,.941+n*.29,.093,.087,'69533f',METAL)
    for j in range(6):
     a=j*pi/3
     k.post(u+.088*cos(a),.088*sin(a),1.776,.044,.179,'d4984c',METAL)
   k.b(u,-.382,.832,.313,.16,.038,'eee2bc',CLOTH)
 return k
def south_gallery(f,fits):
 k=f.shell;H=f.H
 for j,y in enumerate((-14.41,-21.941,-28.2)):
  for i,x in enumerate((-14.,-8.32,-2.64,3.04,8.72,14.4,20.08,25.76)):
   if not fits(x,y,4.24,3.34) or abs(x+14.)<.1 and j==0:continue
   f.add(sample_case,(i+j)%4,x=x,y=y)
   k.b(x,y,3.31,3.27,.103,.069,'425355',METAL)
   for s in (-1,1):
    k.post(x+s*1.523,y,3.384,.016,H-3.516,FRAME)
    k.b(x+s*1.22,y-.061,3.17,.124,.232,.133,'ffe4b3',LIGHT)
 for x,t in ((-3.1,'勘探工具'),(14.331,'地层与岩芯')):
  way(k,x,-9.72,H,t,'25505d',pi,3.12,2.963)
 for i in range(6):
  k.b(-14.973+6.543*i,-17.245,.002,5.425,.064,.006,'a87e4e',STONE)
 f.zone('地层与岩芯样品','heritage',(8.6,-33.,32.,-6.),(13.234,-18.117,.37,-.095))
 f.zone('勘探装备与工具','heritage',(-16.,-32.,8.6,-6.),(-1.954,-25.714,-.172,-.08))

