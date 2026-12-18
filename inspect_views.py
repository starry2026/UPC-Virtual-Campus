from game import *
from math import *
import json
from relief import terrain
def cameras():
 cams=[]
 for i,(t,(x,y),(a,b)) in enumerate(json.load(open('entrypoints.json',encoding='utf8'))):
  d=hypot(a-x,b-y)
  q=min(15,max(8,d+3))
  X=x+q*(a-x)/d;Y=y+q*(b-y)/d
  cams.append((t,X,Y,terrain(X,Y)+2.43,degrees(atan2(x-a,y-b)),5))
 cams+=[('北门',285,692,6,180,-4),('西北门',-190,747,5,218,-5),('东门',487,-152,4.5,277,-5),('讲堂群北门',285,607,3.6,180,4),('华东路',-229,99,69,0,-55),('荟萃路',-230,363,5,180,-9),('西北门路口',-177,760,78,215,-55),('北门路口',293,726,97,184,-53),('东门路口',504,-175,60,300,-50),('光华大道',0,52,80,0,-48),('光华大道南段',0,-177,89,0,-53),('体育馆',-217,642,8,270,1),('训练馆',-352,523,5,0,0),('西区',-345,250,141,0,-83),('东区',200,55,122,0,-78),('工科楼',-303,-177,104,0,-59),('留培楼前',382,-143,4,180,7),('18、19号',-255,106,9,90,2),('南门',-10,-227,5,9,1)]
 return cams
if __name__=='__main__':
 dest=Path(sys.argv[1]);dest.mkdir(exist_ok=True)
 g=Game(True);g.switch('play');g.hidden=True;g.mute=True
 r=g.renderer;r.target=g.viewport();r.fx=.79
 for i,(t,x,y,h,a,b) in enumerate(cameras()):
  r.draw(SimpleNamespace(x=x,y=y,eye=h,yaw=radians(a),pitch=radians(b)),0);r.capture(dest/f'{i}.jpg');pg.display.flip()
 pg.quit()
