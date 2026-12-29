from orbits import NAMES,WEATHER,DEFAULT
import sys,os,time,traceback,ctypes
from pathlib import Path
from types import SimpleNamespace
os.environ['PYGAME_HIDE_SUPPORT_PROMPT']='1'
os.environ.setdefault('SDL_VIDEO_CENTERED','1')
import pygame as pg
from engine import Campus,DATA
from walk import Player,World,SPOTS,pi,radians
from ui import Interface
from movement import Movement
import roomactions
import json
FINISHVIEWS=json.loads((DATA/'finishviews.json').read_text('utf8'))
ROADVIEWS=json.loads((DATA/'avenueviews.json').read_text('utf8'))
CAPTION='唐岛湾漫游  /  空间重构版  ·  唐岛湾校区  ·  中国石油大学（华东）'
from footsteps import Sound
def init(test=False,photo=False):
 pg.display.init()
 sw,sh=pg.display.get_desktop_sizes()[0]
 w=min(1920,sw*.84,sh*.82*16/9);w=max(640,int(w//16)*16)
 size=((1920,1080) if "--room-benchmark" in sys.argv or "--weather-test" in sys.argv or "--roam-test" in sys.argv or "--sky-check" in sys.argv else (1280,720)) if test else (w,w*9//16)
 if test and photo:size=(3840,2160)
 pg.display.set_caption(CAPTION)
 pg.display.set_icon(pg.image.load(DATA/'icon.png'))
 pg.display.gl_set_attribute(pg.GL_CONTEXT_MAJOR_VERSION,3)
 pg.display.gl_set_attribute(pg.GL_CONTEXT_MINOR_VERSION,3)
 pg.display.gl_set_attribute(pg.GL_CONTEXT_PROFILE_MASK,pg.GL_CONTEXT_PROFILE_CORE)
 pg.display.gl_set_attribute(pg.GL_DEPTH_SIZE,24)
 pg.display.set_mode(size,pg.OPENGL|pg.DOUBLEBUF|(pg.HIDDEN if test else pg.RESIZABLE))
 return size
class Game:
 def __init__(self,test=False,photo=False):
  self.test=test;self.size=init(test,photo)
  self.win=pg.Window.from_display_module()
  pg.key.stop_text_input()
  self.move=Movement();self.status='';self.blocked=0.
  self.renderer=Campus(self.size if test else (1920,1080))
  self.hud=Interface((1280,720))
  self.hud.quality=self.renderer.lighting.quality
  self.qtime=0;self.skyuntil=0.
  self.hud.env=self.renderer.skies.mode
  pg.display.set_caption(CAPTION+'    /    '+NAMES[self.hud.env])
  self.player=Player(World())
  roomactions.install(self)
  self.sound=Sound()
  self.title=SimpleNamespace(x=-27,y=184,eye=37,yaw=radians(-5),pitch=radians(10.45))
  self.mode='start';self.prev='start';self.hidden=False;self.full=False;self.mute=not self.sound.ready
  self.sens=.002;self.running=True;self.clock=pg.time.Clock()
  self.t=0.;self.playtime=0.;self.started=False;self.skipmouse=0;self.jump=False;self.lastsize=None
 def switch(self,mode):
  if mode=='map':self.prev=self.mode;self.hud.page=0
  self.player.vertical.clear();self.player.velocity[:]=0;self.hud.atlas.drag=None
  if mode=='map':
   self.hud.atlas.reset()
   if not self.hud.atlas.inside(self.hud.atlas.project(self.player.x,self.player.y)):
    self.hud.atlas.x=self.player.x;self.hud.atlas.y=self.player.y;self.hud.atlas.clamp()
  self.mode=mode;self.jump=False;self.hud.last=None
  self.move.clear();self.blocked=0;self.status=''
  pg.key.stop_text_input()
  if mode=='play':self.started=True
  grab=(mode=='play' and not self.test)
  pg.event.set_grab(grab);pg.mouse.set_visible(not grab)
  pg.mouse.get_rel();self.skipmouse=2
 def action(self,key):
  if roomactions.action(self,key):return
  if isinstance(key,tuple) and key[0]=='fly':
   x,y=key[1:];self.player.flyto(max(-1170,min(1180,x)),max(-708,min(1270,y-90)),142,0,-55);self.switch('play');return
  if key in ('weather','prevWeather') or (isinstance(key,tuple) and key[0]=='weather'):
   j=key[1] if isinstance(key,tuple) else self.hud.weather+(1 if key=='weather' else -1)
   self.hud.weather=self.renderer.weather.set(j)
   self.hud.last=None;self.skyuntil=self.t+2.9
   pg.display.set_caption(CAPTION+'    /    '+NAMES[self.hud.env]+'    ·    '+WEATHER[self.hud.weather])
   return
  if key in ('sky','lastsky'):
   k=(self.hud.env+(1 if key=='sky' else -1))%len(NAMES)
   self.renderer.set_sky(k);self.hud.env=k;self.hud.last=None
   self.skyuntil=self.t+2.9;self.skipmouse=1
   pg.display.set_caption(CAPTION+'    /    '+NAMES[k]+'    ·    '+WEATHER[self.hud.weather])
   return
  if key=='quality':
   light=self.renderer.lighting
   if light.quality:
    light.quality=3-light.quality
    self.hud.quality=light.quality
    self.hud.last=None
    self.qtime=self.t+1.8
   return
  if key=='flight':
   if self.player.flying:self.player.land()
   else:self.player.launch(not self.started)
   self.switch('play')
  elif key in ('plus','minus','center'):
   if key=='center':self.hud.atlas.reset()
   else:self.hud.atlas.zoom(1 if key=='plus' else -1)
   self.hud.last=None
  elif key=='quit':self.running=False
  elif key=='go':self.switch('play')
  elif key=='back':self.switch(self.prev)
  elif key=='mute':self.mute=not self.mute
  elif key=='map':self.switch('map')
  elif key in ['next','prev']:
   self.hud.page=(self.hud.page+(1 if key=='next' else -1))%4;self.hud.last=None
  elif key=='slower':self.sens=max(.0006,self.sens-.0002)
  elif key=='faster':self.sens=min(.004,self.sens+.0002)
  elif isinstance(key,int):
   self.player.goto(key);self.switch('play')
 def point(self,pos):
  x,y,w,h=self.viewport()
  return (pos[0]-x)*1280/w,(pos[1]-y)*720/h
 def viewport(self):
  W,H=self.win.size
  k=max(1,min(W/16,H/9));w,h=int(k*16),int(k*9)
  return (W-w)//2,(H-h)//2,w,h
 def event(self,e):
  if e.type==pg.QUIT:self.running=False
  if e.type==pg.WINDOWFOCUSLOST:
   self.move.clear()
   if self.mode=='play':self.switch('pause')
  if e.type==pg.WINDOWFOCUSGAINED:pg.key.stop_text_input()
  a=self.hud.atlas;p=self.player
  if roomactions.event(self,e):return
  if self.mode=='map':
   if e.type==pg.MOUSEWHEEL:
    pt=self.point(pg.mouse.get_pos())
    if a.inside(pt):a.zoom(e.y,pt);self.hud.last=None
    else:self.action('next' if e.y<0 else 'prev')
   if e.type==pg.MOUSEBUTTONDOWN and a.inside(self.point(e.pos)):
    pt=self.point(e.pos)
    if e.button==1:a.drag=(pt,pt,self.hud.action(pt))
    if e.button==3:self.action(('fly',*a.inverse(*pt)))
    return
   if e.type==pg.MOUSEMOTION and a.drag:
    pt=self.point(e.pos);first,last,hit=a.drag
    if abs(pt[0]-first[0])+abs(pt[1]-first[1])>4:hit=None
    a.pan(pt[0]-last[0],pt[1]-last[1]);a.drag=(first,pt,hit);self.hud.last=None
   if e.type==pg.MOUSEBUTTONUP and e.button==1 and a.drag:
    hit=a.drag[2];a.drag=None
    if hit!=None:self.action(hit)
    return
  if self.mode=='play' and p.flying:
   if e.type==pg.MOUSEWHEEL:p.speed=min(3,max(.25,p.speed*1.26**e.y))
   if e.type in (pg.KEYUP,pg.KEYDOWN) and p.keyupdown(e):return
  if e.type==pg.KEYUP:self.move.change(e)
  if e.type==pg.MOUSEBUTTONDOWN and e.button==1 and self.mode!='play':
   self.action(self.hud.action(self.point(e.pos)))
  if e.type==pg.KEYDOWN:
   k=e.key
   if self.mode!='map':
    if self.mode=='play' and self.move.change(e):return
    if self.mode in ('start','pause') and k in (pg.K_w,pg.K_a,pg.K_s,pg.K_d,pg.K_UP,pg.K_LEFT,pg.K_DOWN,pg.K_RIGHT):
     self.switch('play');self.move.change(e);return
   if k==pg.K_f and self.mode!='map' and not getattr(e,'repeat',False):self.action('flight')
   elif k in (pg.K_9,pg.K_KP9) and self.mode!='map' and not getattr(e,'repeat',False):
    self.action('prevWeather' if e.dict.get('mod',0)&pg.KMOD_SHIFT else 'weather')
   elif k==pg.K_x and self.mode!='map' and not getattr(e,'repeat',False):
    self.action('lastsky' if e.dict.get('mod',0)&pg.KMOD_SHIFT else 'sky')
   elif k in (pg.K_0,pg.K_KP0) and self.mode!='map':
    p.flyto(-76.5,218,1.78,1,-3);self.switch('play')
   elif k==pg.K_c and self.mode!='map':
    self.orbitview=(getattr(self,'orbitview',-1)+1)%5
    p.flyto(*[(-27,184,37,1,12.5),(-11.58,-211.3,2.45,0,14),(-66,253,85,2,17),(-178,280,44,0,9),(0,-257,28,0,8)][self.orbitview])
    self.switch('play')
   elif k==pg.K_z and self.mode!='map':
    self.logoview=(getattr(self,'logoview',-1)+1)%3
    p.flyto(*[(-23,-135.16,25.6,270,1),(-8,-191,12,319,10),(-22,-116,7,241,21)][self.logoview]);self.switch('play')
   elif k==pg.K_y and self.mode!='map' and not getattr(e,'repeat',False):self.action('quality')
   elif k==pg.K_l and self.mode=='play':p.labels=not p.labels;self.hud.last=None
   elif k==pg.K_HOME and self.mode=='play':p.flyto(167,212,1450,0,-89.5)
   elif k in (pg.K_F1,pg.K_F10):
    p.goto(15);p.x,p.y,theta,tilt=(276.33,25.46,90,1) if k==pg.K_F1 else (264.03,22.6,0,9)
    p.z=p.world.surface(p.x,p.y);p.eye=p.z+1.65;p.yaw=radians(theta);p.pitch=radians(tilt)
    self.switch('play')
   elif k==pg.K_i:
    from walk import ENTRANCES
    side=[v for v in ENTRANCES if v[0].endswith('侧门')]
    step=-1 if e.dict.get('mod',0)&pg.KMOD_SHIFT else 1
    self.sideIndex=(getattr(self,'sideIndex',0 if step<0 else -1)+step)%len(side)
    self.gateIndex=ENTRANCES.index(side[self.sideIndex])-1
    self.event(pg.event.Event(pg.KEYDOWN,key=pg.K_g,mod=0))
   elif k==pg.K_g:
    from walk import ENTRANCES
    self.gateIndex=(getattr(self,'gateIndex',0 if e.dict.get('mod',0)&pg.KMOD_SHIFT else -1)+(-1 if e.dict.get('mod',0)&pg.KMOD_SHIFT else 1))%len(ENTRANCES)
    self.nearIndex=self.gateIndex
    title,ex,ey,x,y,h,yaw,pitch=ENTRANCES[self.gateIndex]
    p.flying=False;p.on=True;p.velocity[:]=0;p.vertical.clear()
    p.x=x;p.y=y;p.z=p.world.surface(x,y);p.eye=p.z+1.65
    p.vx=p.vy=p.vz=p.dist=0.;p.yaw=radians(yaw);p.pitch=radians(pitch+3)
    p.viewName=(title,x,y);self.switch('play')
   elif k==pg.K_k:
    step=-1 if e.dict.get('mod',0)&pg.KMOD_SHIFT else 1
    self.finishIndex=(getattr(self,'finishIndex',0 if step<0 else -1)+step)%len(FINISHVIEWS)
    p.flyto(*FINISHVIEWS[self.finishIndex][1:]);self.switch('play')
   elif k==pg.K_p:
    step=-1 if e.dict.get('mod',0)&pg.KMOD_SHIFT else 1
    self.avenueIndex=(getattr(self,'avenueIndex',0 if step<0 else -1)+step)%len(ROADVIEWS)
    p.flyto(*ROADVIEWS[self.avenueIndex][1:]);self.switch('play')
   elif k==pg.K_t:
    self.hallIndex=(getattr(self,'hallIndex',-1)+1)%6
    p.flyto(*[(70, 247, 81, 335, -18), (-58, 276, 6, 0, 10), (12, 348, 7, 332, 6), (10, 78, 6, 90, 7), (24, 31, 6, 44, 13), (96, 79, 57, 0, -86)][self.hallIndex]);self.switch('play')
   elif k==pg.K_u:
    self.dormIndex=(getattr(self,'dormIndex',-1)+1)%6
    p.flyto(*[(-267, 105, 17, 90, -2), (-251, 154, 45, 121, -25), (-360, 550, 52, 180, -23), (-94, 253, 112, 270, -31), (391, 155, 124, 180, -38), (-340, 467, 3, 90, 9)][self.dormIndex]);self.switch('play')
   elif k==pg.K_o:
    self.photoIndex=(getattr(self,'photoIndex',-1)+1)%5
    p.flyto(*[(165,11,6,46,4),(-190,401,6,0,0),(-180,165,6,180,-4),(0,-36,6,0,0),(219,14,130,0,-89.8)][self.photoIndex]);self.switch('play')
   elif k==pg.K_n:
    p.goto(15);p.x=253.;p.y=33.16;p.z=p.world.surface(p.x,p.y);p.eye=p.z+1.65;p.yaw=radians(270);p.pitch=0.;self.switch('play')
   elif k==pg.K_b:
    self.labview=(getattr(self,'labview',-1)+1)%6
    p.flyto(*[(16,-115,30,273,-12),(-12,-60,6.5,274,1),(-307,-156,6.5,350,5),(-344,-233,102,0,-32),(-360,-150,4,1,10),(221,-26,42,180,0)][self.labview])
    self.switch('play')
   elif k==pg.K_j:
    p.goto(0);p.x,p.y=84.,161.;p.z=p.world.surface(p.x,p.y);p.eye=p.z+1.65;p.yaw=radians(269);p.pitch=0.
    self.switch('play')
   elif k==pg.K_F12:self.action(13)
   elif k==pg.K_F2:self.action(19)
   elif k==pg.K_F3:self.action(15)
   elif k==pg.K_F5:self.action(21)
   elif k==pg.K_F4:
    points=[(158.5,311,10.4,0,-8),(212,299,9.7,330,-8),(-212,-154,6.7,345,-7),(185.4,173.1,9.7,323,-11),(285,640,6.3,180,-15),(161,216,7.6,180,-3),(413,5,10,244,-19),(159,3,11,44,-6),(274,20,6,67,-15),(276,11,10,333,-13),(-320,49,10,222,-24),(63,559,9,10,-22)]
    self.landmark=(getattr(self,'landmark',-1)+1)%len(points)
    self.player.flyto(*points[self.landmark]);self.switch('play')
   elif k in (pg.K_F6,pg.K_F7,pg.K_F8,pg.K_F9):
    if k==pg.K_F9:
     self.player.flyto(-119,728,201,209,-51);self.switch('play')
    else:self.action({pg.K_F6:10,pg.K_F7:27,pg.K_F8:16}[k])
   elif k==pg.K_F11:
    if self.full:self.win.set_windowed()
    else:self.win.set_fullscreen(desktop=True)
    self.full=not self.full;self.skipmouse=3
   elif k==pg.K_ESCAPE:
    self.switch({'start':'start','pause':'play','map':self.prev,'play':'pause'}[self.mode])
   elif k in (pg.K_m,pg.K_TAB):self.switch(self.prev if self.mode=='map' else 'map')
   elif k==pg.K_h and self.mode=='play':self.hidden=not self.hidden;self.hud.last=None
   elif k==pg.K_v:self.mute=not self.mute
   elif k==pg.K_r and self.mode=='play':self.player.goto(0)
   elif self.mode=='map' and k in [pg.K_RIGHT,pg.K_PAGEUP,pg.K_LEFT,pg.K_PAGEDOWN]:self.action('next' if k in [pg.K_RIGHT,pg.K_PAGEDOWN] else 'prev')
   elif pg.K_1<=k<=pg.K_8:self.action(k-pg.K_1+(self.hud.page*8 if self.mode=='map' else 0))
   elif self.mode=='play' and k==pg.K_SPACE:self.jump=True
   elif self.mode in ('start','pause') and k in (pg.K_RETURN,pg.K_w,pg.K_KP_ENTER):self.switch('play')
 def frame(self,dt,keys=None,rel=None):
  self.t+=dt
  p=self.player
  if self.mode=='play':
   self.playtime+=dt
   f,running_side,run=self.move.sample(dt,keys)
   dx,dy=pg.mouse.get_rel() if rel is None else rel
   if self.skipmouse:self.skipmouse-=1;dx=dy=0
   if not roomactions.walk(self,dt,f,running_side,run,dx,dy):
    self.rooms.prepare_step(p)
    p.turn(dx,dy,self.sens)
    x0,y0=p.x,p.y
    if p.flying:p.cruise(dt,f,running_side,run,keys)
    else:p.step(dt,f,running_side,run,self.jump and p.threshold==None)
    moving=f or running_side
    self.blocked=self.blocked+dt if moving and abs(p.x-x0)+abs(p.y-y0)<.0001 else 0.
    self.status=('前方受阻，试试侧移' if self.blocked>.32 else ('跑步' if run else '步行')) if moving else ''
    self.jump=False
    if p.flying:self.status=''
    roomactions.threshold(self,dt,f)
  self.sound.update(p,self.mode!='play' or self.mute,self.renderer.weather.phase,self.rooms,dt,self.renderer.skies.mode)
  r=self.renderer
  r.target=self.viewport()
  if self.lastsize!=r.target:
   r.ctx.screen.clear(0,0,0)
   self.lastsize=r.target
  r.fx=self.rooms.zoom(p)if self.started else .91
  r.draw(self.rooms.pose()if self.rooms.active else(p if self.started else self.title),self.t)
  if self.mode!='play' or not self.hidden:
   if self.t<self.qtime and self.mode=='play':self.status='画质 · '+('精细反射' if self.hud.quality==2 else '流畅')
   if self.t<self.skyuntil and self.mode=='play':self.status=NAMES[self.hud.env]+'  /  '+WEATHER[self.hud.weather]
   pixels=self.hud.get(self.mode,p,self.point(pg.mouse.get_pos()),self.mute,self.sens,self.playtime<10,self.status)
   r.ui(pixels)
 def run(self):
  while self.running:
   dt=min(.05,self.clock.tick(144 if self.mode=='play' else 24 if pg.key.get_focused() else 8)/1000)
   for e in pg.event.get():self.event(e)
   if not self.running:break
   if pg.display.get_active():
    self.frame(dt);pg.display.flip()
   else:pg.time.wait(85)
def verify(g,dest):
 from collections import defaultdict
 dest=Path(dest);dest.mkdir(parents=True,exist_ok=True)
 def save(name):
  g.frame(.016);g.renderer.capture(dest/(name+'.jpg'));pg.display.flip()
 def key(k):g.event(pg.event.Event(pg.KEYDOWN,key=k))
 save('start')
 key(pg.K_m);save('map')
 key(pg.K_ESCAPE);save('before')
 g.event(pg.event.Event(pg.MOUSEBUTTONDOWN,button=1,pos=(152,413)))
 assert g.mode=='play'
 save('spawn')
 k=defaultdict(int);k[pg.K_w]=k[pg.K_LSHIFT]=1
 for j in range(188):
  g.frame(1/60,k,(0,0));pg.display.flip()
 assert g.player.y>-192
 key(pg.K_SPACE);g.frame(.041,k,(0,0));assert g.player.vz>0
 key(pg.K_ESCAPE);assert g.mode=='pause';save('pause')
 key(pg.K_m);save('map2')
 g.event(pg.event.Event(pg.MOUSEBUTTONDOWN,button=1,pos=(253,291)))
 assert g.mode=='play' and g.player.y>-30
 for i in range(len(SPOTS)):
  key(pg.K_m)
  for _ in range(i//8):key(pg.K_RIGHT)
  if i%8==0:save('page'+str(i//8))
  key(pg.K_1+i%8)
  assert g.mode=='play' and i in g.player.visits
  save('spot'+str(i+1))
 for hot,i in [(pg.K_F12,13),(pg.K_F2,19),(pg.K_F3,15),(pg.K_F5,21),(pg.K_F6,10),(pg.K_F7,27),(pg.K_F8,16)]:
  key(hot);assert not g.player.flying and abs(SPOTS[i][1]-g.player.x)<1
 for hot,x in [(pg.K_F1,276.33),(pg.K_F10,264.03)]:
  key(hot);assert not g.player.flying and abs(g.player.x-x)<.1 and g.player.z<1;save('at'+str(round(x)))
 for j in range(12):
  key(pg.K_F4);assert g.player.flying;save('art'+str(j))
 key(pg.K_F9);assert g.player.flying and abs(g.player.x+119)<1;save('grounds')
 key(pg.K_r);key(pg.K_f);assert g.player.flying
 save('flight')
 old=g.player.eye
 k[pg.K_e]=1
 for _ in range(23):g.frame(.025,k,(0,0))
 assert g.player.eye>old+8 and g.player.y>-204
 k[pg.K_e]=0;k[pg.K_q]=1
 for _ in range(28):g.frame(.025,k,(0,0))
 assert g.player.eye<old+4
 key(pg.K_HOME);save('overlook');key(pg.K_l);save('plain');key(pg.K_l)
 key(pg.K_m);g.action('plus');g.action('plus');save('zoom')
 g.event(pg.event.Event(pg.MOUSEBUTTONDOWN,button=3,pos=(900,286)))
 assert g.player.flying and g.mode=='play'
 save('mapfly');key(pg.K_f);assert not g.player.flying;save('land')
 key(pg.K_h);save('hide')
 key(pg.K_r);save('reset')
 assert g.player.y<-207
 from walk import ENTRANCES
 for i,(label,*_) in enumerate(ENTRANCES):
  key(pg.K_g)
  assert g.player.location()==label and not g.player.flying and g.player.z<80
  if i in (0,1,2,4,22,35,46,56):save('gate'+str(i))
 key(pg.K_i)
 assert g.player.location().endswith('侧门') and g.player.z<80
 save('annex')
 for i,(n,x,y,*_) in enumerate(ROADVIEWS):
  key(pg.K_p)
  assert g.player.flying and abs(x-g.player.x)<.1 and abs(y-g.player.y)<.1
  save('road'+str(i))
 key(pg.K_p)
 assert g.avenueIndex==0
 g.event(pg.event.Event(pg.KEYDOWN,key=pg.K_p,mod=pg.KMOD_SHIFT))
 assert g.avenueIndex==len(ROADVIEWS)-1
 for j,(_,x,y,*__) in enumerate(FINISHVIEWS):
  key(pg.K_k)
  assert g.player.flying and abs(g.player.x-x)<.1 and abs(g.player.y-y)<.1
  save('finish'+str(j))
 key(pg.K_k)
 g.event(pg.event.Event(pg.KEYDOWN,key=pg.K_k,mod=pg.KMOD_SHIFT))
 assert g.finishIndex==len(FINISHVIEWS)-1
 (dest/'passed.txt').write_text(str(g.renderer.ctx.info['GL_RENDERER'])+'   '+str(g.size)+'   OK')
if __name__=='__main__':
 try:
  if '--window-check' in sys.argv:
   from wincheck import check
   check(Game(),Path(sys.argv[-1]))
  elif '--room-benchmark' in sys.argv:
   from roomperf import bench
   bench(Game(True),Path(sys.argv[-1]))
  elif '--inside-test' in sys.argv:
   from roomtest import check_inside
   check_inside(Game(True),Path(sys.argv[-1]))
  elif '--weather-test' in sys.argv:
   from weathercheck import check_weather
   check_weather(Game(True),Path(sys.argv[-1]))
  elif '--sky-check' in sys.argv:
   from skycheck import test_orbit
   test_orbit(Game(True),Path(sys.argv[-1]))
  elif '--roam-test' in sys.argv:
   from roamtest import run
   run(Game(True),Path(sys.argv[-1]))
  elif '--check' in sys.argv:verify(Game(True),sys.argv[-1])
  else:
   scene=Game()
   if '--garden' in sys.argv:
    scene.player.goto(19)
    scene.title=SimpleNamespace(x=419,y=6,eye=10,yaw=radians(248),pitch=radians(-15))
   if '--library' in sys.argv:
    scene.player.goto(13)
    scene.title=SimpleNamespace(x=267,y=204,eye=11.3,yaw=radians(90),pitch=radians(-3.5))
   if '--living' in sys.argv:
    scene.player.goto(15);p=scene.player;p.x=264.03;p.y=22.6;p.yaw=0;p.pitch=radians(9);p.z=p.world.surface(p.x,p.y);p.eye=p.z+1.65
    scene.title=SimpleNamespace(x=273.1,y=11.3,eye=7.2,yaw=radians(334),pitch=radians(-9))
   if '--east' in sys.argv:
    scene.player.goto(21)
    scene.title=SimpleNamespace(x=496,y=-156,eye=9,yaw=radians(267),pitch=radians(-9))
   if '--northwest' in sys.argv:scene.player.goto(27)
   scene.run()
 except Exception:
  err=traceback.format_exc()
  if '--room-benchmark' in sys.argv or '--inside-test' in sys.argv or '--weather-test' in sys.argv or '--sky-check' in sys.argv or '--roam-test' in sys.argv or '--check' in sys.argv or '--window-check' in sys.argv:
   Path(sys.argv[-1]).mkdir(exist_ok=True)
   (Path(sys.argv[-1])/'error.txt').write_text(err,encoding='utf8')
   # A headless check must exit on failure even in a windowed PyInstaller build.
   if getattr(sys,'frozen',False):raise SystemExit(1)
   raise
  pg.quit()
  ctypes.windll.user32.MessageBoxW(0,err,CAPTION,16)
 finally:pg.quit()



