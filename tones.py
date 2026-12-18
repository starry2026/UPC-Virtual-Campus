from game import *
g=Game(True);g.switch('play');g.hidden=True;g.mute=True
r=g.renderer;r.target=g.viewport();r.fx=.735
for i,(x,y,h,a,b) in enumerate([(380,181,48,180,-11),(347,-3,13,0,1),(350,6,13,180,1),(364,46,13,180,-1),(358,48,15,0,-1),(385,148,17,194,0),(326,1,11,30,5),(352,197,54,180,-12)]):
 cam=SimpleNamespace(x=x,y=y,eye=h,yaw=radians(a),pitch=radians(b))
 r.draw(cam,0);r.capture(Path('tone%d.jpg'%i));pg.display.flip()
pg.quit()
