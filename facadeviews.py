"""Deterministic, in-engine material review path. Captures the live HDR post pass."""
from pathlib import Path
import sys,math,time
from math import sin,cos,atan2,hypot
from game import Game,pg
def run(q):
 q.mkdir(exist_ok=True,parents=True)
 sys.argv.append('--roam-test')
 g=Game(True);a=g.rooms;r=g.renderer;p=g.player
 g.switch('play');g.hidden=True;r.set_sky(0);t=time.perf_counter()
 seq=[]
 def snap(i):
  cam=a.pose()if a.active else p
  r.draw(cam,4.71);r.capture(q/(str(i)+'.jpg'))
  assert r.ctx.error=='GL_NO_ERROR',i
  pg.event.pump()
 def toward(i,idx,u,v,h,tx,ty,th,fx):
  a.outdoors(p,idx,True);e=a.doors[idx];X,Y,Z,w=e['world']
  p.x=X+u*cos(w)-v*sin(w);p.y=Y+v*cos(w)+u*sin(w);p.z=Z+h-1.637;p.eye=Z+h
  p.yaw=atan2(tx-u,ty-v)-w;p.pitch=atan2(th-h,hypot(tx-u,ty-v));r.fx=fx
  snap(i)
 ids=[12,2,29,105,104,108,39,110,1,93,0,40]
 for j,idx in enumerate(ids):
  toward(j,idx,-8.,-16.,2.01,4.,0.,7.7,.953)
  toward(j+12,idx,-3.1,-5.27,1.674,.0,.0,2.432,.924)
  toward(j+24,idx,-7.2,-3.92,6.33,-4.,0.,6.32,.844)
 for j,idx in enumerate((12,2,104,108,105,121,120,123)):
  a.outdoors(p,idx,True);p.pitch+=.062;r.fx=.973;snap(j+36)
 for j,k in enumerate((27,1,5,2,10,4,6,9)):
  a.enter(a.bld[k]['doors'][0]);r.fx=1.093
  if a.plan['rooms']:a.jump_room(dorm_only=a.b['kind']=='dorm')
  snap(j+44)
 for j,mode in enumerate((1,2,5,8)):
  r.set_sky(mode)
  toward(52+j,12,-8.,-16.,2.,4.,0.,7.5,.953)
  toward(56+j,104,5.,-18.,1.7,0.,0.,6.5,.903)
 print('views',60,'seconds',round(time.perf_counter()-t,1),r.ctx.error);pg.quit()
if __name__=='__main__':run(Path(sys.argv[1]))

