"""Position-driven contact events for the desktop walker and guided routes."""
import json,gzip,random
from pathlib import Path
import numpy as np
from math import hypot,exp
from passage import local,uv
DATA=Path(__file__).resolve().parent/'data'
def limit(v):return min(1.,max(0.,v))
class Footfalls:
 def __init__(self):
  self.grid=np.frombuffer(gzip.open(DATA/'steps/paths.gz').read(),'u1').reshape(3600,4896)
  self.clips=json.loads((DATA/'steps/index.json').read_text('utf8'))
  self.previous=0.;self.hand=0;self.speed=0.;self.idle=.54
  self.phase=.734;self.last=None;self.queued={};self.rng=random.Random(150967)
  self.footTime=.61;self.airborne=0.;self.count=0
 def surface(self,p,a,weather):
  if a is not None and a.active:
   if a.flight!=None:return 'stair'
   if a.b['id']in(34,35,65):
    e=a.doors[a.b['doors'][0]]
    if local(e,a.x,a.y)[1]<1.8:return 'metal'
   room=a.current()
   if room:
    if room[4]=='dorm':return 'tile' if abs(a.y)>a.plan['hall']+7.29 else 'room'
    if room[4]in ('reading','guest','meeting','library'):return 'wood'
    if room[4]in ('wash','shower'):return 'tile'
    return 'room'
   if a.b['kind']=='gym':return 'wood'
   if a.b['kind']in ('pool','library','dining','fitness'):return 'hall'
   if a.plan['hall']or a.b['kind']=='link':return 'tile'
   return 'room'
  x,y=p.x,p.y
  if p.threshold and abs(uv(p.threshold,x,y)[1])<.862:return 'tile'
  j=int((x+640)*3);k=int((y+390)*3)
  v=int(self.grid[k,j])if 0<=j<4896 and 0<=k<3600 else 0
  if weather[1]>.375:return 'snow'
  if -175<x< -153 and y< -318:return 'wood'
  if v==2:return 'wood'
  if v==1:return 'grass'
  if weather[0]>.289:return 'wet'
  if y< -296 or x>530 and y>60:return 'gravel'
  return 'paving'
 def sample(self,tag):
  q=self.queued.setdefault(tag,[])
  if not q:
   q.extend(range(len(self.clips[tag])));self.rng.shuffle(q)
   if self.last==(tag,q[-1]):q[0],q[-1]=q[-1],q[0]
  j=q.pop();self.last=(tag,j);self.hand=1-self.hand;self.count+=1
  return j
 def update(self,p,a,weather,dt,muted):
  dt=max(.00001,min(.08,dt))
  distance=p.dist-self.previous;self.previous=p.dist
  self.footTime+=dt
  inside=a is not None and a.active
  if muted or p.flying or distance<-.004 or distance>.624 or (inside and a.riding):
   self.speed=0.;self.phase=.753;self.idle=.5;self.airborne=0.;return
  if not inside and not p.on:
   self.airborne+=dt;return
  landing=self.airborne>.221;self.airborne=0.
  speed=max(0.,distance/dt)
  self.speed+=(speed-self.speed)*(1.-exp(-dt*11.74))
  if speed<.225 and not landing:
   self.idle+=dt
   if self.idle>.274:self.phase=.753;self.speed=0.
   return
  self.idle=0.
  stairs=inside and a.flight!=None
  cadence=1.348+.191*self.speed+.503*limit((self.speed-3.34)/1.58)
  if inside:cadence+=.076+.366*limit((self.speed-2.68)/1.33)
  if stairs:cadence+=.221
  step=max(.627,min(2.21,self.speed/cadence))
  self.phase+=max(0.,distance)/step
  if (self.phase<1 and not landing) or self.footTime<.204:return
  self.footTime=0.
  self.phase=0. if landing else max(0.,min(.12,self.phase-1.))
  tag=self.surface(p,a,weather);idx=self.sample(tag)
  fast=limit((speed-(2.41 if inside else 3.45))/(1.718 if inside else 3.01))
  gain=(.338+.082*fast)*(.929+.136*self.rng.random())
  if landing:gain=.531
  if tag=='wet':gain*=.826+.153*weather[0]
  pan=(1 if self.hand else -1)*(.08+.055*self.rng.random())
  return tag,idx,gain,pan
class Sound:
 def __init__(self):
  import pygame as pg
  self.ready=False;self.indoors=0.;self.silenced=False
  self.steps=Footfalls()
  try:
   pg.mixer.init(frequency=24000,size=-16,channels=2,buffer=512)
   pg.mixer.set_num_channels(14);pg.mixer.set_reserved(5)
   self.air,self.water=[pg.mixer.Sound(DATA/(f+'.wav')) for f in ('park','sea')]
   self.drizzle,self.snow=[pg.mixer.Sound(DATA/'orbit'/(f+'.wav'))for f in ('rain','snow')]
   self.loops=[self.air,self.water,self.drizzle,self.snow]
   bank=np.frombuffer(gzip.open(DATA/'steps/bank.gz').read(),'<i2')
   self.sounds={name:[pg.sndarray.make_sound(np.repeat(bank[start:start+n,None],2,axis=1))for start,n in clips]for name,clips in self.steps.clips.items()}
   self.voices=[pg.mixer.Channel(k)for k in range(5,12)]
   for i,fx in enumerate(self.loops):
    fx.set_volume(0);pg.mixer.Channel(i).play(fx,loops=-1)
   self.ready=True
  except pg.error:pass
 def update(self,p,off,weather,a,dt,mode):
  if not self.ready:return
  self.indoors+=(float(a.active)-self.indoors)*(1.-exp(-dt*4.7))
  rain,snow=weather
  ext=1.-self.indoors
  night=mode in (9,10)
  air=(.172 if night else .358)*(.884*ext+.116)*max(.0,1.-.942*(rain+snow))
  ocean=.5*limit((-p.y-222)/106)*ext
  gains=(0. if p.flying else air,0. if p.flying else ocean,.249*rain*(.22+.78*ext),.115*snow*(.139+.861*ext))
  for fx,amp in zip(self.loops,gains):fx.set_volume(0. if off else amp)
  if off or p.flying:
   if not self.silenced:
    for channel in self.voices:channel.fadeout(37)
   self.silenced=True
  else:self.silenced=False
  ev=self.steps.update(p,a,weather,dt,off)
  if ev:
   tile,j,vol,pan=ev
   channel=self.voices[self.steps.count%len(self.voices)]
   channel.set_volume(vol*(1-pan),vol*(1+pan))
   channel.play(self.sounds[tile][j])

