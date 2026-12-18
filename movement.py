"""Movement keys local to the SDL game window. Event latching preserves quick taps."""
import ctypes,sys
import pygame as pg
BY_KEY={pg.K_w:'W',pg.K_s:'S',pg.K_a:'A',pg.K_d:'D',pg.K_UP:'W',pg.K_DOWN:'S',pg.K_LEFT:'A',pg.K_RIGHT:'D'}
BY_SCAN={pg.KSCAN_W:'W',pg.KSCAN_S:'S',pg.KSCAN_A:'A',pg.KSCAN_D:'D',pg.KSCAN_UP:'W',pg.KSCAN_DOWN:'S',pg.KSCAN_LEFT:'A',pg.KSCAN_RIGHT:'D'}
ARROWS={0x26:'W',0x28:'S',0x25:'A',0x27:'D'}
class Movement:
 def __init__(self):
  self.clear()
  self.native=None
  if sys.platform=='win32':
   self.hwnd=pg.display.get_wm_info().get('window')
   self.native=ctypes.windll.user32
   self.native.GetForegroundWindow.restype=ctypes.c_void_p
   self.native.GetKeyState.restype=ctypes.c_short
 def clear(self):
  self.held={}
  self.left={}
 def change(self,e):
  scan=getattr(e,'scancode',None)
  letter=BY_SCAN.get(scan) or BY_KEY.get(e.key)
  if not letter:return False
  source=scan if scan else e.key
  if e.type==pg.KEYDOWN:
   if source not in self.held:self.left[letter]=.09
   self.held[source]=letter
  else:self.held.pop(source,None)
  return True
 def sample(self,dt,keys=None):
  down=set(self.held.values())|set(self.left)
  for k in list(self.left):
   self.left[k]-=dt
   if self.left[k]<=0:del self.left[k]
  if keys is None:
   keys=pg.key.get_pressed()
   if self.native and self.hwnd and self.native.GetForegroundWindow()==self.hwnd:
    # Windows GetKeyState is scoped to this thread's input queue.
    for c in 'WASD':
     if self.native.GetKeyState(ord(c))<0:down.add(c)
    for vk,c in ARROWS.items():
     if self.native.GetKeyState(vk)<0:down.add(c)
  for k,c in BY_KEY.items():
   if keys[k]:down.add(c)
  return int('W' in down)-int('S' in down),int('D' in down)-int('A' in down),bool(keys[pg.K_LSHIFT] or keys[pg.K_RSHIFT])

