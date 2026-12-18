import pygame as pg,time
from engine import *
from walk import *
import sys
from types import SimpleNamespace
from PIL import ImageDraw
pg.display.init();size=(1440,810)
pg.display.set_mode(size,pg.OPENGL|pg.DOUBLEBUF|pg.HIDDEN)
w=World();p=Player(w);c=Campus(size)
m=Image.new('RGB',(1440,8*202))
for i in range(32):
 if i<24:p.goto(i);pl=p
 else:
  x,y,h,a,b=[(67,-703,671,0,-37),(-275,795,112,177,-32),(83,226,116,89,-25),(-70,423,136,264,-31),(-494,-255,126,27,-20),(33,593,137,101,-23),(230,806,114,171,-25),(8,119,105,118,-24)][i-24]
  pl=SimpleNamespace(x=x,y=y,eye=h,yaw=radians(a),pitch=radians(b))
 c.draw(pl,0);c.capture('v%d.jpg'%i)
 pg.display.flip()
 im=Image.open('v%d.jpg'%i).resize((360,202));ImageDraw.Draw(im).text((7,8),str(i),stroke_width=2,stroke_fill='black')
 m.paste(im,(360*(i%4),202*(i//4)))
m.save('sheet.jpg',quality=95);pg.quit()
