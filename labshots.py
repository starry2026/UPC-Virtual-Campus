from game import *
g=Game(True);g.switch('play');g.hidden=True;g.mute=True
r=g.renderer;r.target=g.viewport();r.fx=.805
for i in range(6):
 g.event(pg.event.Event(pg.KEYDOWN,key=pg.K_b))
 assert g.player.flying
 print(g.player.x,g.player.y,g.player.eye)
 r.draw(g.player,0);r.capture(Path('lab%d.jpg'%i));pg.display.flip()
for i,(x,y,h,a,b) in enumerate([(-104,-97,158,0,-89.9),(-9,-131,7,279,8),(-166,-189,52,26,-23),(-199,-158,5,351,11),(221,-103,3,180,9),(-321,-86,170,0,-89.99),(-287,-181,15,333,1)],6):
 cam=SimpleNamespace(x=x,y=y,eye=h,yaw=radians(a),pitch=radians(b))
 r.draw(cam,0);r.capture(Path('lab%d.jpg'%i));pg.display.flip()
pg.quit()
