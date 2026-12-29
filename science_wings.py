"""Lab wings. Entrances use the placed portal coordinates. Peripheral
pieces follow the exterior geometry in extension.py, labs.py and labfacades.py.
Open paths under the upper links are preserved at street level.
"""
from academic_bays import *
from shapely.geometry import Point

def scaffold(api,j,shape,core,side=1,depth=8.13,style=2):
 l,b,r,t=shape.bounds
 q=Floor(api,j,2*max(-l,r)+.751,2*max(-b,t)+.751,1.97,core,side,depth)
 for e,n,m,x,y in q.gates:
  assert shape.boundary.distance(Point(x,y))<.018,(api.b['id'],e['id'],x,y)
  q.exit(e,x,y,n,m)
 build_skin(q,shape,style)
 k=q.shell;H=q.H
 for x in np.arange(-110.,119.,5.024):
  for y in np.arange(-69.,71.,5.251):
   if not shape.contains(rectangle(x-1.37,y-.34,x+1.37,y+.34)):continue
   if rectangle(*q.sbox).contains(Point(x,y)):continue
   light(k,x,y,H-.16,2.346,.241)
 for y in (-1.259,1.259):
  lines=shape.intersection(LineString([(-180.,y),(180.,y)]))
  for p in getattr(lines,'geoms',[lines]):
   if p.length<1.:continue
   u,v=p.bounds[0],p.bounds[2]
   k.b(.5*(u+v),y,.002,v-u,.061,.004,'7c8e8d',STONE)
 return q
def postmark(f,x,y,title,tone='284e64',a=0.):
 way(f.shell,x,y,f.H,title,tone,a,min(5.66,max(2.96,len(title)*.399)),min(3.1,f.H-.671))

def point(api,n):
 e=next(q for q in api.doors if q['id']==n)
 return api.orientation(api.b,e)[:2]

