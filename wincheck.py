"""Exercise the Windows message path of this game window only."""
import pygame as pg
import ctypes
from ctypes import wintypes as wt
def check(g,dest):
 dest.mkdir(parents=True,exist_ok=True)
 api=ctypes.windll.user32
 api.PostMessageW.argtypes=[wt.HWND,wt.UINT,wt.WPARAM,wt.LPARAM]
 hwnd=pg.display.get_wm_info()['window']
 def send(vk,d):
  code=ord(vk) if type(vk)==str else vk
  ext=int(code in range(0x25,0x29))
  msg=(api.MapVirtualKeyW(code,0)<<16)+1+(ext<<24)+(0 if d else 0xc0000000)
  if not api.PostMessageW(hwnd,256 if d else 257,code,msg):raise RuntimeError('Window input failed')
 def advance(n,label=None):
  for i in range(n):
   for e in pg.event.get():g.event(e)
   g.frame(1/60)
   if label and i==n-1:g.renderer.capture(dest/(label+'.jpg'))
   pg.display.flip()
 g.mute=True
 advance(5);p=g.player
 results=[]
 for code,dx,dy in [('W',0,1),('A',-1,0),('S',0,-1),('D',1,0),(0x26,0,1),(0x25,-1,0),(0x28,0,-1),(0x27,1,0)]:
  start=(p.x,p.y)
  send(code,True);advance(22,'moving' if code=='W' else None);send(code,False);advance(18)
  moved=(p.x-start[0])*dx+(p.y-start[1])*dy
  results.append((code,round(moved,3)))
  assert g.mode=='play' and moved>1.0,(code,moved,g.mode)
  assert not g.status,g.status
 for k,dx,dy in [('W',0,1),('A',-1,0),('S',0,-1),('D',1,0)]:
  start=(p.x,p.y)
  send(k,True);send(k,False);advance(23)
  moved=(p.x-start[0])*dx+(p.y-start[1])*dy
  assert moved>.21,(k,moved)
  results.append(('tap '+k,round(moved,3)))
 send('R',True);send('R',False);advance(3)
 send('W',True);advance(430,'inside');send('W',False);advance(20)
 assert p.y>-189,p.y
 results.append(('gate',round(p.y,2)))
 send('F',True);send('F',False);advance(3,'flight');assert p.flying
 initial=p.eye
 send('E',True);advance(42);send('E',False);advance(11)
 assert p.eye>initial+6
 results.append(('rise',round(p.eye-initial,2)))
 send('Q',True);advance(51);send('Q',False);advance(9)
 assert p.eye<initial+2
 send('L',True);send('L',False);advance(4);assert not p.labels
 send('F',True);send('F',False);advance(5);assert not p.flying
 results.append(('land',round(p.eye,2)))
 send(27,True);send(27,False);advance(3);assert g.mode=='pause'
 (dest/'ok.txt').write_text(str(results))

