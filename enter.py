from game import *
from math import sin,cos,pi
from pathlib import Path
import imageio_ffmpeg,subprocess
out=Path('publish');out.mkdir(exist_ok=True)
dest=out/'唐岛湾·东馆入口实机漫游.mp4'
g=Game(True);g.switch('play');g.hidden=True;g.mute=True
p=g.player;p.goto(13)
r=g.renderer;r.target=g.viewport();r.fx=.84
pr=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-vcodec','rawvideo','-s','1280x720','-pix_fmt','rgb24','-r','60','-i','-','-vf','vflip','-c:v','libx264','-preset','fast','-crf','16','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart',str(dest)],stdin=subprocess.PIPE)
for i in range(1260):
 s=i/1259
 p.pitch=radians(6-5*(.5-.5*cos(pi*s)))
 p.step((.5+.5*cos(pi*max(0.,min(1.,(i-1020)/240))))/60,1,0,False,False)
 r.draw(p,i/60)
 pr.stdin.write(r.ctx.screen.read(components=3,alignment=1))
 if i in (0,330,700,1070,1230):r.capture('walk'+str(i)+'.jpg');print(i,p.location(),flush=True)
 pg.display.flip()
pg.quit()
pr.stdin.close();assert pr.wait()==0
assert '门厅' in p.location()
import cv2
a=cv2.VideoCapture(str(dest));assert a.get(cv2.CAP_PROP_FRAME_COUNT)==1260 and a.get(cv2.CAP_PROP_FPS)==60;a.release()


