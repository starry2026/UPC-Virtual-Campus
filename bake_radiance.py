"""Rasterise all local geometry along three axes. Only the offline bake needs OpenGL 4.3."""
import moderngl as gl,numpy as np,os
from pathlib import Path
os.environ['PYGAME_HIDE_SUPPORT_PROMPT']='1'
import pygame as pg
pg.display.init()
pg.display.gl_set_attribute(pg.GL_CONTEXT_MAJOR_VERSION,4)
pg.display.gl_set_attribute(pg.GL_CONTEXT_MINOR_VERSION,3)
pg.display.set_mode((64,64),pg.OPENGL|pg.HIDDEN|pg.DOUBLEBUF)
ctx=gl.create_context(require=430)
sz=(1024,928,80)
field=ctx.texture3d(sz,4,dtype='f1')
field.bind_to_image(0,read=False,write=True)
a=np.load('data/world.npz')
vs=Path('data/scene.vert').read_text().replace('#version 330','#version 430')
vs=vs.replace('uniform mat4 vp;', 'uniform int axis;').replace('gl_Position=vp*vec4(P,1);','''vec3 q=(P+vec3(640,320,1))/vec3(1280,1160,100)*2.-1.;
 gl_Position=vec4(axis==0?q.xyz:(axis==1?q.yzx:q.xzy),1.);''')
fs="""#version 430
in vec3 P,N,C;in vec3 tintC;flat in int M;
layout(binding=0,rgba8) uniform writeonly image3D vol;
out vec4 fc;
void main(){
 ivec3 k=ivec3(floor((P+vec3(640,320,1))*.8));
 vec3 c=C;
 if(M==3||M==26)c=vec3(.215,.318,.389);
 if(M==20||M==21||M==22||M==31||M==32||M==37)c=vec3(.56,.59,.6);
 if(M==4||M==24||M==36)c=vec3(.27,.395,.18);
 if(M==24||M==36)c*=tintC;
 c*=.61+.5*max(dot(normalize(N),normalize(vec3(-.48,-.87,.88))),0.);
 imageStore(vol,k,vec4(c,1));
 fc=vec4(1);
}"""
p=ctx.program(vertex_shader=vs,fragment_shader=fs)
def obj(v,f,tr):
 return ctx.vertex_array(p,[(ctx.buffer(v),'3f 3f 3f 1f','pos','nor','col','mat'),(ctx.buffer(tr),'4f 4f /i','shift','tint')],ctx.buffer(f))
main=obj(a['vertices'],a['indices'],np.array([0,0,0,1,1,1,1,0],'f4'))
trees=a['trees']
leaves=obj(a['leaf'],a['branches'],trees)
fb=ctx.simple_framebuffer((2048,2048));fb.use();ctx.disable(gl.DEPTH_TEST|gl.BLEND|gl.CULL_FACE)
for axis,wh in enumerate([(2048,1856),(1856,160),(2048,160)]):
 ctx.viewport=(0,0,*wh);p['axis']=axis;main.render();leaves.render(instances=len(trees));ctx.memory_barrier()
ctx.finish()
# Compress occupied spans into a portable cache. RGB is premultiplied by occupancy.
raw=np.frombuffer(field.read(),np.uint8).reshape((-1,4))
idx=np.flatnonzero(raw[:,3]).astype('u4')
print(ctx.error,raw.shape,len(idx));assert 400000<len(idx)<8500000
np.savez_compressed('data/campuslight.npz',size=sz,index=idx,color=raw[idx])
pg.quit()
