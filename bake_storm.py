"""Bake view-independent overcast cloud radiance and optical depth on the GPU."""
import numpy as np, moderngl as gl, pygame as pg
from pathlib import Path
from PIL import Image
pg.display.init();pg.display.set_mode((64,64),pg.OPENGL|pg.HIDDEN|pg.DOUBLEBUF)
ctx=gl.create_context(require=330)
d=Path('data')
fragment="""#version 330
in vec2 uv;out vec4 fc;uniform sampler3D tex;
float noise3(vec3 p){return textureLod(tex,p/128.,0.).r;}
float mass(vec3 q,float k){
 q.z*=.82;
 float n=noise3(q*.33)*.395+noise3(q)*.31+noise3(q*2.5)*.16+noise3(q*5.2)*.08+noise3(q*14.)*.055;
 float vert=1.-abs(2.*k-1.);
 return max(0.,n-.498+vert*.164);
}
void main(){
 float az=(uv.x-.5)*6.2831853,el=(.5-uv.y)*3.1415927;
 vec3 v=vec3(sin(az)*cos(el),cos(az)*cos(el),sin(el));
 vec3 dir=normalize(vec3(-.58,-.52,.65));
 vec3 q=vec3(13.,35.,31.);
 float rad=0.,cloud=0.,depth=0.;
 if(v.z>-.03){
  float dz=max(.055,v.z+.048);
  float stepLen=.028/dz;
  q+=v*(1.5/dz);
  for(int i=0;i<36;i++){
   float h=(float(i)+.5)*.0277777;
   vec3 p=q+h*v/dz;
   float m=mass(p*1.38,h);
   if(m<.00001)continue;
   float optical=3.6*mass((p+.086*dir)*1.38,h+.062)+2.8*mass((p+.281*dir)*1.38,h+.18)+1.41*mass((p+.496*dir)*1.38,h+.32);
   float a=1.-exp(-m*stepLen*16.);
   float light=.23+.33*h+.538*exp(-optical*1.53);
   rad+=a*(1.-cloud)*light;
   cloud+=a*(1.-cloud);depth+=m*stepLen;
   if(cloud>.997)break;
  }
 }
 float fade=smoothstep(.001,.24,v.z);
 fc=vec4(mix(vec3(.69,.66,.37),vec3(rad+(1.-cloud)*.925,cloud,1.-exp(-depth*6.2)),fade),1.);
}"""
p=ctx.program(vertex_shader=(d/'pass.vert').read_text(),fragment_shader=fragment)
noise=ctx.texture3d((128,128,128),1,np.random.default_rng(197).integers(0,256,(128,128,128),'u1'));noise.use(0)
p['tex']=0
fb=ctx.simple_framebuffer((4096,2048));fb.use()
ctx.vertex_array(p,[]).render(vertices=3);ctx.finish()
out=d/'orbit'/'storm.jpg'
Image.frombytes('RGB',(4096,2048),fb.read(components=3)).save(out,quality=97,subsampling=0)
print(ctx.info['GL_RENDERER'],ctx.error,out.stat().st_size)
pg.quit()
