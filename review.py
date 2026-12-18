from game import *
g=Game(True);g.switch('play');g.hidden=True;g.mute=True
r=g.renderer;r.target=g.viewport();r.fx=.805
for i,(x,y,h,a,b) in enumerate([(165,11,1.8,46,12),(167,40,2.1,110,8),(210,16,2.1,40,9),(195,183,98,213,-18),(0,-37,2.1,0,8),(-193,385,3,0,10),(-185,134,104,0,-89.99),(-196,165,3,180,5),(221,56,164,0,-89.99),(47,29,67,200,-36),(0,100,4,180,1),(257,13,2,331,10),(268,66,3,253,8),(169,3,4,35,8),(-251,412,8,63,4),(0,-50,50,0,-34)]):
 cam=SimpleNamespace(x=x,y=y,eye=h,yaw=radians(a),pitch=radians(b))
 r.draw(cam,0);r.capture(Path(sys.argv[1]+'%d.jpg'%i));pg.display.flip()
pg.quit()
