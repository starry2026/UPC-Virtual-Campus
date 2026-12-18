# The hand-modelled coastal road has its own stationing after survey().
from shapely.geometry import box as bb
coastRoad=bb(-2150,survey(-226),2150,survey(-178))
coastWalk=bb(-2150,survey(-235.5),2150,survey(-226))
wx,wy=-836,-304
boardwalk=Polygon([(x,survey(beach(x))+10)for x in range(-1116,-687,3)]+[(-687,-276),(-1116,-276)]).buffer(0)
roofpoly(boardwalk,.794,'bcb6a8',28)
# A separate public frontage on the land between the sidewalk and beach.
for k,(xx,yy,w0,d0)in enumerate([(-758,-304,97,43),(-982,-297,105,29),(-1074,-297,63,27),(-883,-295,37,20)]):
 block('海上嘉年华',xx,yy,w0,d0,3,0,3)
 facade=yy+d0/2
 for unit in range(max(1,int(w0/13))):
  xx1=xx-w0/2+6+12*unit
  box(xx1,yy+d0*.34,10.73,4.68,2.7,1.18,'99a39f',27)
  for k1 in [-1,1]:
   cyl(xx1+k1,yy+d0*.34,11.91,.87,.13,'46565a',27,14)
   for m1 in range(-2,3):box(xx1+k1,yy+d0*.34+m1*.29,12.04,1.22,.063,.039,'b6bcb9',27)
 for s1 in (-1,1):
  box(xx+s1*(w0/2-.22),yy,10.5,.26,d0,.56,'e0dbce',15)
  box(xx,yy+s1*(d0/2-.22),10.5,w0,.26,.56,'e0dbce',15)
 for side in [-1,1]:
  for j in range(3):
   h0=.8+j*3.12
   box(xx,yy+side*(d0/2+1.93),h0,w0-2.7,.23,2.65,'365461',3)
   box(xx,yy+side*(d0/2+2.09),h0+2.49,w0+.24,.65,.49,'e4ddcb',15)
   for dist0 in np.linspace(-w0/2+1.53,w0/2-1.53,int(w0/2.24)):
    box(xx+dist0,yy+side*(d0/2+2.08),h0,.095,.16,2.58,'aeb1aa',27)
  for dist0 in np.linspace(-w0/2+1.16,w0/2-1.16,int(w0/7.5)+1):
   box(xx+dist0,yy+side*(d0/2+2.13),.75,.47,.47,9.85,'ddd5bf',15)
 for dist0 in np.arange(-w0/2+6,w0/2-2,10.2):
  box(xx+dist0,facade+3.06,3.64,9.94,2.19,.16,'526668',27)
  box(xx+dist0,facade+4.16,3.49,9.94,.12,.33,('906747','345959','996843','4c625e')[k],27)
  for s0 in (-1,1):
   box(xx+dist0+s0*.73,facade+2.31,.81,1.4,.13,2.44,'284654',3)
   box(xx+dist0+s0*.15,facade+2.45,1.51,.047,.12,.9,'d7cdc2',27)
  for s0 in (-1,1):box(xx+dist0+s0*3.74,facade+2.77,3.57,.091,2.54,.14,'535959',27)
for r0,h0,c0 in [(17,.835,'928c7c'),(16.35,.853,'d7cfbb'),(13,.872,'a9aba5')]:
 cyl(wx,wy,.71,r0,h0-.71,c0,28,64)
for dx0 in (-1,1):
 for n0 in (0,1):box(wx+dx0*6.21,wy-dx0*3.22,.85+n0*.49,3.66-.55*n0,3.66-.55*n0,.49,'d7d1c2',15)
for i0 in range(30):
 x0=-1109+14*i0
 if abs(x0-wx)<19:continue
 cyl(x0,-277.2,.7,.078,4.14,'414c51',27,8)
 cyl(x0,-277.2,4.84,.296,.24,'e2dac1',27,12)
 cyl(x0,-277.2,5.06,.37,.084,'445456',27,12)
 if i0%2:continue
 box(x0+3.9,-277.46,.73,5.5,1.36,.45,'a7a598',15)
 for j in range(6):ball(x0+1.65+j*.91,-277.46,1.32,.61,.6,.48,'557545',4,7,.16)
for boxName,polygon,height in cityplan:
 if boxName=='海上嘉年华':
  footprint0=Polygon(polygon).buffer(2.55)
  assert not footprint0.intersects(coastWalk.union(coastRoad))
  assert boardwalk.covers(footprint0),boxName


