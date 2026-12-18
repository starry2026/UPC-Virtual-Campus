"""Rasterise the real campus for precipitation occlusion and soft contact shadows."""
from pathlib import Path
import numpy as np, moderngl as gl, pygame as pg
from scipy.ndimage import gaussian_filter
from PIL import Image
base=Path('data')
size=3072
pg.display.init();pg.display.set_mode((64,64),pg.OPENGL|pg.HIDDEN|pg.DOUBLEBUF)
ctx=gl.create_context(require=330)
p=ctx.program(vertex_shader=(base/'scene.vert').read_text(),fragment_shader=(base/'depth.frag').read_text())
d=ctx.depth_texture((size,size));fb=ctx.framebuffer(depth_attachment=d)
fb.use();fb.clear(depth=1);ctx.enable_only(gl.DEPTH_TEST)
a=np.load(base/'world.npz')
# World XY from (-640,-320) through (640,840), altitude in [-4,252].
proj=np.array([[1/640,0,0,0],[0,1/580,0,-260/580],[0,0,-1/128,124/128],[0,0,0,1]],'f4')
p['vp'].write(proj.T.copy());tex=Image.open(base/'tree.png').convert('RGBA')
leaf=ctx.texture(tex.size,4,tex.tobytes());leaf.use(0);p['leaf']=0
def render(v,f,tr):
 vb=ctx.buffer(v);ib=ctx.buffer(f);tb=ctx.buffer(tr)
 ob=ctx.vertex_array(p,[(vb,'3f 3f 3f 1f','pos','nor','col','mat'),(tb,'4f 4f /i','shift','tint')],ib,skip_errors=True)
 ob.render(instances=len(tr))
 ctx.finish()
 z=252.-np.frombuffer(d.read(),dtype='f4').reshape((size,size))*256
 for o in (ob,vb,ib,tb):o.release()
 assert ctx.error=='GL_NO_ERROR'
 return z
bare=render(a['vertices'],a['indices'],np.array([[0,0,0,1,1,1,1,0]],'f4'))
crowns=render(a['leaf'],a['branches'],a['trees'])
print(ctx.info['GL_RENDERER'],bare.min(),bare.max(),int((bare>2).sum()),int((crowns>bare+.05).sum()),flush=True)
# Integrate four horizon radii. Roof pixels are free of the ground-contact gradient.
shade=np.zeros_like(bare)
for r,w in [(1.15,.28),(3.1,.31),(9,.24),(24,.17)]:
 a0=np.minimum(np.maximum(bare,0),35)
 shade+=w*np.clip((gaussian_filter(a0,r)-a0)/(r*.23+.36),0,1)
out=np.empty((size,size,4),'u1')
h=np.clip(np.round((bare+4)*256),0,65535).astype('u2')
out[:,:,0]=h>>8;out[:,:,1]=h&255
out[:,:,2]=np.rint((1.-shade)*255)
out[:,:,3]=np.clip(np.rint(np.maximum(0,crowns-np.where(crowns<=bare+.05,crowns,0))*10),0,255)
path=base/'orbit'/'cover.png'
Image.fromarray(out).save(path,compress_level=4)
print('bytes',path.stat().st_size,'ground AO',shade.mean(),flush=True)
pg.quit()
