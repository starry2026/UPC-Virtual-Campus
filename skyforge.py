"""Bake full-sphere radiance environments from the source astronomy maps in argv[1]."""
import sys
from pathlib import Path
raw=Path(sys.argv[1]);sys.path.insert(0,str(raw))
import numpy as np,moderngl as gl,OpenEXR
from PIL import Image
from math import *
import json,pygame as pg
from concurrent.futures import ThreadPoolExecutor
out=Path('data/orbit');out.mkdir(exist_ok=True)
Image.MAX_IMAGE_PIXELS=180000000
pg.display.init();pg.display.set_mode((64,64),pg.OPENGL|pg.HIDDEN|pg.DOUBLEBUF)
ctx=gl.create_context(require=330)
p=ctx.program(vertex_shader=Path('data/pass.vert').read_text(),fragment_shader=Path('orbital.frag').read_text().replace('// @frontier',Path('frontier.glsl').read_text('utf8')))
vao=ctx.vertex_array(p,[])
def pack(im):
 return im.convert('RGB')
def jpg(fn):
 im=Image.open(raw/fn);im.draft('RGB',(3600,1900));return pack(im)
def bind(name,t):
 n=len(tex);tex.append(t);p[name]=n;t.build_mipmaps();t.repeat_y=False;t.use(n)
def src(name,file):
 im=jpg(file);bind(name,ctx.texture(im.size,3,im.tobytes()))
tex=[]
stars=OpenEXR.File(str(raw/'stars.exr')).channels()['RGB'].pixels
stars=np.ascontiguousarray(stars.astype('f2'))
bind('points',ctx.texture(stars.shape[1::-1],3,stars,dtype='f2'));del stars
src('galaxy','galaxy.jpg');src('cloud','carina.jpg');src('rock','8k_moon.jpg');src('gas','jupiter.jpg');src('frost','charontrue.jpg')
bind('grit',ctx.texture((512,512),1,np.random.default_rng(640).integers(0,256,(512,512),'u1')))
tex[-1].repeat_y=True
profiles=[('地球 · 晴昼',-151.11,41.54),('冥王星 · 冰蓝暮光',-75,19),('火星 · 赤沙落日',-19,12),('环星 · 晨昏线',-60,24),('深空 · 船底座',67,37)]
profiles+= [('冰裂星 · 极光',-52,22),('熔岩星 · 赤潮',38,13),('双环星 · 紫暮',-64,36),('黑洞 · 光环',7,20)]
W=3072 if '--draft' in sys.argv else 8192;H=W//2;fbo=ctx.simple_framebuffer((W,H),components=4);p['res']=(W,H)
def store(k,buf):
 im=Image.frombytes('RGB',(W,H),buf)
 im.save((raw if W<8192 else out)/(str(k)+'.jpg'),quality=96,subsampling=0)
 im.thumbnail((1024,512));im.save(raw/(str(k)+'orb.jpg'),quality=95)
jobs=[];modes=[]
with ThreadPoolExecutor(3) as pool:
 for k,(name,a,h) in enumerate(profiles):
  v=[sin(radians(a))*cos(radians(h)),cos(radians(a))*cos(radians(h)),sin(radians(h))]
  modes.append([name,v])
  if k==0 or ('--new' in sys.argv and k<4) or ('--only' in sys.argv and k not in [int(t) for t in sys.argv[sys.argv.index('--only')+1:]]):continue
  fbo.use();ctx.viewport=(0,0,W,H);p['mode']=k;p['star']=tuple(v)
  if k==3:src('gas','saturn.jpg')
  if k==4:tex[4].use(4);p['gas']=4
  vao.render(vertices=3);ctx.finish()
  jobs.append(pool.submit(store,k,fbo.read(components=3)))
  print(k,name,ctx.error,flush=True)
 for j in jobs:j.result()
if W==8192:(out/'sets.json').write_text(json.dumps(modes,ensure_ascii=False),'utf8')
pg.quit()
