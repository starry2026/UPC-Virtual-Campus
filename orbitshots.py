"""Render stills with the live camera, surface and atmosphere shaders."""
import sys, time, ctypes
from pathlib import Path
from types import SimpleNamespace
from math import radians
from PIL import Image
from game import Game, pg
from orbits import NAMES,WEATHER
CAMS=[
 (-27,184,46,1,12.6),(-11.58,-211.3,2.05,0,13.5),(-66,253,47,4,12),
 (-178,280,44,0,10),(-162,36,61,-8,9),(-47,-330,18,8,12),(-328,361,19,0,15.8),
 (16,219,2.2,355,12),(0,-261,9,0,11),(19,38,21,0,14),(-72.5,213,2.,5,14),
 (8,-113,26,0,12),(-522,-533,105,26,5),(390,53,20,-5,12),(2,-83,1.79,0,10),
 (-60,284,4,6,16),(380,-238,4.1,-3,10),(-81,191,3.71,0,6),
 (-76.5,218,1.78,1,-3),(-58,276,3.5,0,10),(-8,-191,12,319,10)]
def shoot(g,out,draft):
 out.mkdir(exist_ok=True,parents=True);g.mute=True
 r=g.renderer
 shots=[(5,0,0),(6,0,5),(7,0,6),(8,0,11),(0,1,18),(0,2,18),(5,2,8),(7,1,10),(4,0,0)]
 if draft:shots=[(5+k%4,0,k) for k in range(len(CAMS))]
 for j,(i,weather,spot) in enumerate(shots):
  x,y,z,a,h=CAMS[spot]
  t=time.perf_counter()
  r.set_sky(i);r.weather.set(weather,True)
  cam=SimpleNamespace(x=x,y=y,eye=z,yaw=radians(a),pitch=radians(h))
  r.fx=1.008 if i==7 else .8391
  r.draw(cam,3.35);r.ctx.finish()
  name=str(j) if draft else str(j+1)+'  '+NAMES[i]+' · '+WEATHER[weather]
  img=out/(name+'.jpg')
  r.capture(img);pg.display.flip()
  assert r.ctx.error=='GL_NO_ERROR'
  assert Image.open(img).size==g.size
  print(name,g.size,round(time.perf_counter()-t,2),'seconds',flush=True)
if __name__=='__main__':
 draft='--draft' in sys.argv
 try:shoot(Game(True,photo=not draft),Path(sys.argv[-1]),draft)
 finally:pg.quit()

