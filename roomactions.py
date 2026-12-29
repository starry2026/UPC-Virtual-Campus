import pygame as pg
from math import ceil,hypot,pi
from roomui import items
import guide
def install(g):
 from roomrender import RoomRenderer
 from engine import mat
 g.renderer.rooms=RoomRenderer(g.renderer,mat)
 a=g.rooms=g.hud.room=g.renderer.rooms.session
 g.hud.group=6;g.hud.tour_filter='all';g.hud.roompage=0;g.returnRoom='play';g.nearIndex=-1
def menu(g,mode):
 if g.mode not in ('rooms','floorplan'):g.returnRoom=g.mode
 if mode=='rooms':
  g.hud.group=g.rooms.b['group'] if g.rooms.active else 0
  g.hud.roompage=0
 g.switch(mode)
def visit(g,idx,bed=False):
 a=g.rooms;a.outdoors(g.player,idx,True);a.enter(idx)
 if bed:a.jump_room(dorm_only=True)
 g.nearIndex=-1;g.switch('play')
def leave(g,idx=None,show=False):
 a=g.rooms
 if show:a.outdoors(g.player,idx,True)
 elif a.active:
  e=a.nearest_frame() if idx==None else a.doors[idx]
  guide.begin(a,g.player,e,True)
 g.nearIndex=-1;g.switch('play')
def dismiss(g):
 g.rooms.guide=None
 if g.rooms.active:
  g.rooms.outdoors(g.player,g.rooms.entry['id'],False)
 g.nearIndex=-1
def action(g,key):
 a=g.rooms;h=g.hud
 if key==None:return False
 choice=key[0]if isinstance(key,tuple)else key
 if choice in ('room','stairs','hall','upfloor','downfloor'):a.guide=None
 if choice=='rooms':menu(g,'rooms')
 elif choice=='highlights':
  menu(g,'rooms');h.group=6;h.tour_filter='all';h.roompage=0
 elif choice=='spot':
  spot=(a.data['highlights']+a.data.get('districtViews',[]))[key[1]]
  if 'fly' in spot:
   dismiss(g);g.player.viewpoint(*spot['fly']);g.switch('play')
   return True
  b=a.bld[spot['b']]
  visit(g,b['doors'][0]);a.setfloor(spot['f'])
  if spot['n']:a.focus(a.plan['rooms'][spot['n']-1])
 elif choice=='floorplan' and a.active:menu(g,'floorplan')
 elif choice=='backrooms':g.switch(g.returnRoom)
 elif choice=='group':h.group=key[1];h.roompage=0;h.tour_filter='all'
 elif choice=='filter':h.group=6;h.tour_filter=key[1];h.roompage=0
 elif choice=='roomnext' or choice=='roomprev':
  h.roompage=(h.roompage+(1 if choice=='roomnext'else -1))%max(1,ceil(len(items(h))/12))
 elif choice in ('visit','sleep','outside'):
  b=a.bld[key[1]];idx=b['doors'][0]
  if choice=='outside':leave(g,idx,True)
  else:visit(g,idx,choice=='sleep')
 elif choice=='exit' and a.active:leave(g,key[1])
 elif choice=='leave' and a.active:leave(g)
 elif choice=='room' and a.active:
  a.setfloor(a.floor)
  r=next((v for v in a.plan['rooms'] if v[0]==key[1]),None)
  if r==None:return True
  a.focus(r)
  g.switch('play')
 elif choice in ('stairs','hall') and a.active:
  a.setfloor(a.floor)
  if choice=='stairs':
   x,s,r,t,w,d=a.plan['stair'];a.x=x+(-1 if a.floor<a.b['floors']-1 else 1)*s*w*.245
  else:
   _,i,s=key;a.x=(i+.5)*a.plan['W']-a.plan['L']/2
  a.y=0.;a.yaw=0 if s>0 else pi;a.pitch=-.1;g.switch('play')
 elif choice in ('upfloor','downfloor') and a.active:a.lift(1 if choice=='upfloor'else -1)
 else:
  if choice in ('flight','fly') or isinstance(choice,int):dismiss(g)
  return False
 h.last=None
 return True
