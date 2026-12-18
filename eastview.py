from game import *
g=Game(True);g.switch('play');g.hidden=True;g.mute=True
r=g.renderer;r.target=g.viewport();r.fx=.819
for i,(x,y,h,a,b) in enumerate([(265,204,6.6,90,5),(282,204,6.2,90,3),(318,204,5.61,90,6),(245,157,62,65,-28),(324,199,6,290,4),(273,232,9,117,2)]):
 cam=SimpleNamespace(x=x,y=y,eye=h,yaw=radians(a),pitch=radians(b))
 r.draw(cam,0);r.capture(Path('east%d.jpg'%i));pg.display.flip()
pg.quit()

