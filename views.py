from game import *
from math import radians
from PIL import Image
g=Game(True)
g.switch('play')
for n,x,y,z,yaw,pitch in [('libEntry',316,128.24,9.09,30,1),('libTop',228,253,92,97,-24),('libClose',337,164.61,6.24,30,3),('libWide',286,109,37,39,-11),('shop',274,19.1,6,63,-15),('stepsSE',273.1,11.3,7.2,334,-9),('returnSE',277,43,17,218,-39),('gymNew',398,1.1,7,234,-17),('courtE',-314,53,10,223,-19),('eastPitch',64,559,6,10,-9),('gymTerrace',419,6,10,248,-15),('gradGround',431,1.7,2.3,262,3),('hall',163,5,6.8,43,0),('westdoor',168,29,5.3,63,2),('timeTunnel',161,215,7.1,180,0),('bays',-330,490,16,0,-20),('gradAir',370,-4,113,0,-89.9),('gymDetail',409,-1,5,240,-12),('eGate',490,-155,7,281,-7),('rightRoad',510,-200,119,329,-46),('stairsDetail',-273.6,148,7.5,0,-2),('globe',160,311,10,356,-7),('energy',212,299,10,330,-8),('arch',-212,-154,6.7,345,-7),('rock',186,172,9.7,323,-11),('north',302,693,10,202,-9),('bend',-174,760,15,221,-13),('sports',-110,801,218,208,-49),('courts',-122,627,117,225,-53),('steps',-291,134,12,22,-9),('clear',-231,153,51,279,-51),('fence',-126,737,8,128,-7),('overview',82,-518,353,0,-28),('university',97,-340,223,351,-22),('atrium',-319,-201,72,17,-20),('oldgate',-36,-257,28,11,-11),('road',-230,328,8,180,-6),('park',64,179,168,79,-19),('west',-382,-209,91,261,-6),('city',-111,314,179,3,-12),('east',78,308,202,122,-18),('civic',89,787,280,177,-23),('central',26,-223,92,354,-19),('axis',-22,231,92,171,-11)]:
 p=g.player;p.flyto(x,y,z,yaw,pitch)
 for off in [True,False]:
  g.hidden=off;g.hud.last=None
  g.frame(.02,rel=(0,0));g.renderer.capture(n+('' if off else 'Tag')+'.jpg');pg.display.flip()
pg.quit()