def engineering(api,j):
 bid=api.b['id']
 if bid==10:return tower_e(api,j)
 code='DCBA'[bid-44]
 theme={44:'bridge',45:'geo',46:'rig',47:'material'}[bid]
 focus={44:'结构与建造',45:'地质与勘探',46:'石油工程',47:'化工与材料'}[bid]
 x0,y0=point(api,bid-9)
 shift=22. if bid==47 else 0.
 sw=shift-15.;se=shift+14.824
 upper,lower=35.62,-13.591
 left=-6.93 if bid==47 else -26.221 if bid==44 else -29.469
 right=36.824 if bid==47 else 58.461
 if not j and bid!=47:
  # The ground-level service lane separates a detached strip of the
  # southern bar. Only the connected gallery above reaches that strip.
  right={44:-449.,45:-359.,46:-272.}[bid]-api.b['base'][0]-5.85
 shape=unary_union([rectangle(-58.02+shift,18.649,se,upper),rectangle(sw,lower,se,19.042),rectangle(left,y0,right,lower)])
 f=scaffold(api,j,shape,shift+9.441)
 k=f.shell;H=f.H
 f.p['story']=code+'座 · '+focus+('展示与交流' if j==0 else '教学区')
 choices=[theme,'data','studio','work','map',theme,'tech']
 for i,x in enumerate((-50.34,-36.235,-22.13,-8.025,6.08)):
  bay(f,x+shift,22.482,1,choices[(i+j)%7],13.949,12.657)
 if bid!=47:
  bay(f,-18.686,-20.93,-1,theme if not j else 'studio',13.162,13.637)
  if j:
   for i,x in enumerate((37.652,51.019)):
    bay(f,x,-20.93,-1,choices[(1+i+j)%7],12.82,13.638)
   u={44:-449.,45:-359.,46:-272.}[bid]-api.b['base'][0]
   postmark(f,u,-17.347,'架空连廊    '+code+' 座','315e65',pi/2)
   k.b(u,-24.441,.005,10.511,20.151,.013,'b2b6ae',STONE)
   for t in (-1,1):
    bench(k,u+t*3.733,-31.49,4,0)
    for i in range(7):k.b(u+t*5.306,-34.+i*3.014,H-.377,.174,.271,.338,'96a8ae',METAL)
   f.zone('架空连廊','rest',(u-5.633,y0+.217,u+5.633,lower),(u,-18.017,2.372,-.104))
 else:
  bay(f,.487,-20.939,-1,theme if not j else 'map',13.125,13.746)
 # Exhibition / model islands flank the main entrance instead of turning
 # the entrance into one more teaching bay.
 for x in ((x0-4.151,x0+6.051)if bid!=47 else (x0-6.611,x0+6.615)):
  for ii in range(2):
   f.add(demo_piece,theme if ii==0 else 'tech',x=x,y=y0+5.754+ii*5.434,r=pi/2)
 postmark(f,x0,y0+3.386,'工科实验楼   '+code+' 座',SCHEMES[theme][1])
 f.zone(code+' 座 · '+focus+'展厅','maker',(x0-3.351,y0+.031,x0+3.354,-14.241),(x0,y0+1.938,-.198,-.078))
 if j%2:bay(f,shift-6.992,3.446,1,theme,13.714,12.334)
 else:
  for m in (-1,1):
   for i,v in enumerate((4.681,9.882,15.235)):f.add(demo_piece,theme if i!=1 else 'model',x=shift-6.489+3.113*m,y=v)
  postmark(f,shift-6.48,2.12,'教学成果展示')
  f.zone('教学成果陈列','maker',(shift-13.32,2.165,shift+.16,17.052),(shift-6.523,2.592,.171,-.128))
 for t in (-1,1):
  bench(k,shift+t*9.388,-10.814,5,pi)
  plant(k,shift+t*11.454,-10.728,1.316)
 for xx in (shift-11.65,shift+12.17):
  for yy in (-7.013,14.413):
   if yy>0 and xx<shift:continue
   pillar(k,xx,yy,H,'e1dfd6','7f918d')
 if bid==47:
  # Mobile display boards in the hall used for exhibitions and career events.
  for i in (-1,1):
   x=x0+7.681*i
   k.b(x,-16.664,0,.872,2.533,.088,FRAME,METAL)
   k.b(x,-16.664,.082,.097,2.28,2.084,'e1dbc5',PAINT)
   poster(k,x-.068*i,-16.664,1.346,-i*pi/2,2.116,1.24,'学生作品' if i<0 else '校园招聘')
   k.stop(x,-16.664,.872,2.533)
 return f

def tower_e(api,j):
 x,y=point(api,39)
 base=rectangle(-28.596,-18.776,28.493,y)
 if j<5:
  base=unary_union([base,rectangle(28.27,-29.248,57.28,14.863),rectangle(-25.63,-30.43,48.083,-18.174)])
 f=scaffold(api,j,base,8.164)
 f.p['story']='E 座 · '+('裙房与塔楼' if j<5 else '塔楼研讨区' if j>13 else '塔楼教学区')
 choices=['tech','data','model','studio','work','map']
 for i,x0 in enumerate((-21.129,-7.354,6.419,20.188)):
  bay(f,x0,-4.253,-1,choices[(i+j)%6])
 for i,x0 in enumerate((-20.374,20.511)):
  bay(f,x0,5.321,1,choices[(i+j+3)%6])
 if j<5:
  for s in (-1,1):
   for x0 in (35.926,49.639):bay(f,x0,3.11*s,s,choices[(int(s*2)+j)%6],13.09,11.411)
  for x0 in (-19.211,-5.673,7.866,21.404,34.942,47.96):
   f.add(demo_piece,'model' if x0>0 else 'tech',x=x0,y=-24.612)
  f.zone('裙房陈列走廊','maker',(-23.6,-28.54,52.417,-19.463),(1.793,-21.357,1.816,-.153))
  postmark(f,29.706,.042,'裙房    展览区','305765',-pi/2)
 k=f.shell
 bench(k,-11.476,10.541,5,-pi/2)
 plant(k,-11.542,12.792,1.324)
 f.add(demo_piece,'model',x=-7.376,y=10.325)
 postmark(f,x,15.145,'工科实验楼   E 座','325366',pi)
 f.zone('E 座 · 门厅','desk',(-13.1,1.041,4.77,y-.034),(x,15.947,3.709,-.155))
 return f

