from game import *
g=Game(True);g.switch('play');g.hidden=True;g.mute=True
r=g.renderer;r.target=g.viewport();r.fx=.805
g.event(pg.event.Event(pg.KEYDOWN,key=pg.K_n));assert g.player.z>5.57
for i,(x,y,h,a,b) in enumerate([(161,3,8,44,3),(279,10,10,314,-4),(261.37,29.35,7.18,270,0),(250,33.1,7.22,275,0),(211,33.15,7.2,270,0),(226,34,7.2,15,0),(219,14,130,0,-89.8),(120,-117,176,0,-89),(-410,440,100,0,-80),(348,-4,4,5,9),(273,11.3,7.2,334,-9),(242,30,8.55,329,-7)]):
 cam=SimpleNamespace(x=x,y=y,eye=h,yaw=radians(a),pitch=radians(b))
 r.draw(cam,0);r.capture(Path('snap%d.jpg'%i));pg.display.flip()
pg.quit()
