"""Build a bounded sRGB sky resource from a linear pure sky HDR plate."""
from pathlib import Path
import sys,json
raw=Path(sys.argv[1]);sys.path.insert(0,str(raw))
import numpy as np,OpenEXR,moderngl as gl,pygame as pg
from PIL import Image
D=Path('data/orbit')
img=next(iter(OpenEXR.File(str(raw/'earth.exr')).channels().values())).pixels
h,w=img.shape[:2]
y,x=np.unravel_index(img[:,:,1].argmax(),(h,w))
az=(x+.5)/w-.5;e=np.pi*(.5-(y+.5)/h);a=np.radians(-151.)
profiles=json.loads((D/'sets.json').read_text('utf8'))
profiles[0][1]=[np.cos(e)*np.sin(a),np.cos(e)*np.cos(a),np.sin(e)]
(D/'sets.json').write_text(json.dumps(profiles,ensure_ascii=False),'utf8')
pg.display.init();pg.display.set_mode((64,64),pg.OPENGL|pg.HIDDEN|pg.DOUBLEBUF)
ctx=gl.create_context(require=330)
shader="""#version 330
in vec2 uv;out vec4 fc;uniform sampler2D exr;uniform float offset;
void main(){
 vec3 rgb=texture(exr,uv+vec2(offset,0.)).rgb*vec3(1.02,1.13,1.30);
 vec3 map=pow(max(vec3(0.),rgb/(.718+rgb)),vec3(.454545));
 vec3 light=mix(map,vec3(.79,.857,.926),smoothstep(.44,.521,uv.y));
 fc=vec4(light,1.);
}
"""
p=ctx.program(vertex_shader=Path('data/pass.vert').read_text(),fragment_shader=shader)
tex=ctx.texture((w,h),3,np.ascontiguousarray(img[:,:,:3],dtype='f4'),dtype='f4');tex.repeat_y=False;tex.use(0)
p['exr']=0;p['offset']=float(az-a/(2*np.pi))
fb=ctx.simple_framebuffer((w,h));fb.use()
ctx.vertex_array(p,[]).render(vertices=3);ctx.finish()
Image.frombytes('RGB',(w,h),fb.read(components=3)).save(D/'0.jpg',quality=97,subsampling=0)
print('day',w,h,profiles[0],ctx.error);pg.quit()

