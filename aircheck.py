from game import *
g=Game(True);g.switch('play');g.hidden=True;g.mute=True
r=g.renderer;r.target=g.viewport();r.fx=.805
for i in range(5):
 g.event(pg.event.Event(pg.KEYDOWN,key=pg.K_o));assert g.player.flying
 r.draw(g.player,0);r.capture(Path('air%d.jpg'%i));pg.display.flip()
pg.quit()
exec(Path('newtests.py').read_text('utf-8-sig'))
for a,b,x,y in [(184.1,1.55,213.13,1.55),(213.13,1.55,241,1.55),(241,1.55,264,1.55),(264,1.55,264,29.8),(166,34.8,185,34.8),(213.13,3.4,213.13,25.7),(242.41,11,242.41,25.7),(179,57,185.6,57),(264,10,264,29.8)]:
 p=Player(w);start(a,b);go(x,y)
print('Dining approaches OK')