def event(g,e):
 a=g.rooms
 if g.mode in ('rooms','floorplan'):
  if e.type==pg.MOUSEBUTTONDOWN and e.button==1:
   hit=g.hud.action(g.point(e.pos))
   if hit is not None:action(g,hit)
  if e.type==pg.MOUSEWHEEL:
   action(g,('roomnext' if e.y<0 else 'roomprev')if g.mode=='rooms'else('downfloor'if e.y<0 else'upfloor'))
  if e.type==pg.KEYDOWN:
   k=e.key
   if k in (pg.K_ESCAPE,pg.K_RETURN,pg.K_KP_ENTER) or (g.mode=='rooms'and k==pg.K_SLASH):action(g,'backrooms')
   elif k==pg.K_SLASH:action(g,'rooms')
   elif k==pg.K_y:action(g,'highlights')
   elif g.mode=='floorplan':
    if k in (pg.K_PAGEUP,pg.K_UP):action(g,'upfloor')
    elif k in (pg.K_PAGEDOWN,pg.K_DOWN):action(g,'downfloor')
    elif k==pg.K_BACKSPACE:action(g,'leave')
   elif k==pg.K_7:action(g,('group',6))
   elif pg.K_1<=k<=pg.K_6:action(g,('group',k-pg.K_1))
   elif k in (pg.K_PAGEDOWN,pg.K_RIGHT):action(g,'roomnext')
   elif k in (pg.K_PAGEUP,pg.K_LEFT):action(g,'roomprev')
  return True
 if e.type!=pg.KEYDOWN:return False
 k=e.key
 if k==pg.K_y and g.mode in ('start','pause','play') and not (e.dict.get('mod',0)&pg.KMOD_SHIFT):action(g,'highlights');return True
 if k==pg.K_SLASH and g.mode!='map':action(g,'rooms');return True
 if g.mode=='play':
  if k in (pg.K_RETURN,pg.K_KP_ENTER):
   if a.active:menu(g,'floorplan')
   else:
    door=a.near(g.player,g.nearIndex)
    if door:guide.begin(a,g.player,door,False)
    else:menu(g,'rooms')
   return True
  if k==pg.K_BACKSPACE and a.guide:
   a.guide=None;g.hud.last=None;return True
  if a.active:
   if k==pg.K_BACKSPACE:leave(g);return True
   if k in (pg.K_LEFTBRACKET,pg.K_RIGHTBRACKET):
    a.guide=None;a.jump_room(1 if k==pg.K_RIGHTBRACKET else -1);g.hud.last=None;return True
   if k in (pg.K_PAGEUP,pg.K_PAGEDOWN):action(g,'upfloor' if k==pg.K_PAGEUP else 'downfloor');return True
   if k in (pg.K_SPACE,pg.K_l):return True
 # Existing hotkeys still navigate out to their original views.
 if k in (pg.K_c,pg.K_z,pg.K_0,pg.K_KP0,pg.K_HOME,pg.K_i,pg.K_g,pg.K_k,pg.K_p,pg.K_t,pg.K_o,pg.K_u,pg.K_n,pg.K_b,pg.K_j,pg.K_r,pg.K_F1,pg.K_F2,pg.K_F3,pg.K_F4,pg.K_F5,pg.K_F6,pg.K_F7,pg.K_F8,pg.K_F9,pg.K_F10,pg.K_F12) and g.mode!='map':dismiss(g)
 return False
def walk(g,dt,f,side,run,dx,dy):
 a=g.rooms;p=g.player
 if a.guide and (f or side or g.jump):a.guide=None;g.hud.last=None
 if a.guide:
  g.status='正步行至出口 · WASD 取消' if a.guide['out'] else '正步行入楼 · WASD 取消'
  guide.progress(a,p,dt);g.jump=False;g.nearIndex=-1
  if not a.guide:g.status='';g.hud.last=None
  return True
 if a.active:
  x0,y0=a.x,a.y
  ex=a.move(dt,f,side,run,dx,dy,g.sens)
  if ex!=None:
   a.walk_out(p,ex);g.nearIndex=-1;g.hud.last=None
  else:
   moved=hypot(a.x-x0,a.y-y0)
   p.dist+=moved;p.vx=a.vx;p.vy=a.vy
  g.status='';g.jump=False
  return True
 return False
def threshold(g,dt,f):
 a=g.rooms;p=g.player
 if a.crossed(p):g.nearIndex=-1;g.hud.last=None
 else:a.near(p,g.nearIndex)

