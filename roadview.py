from game import *
g=Game(True);g.switch('play');g.hidden=True;g.mute=True
r=g.renderer;r.target=g.viewport();r.fx=.819
for i,(x,y,h,a,b) in enumerate([(0,118,124,0,-69),(98,160,9,270,-7),(0,160,365,0,-89.98),(0,109,33,0,-27)]):
 cam=SimpleNamespace(x=x,y=y,eye=h,yaw=radians(a),pitch=radians(b))
 r.draw(cam,0);r.capture(Path('road%d.jpg'%i));pg.display.flip()
pg.quit()
