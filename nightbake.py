"""GPU bake for the two additions. Original nine world images are retained."""
from pathlib import Path
import os,json,sys,math,hashlib,time
import numpy as np
import moderngl as gl
from PIL import Image
import cv2
stars=Path(sys.argv[1]);lunar=Path(sys.argv[2])
sys.path.insert(0,str(stars))
import OpenEXR
from math import sin,cos,radians
D=Path('data/orbit')
ctx=gl.create_standalone_context(require=430)
p=ctx.program(vertex_shader=Path('data/pass.vert').read_text('utf-8-sig'),fragment_shader=Path('night_bake.frag').read_text('utf-8-sig'))
obj=ctx.vertex_array(p,[])
tex=[]
def load(name,values,comp):
 vals=np.ascontiguousarray(values.astype('f2'))
 t=ctx.texture(vals.shape[1::-1],comp,vals,dtype='f2');t.build_mipmaps();t.repeat_x=True;t.repeat_y=name=='randT'
 t.use(len(tex));p[name]=len(tex);tex.append(t)
load('stars',OpenEXR.File(str(stars/'stars.exr')).channels()['RGB'].pixels,3)
load('regolith',cv2.imread(str(lunar/'lroc_color_16bit_srgb_4k.tif'),-1)[:,:,::-1]/65535.,3)
load('elevation',cv2.imread(str(lunar/'ldem_4.tif'),-1),1)
load('randT',np.random.default_rng(2914).random((512,512)),1)
profiles=json.loads((D/'sets.json').read_text('utf8'))[:9]
W,H=8192,4096;fb=ctx.simple_framebuffer((W,H),components=4);fb.use()
ctx.viewport=(0,0,W,H);p['resolution']=(W,H)
for k,title,bearing,alt in [(9,'月夜 · 海湾升月',10.3,22.7),(10,'降临 · 蚀星来客',-13.76,25.1)]:
 a,h=map(radians,[bearing,alt]);u=(sin(a)*cos(h),cos(a)*cos(h),sin(h));profiles.append([title,u])
 p['mode']=k;p['key']=u
 for row in range(0,H,128):
  ctx.scissor=(0,row,W,128);obj.render(vertices=3);ctx.finish()
 ctx.scissor=None
 assert ctx.error=='GL_NO_ERROR'
 img=Image.frombytes('RGB',(W,H),fb.read(components=3))
 img.save(D/(str(k)+'.jpg'),quality=97,subsampling=0)
 img.thumbnail((4096,2048));img.save(D/'blender'/(str(k)+'.jpg'),quality=96,subsampling=0)
 print(title,ctx.info['GL_RENDERER'],W,H,flush=True)
(D/'sets.json').write_text(json.dumps(profiles,ensure_ascii=False),'utf8')
cred=D/'credits.txt'
s=cred.read_text('utf-8-sig').split('月夜与降临')[0].rstrip()
s+='\n\n月夜与降临\n月球颜色和高程来自 NASA Scientific Visualization Studio，CGI Moon Kit，Ernie Wright，NASA/GSFC/Arizona State University，LRO WAC 与 LOLA。\nhttps://svs.gsfc.nasa.gov/4720/\n星点来自 NASA SVS 的 Deep Star Maps 2020。月亮视直径为艺术放大，光照与校园构图配合。蚀星与飞船为本项目虚构设计。\n'
cred.write_text(s,'utf8')
# Regenerate spherical harmonics without rebuilding the glazing file.
from probe_windows import build_probes
build_probes()

