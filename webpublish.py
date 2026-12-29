"""Build a single file, offline Three.js viewer of the existing full-campus model."""
import json,base64,sys,gzip,re
from pathlib import Path
import numpy as np
from PIL import Image
from livegraphics import readset,shader
from orbits import NAMES,PROFILES,VALUES,DEFAULT,WEATHER
from concurrent.futures import ThreadPoolExecutor
base=Path(sys.argv[1]);out=base/'tested'/'唐岛湾漫游·空间重构版.html'
out.parent.mkdir(parents=True,exist_ok=True)
data=Path('data')
cache=base/'mesh'
lib=Path('webassets')
B64=lambda b:base64.b64encode(b).decode('ascii')
mats=json.loads((data/'pbr/assets.json').read_text())
if not (cache/'paint.gz').exists():
 with ThreadPoolExecutor(7)as pool:t=list(pool.map(readset,[(m['id'],512)for m in mats]))
 c=np.stack([m[0] for m in t]);n=np.stack([m[1] for m in t])
 spill=np.load(data/'orbit/courts.npy')[::2,::2];c=np.concatenate((c,spill[None]))
 (cache/'paint.gz').write_bytes(gzip.compress(c.tobytes(),compresslevel=2))
 (cache/'relief.gz').write_bytes(gzip.compress(n.tobytes(),compresslevel=2))
def src(fn):
 s=shader(fn).replace('#version 330','''precision highp float;
precision highp int;
precision highp sampler2D;
precision highp sampler2DShadow;
precision highp sampler2DArray;
precision highp sampler3D;''')
 if fn=='depth.frag':
  s=s.replace('void main(){','out vec4 maskValue;void main(){maskValue=vec4(1.);')
 if fn=='scene.frag':
  s=s.replace('texture(stoneTex,C.xy)','texture(paintMap,vec3(clamp(C.xy,.001,.999)*vec2(1.,682./1024.),19.))').replace('texture(stoneTex,coord/vec2(1024.,682.))','texture(paintMap,vec3(clamp(coord,vec2(.51),vec2(1023.4,681.4))/1024.,19.))')
  s=s[:s.index('vec3 planar(')]+'''vec3 planar(vec3 p,vec3 n,vec3 col,vec3 dir,float rnd){return col;}
'''+s[s.index('uniform vec3 average'):]
  s=s[:s.index('float localSun(')]+'''float localSun(vec3 a,vec3 b,float coarse){return coarse;}
'''+s[s.index('vec3 cell('):]
  s=s[:s.index('vec3 reflectedScene(')]+'''vec3 reflectedScene(vec3 p,vec3 n,vec3 d,vec3 c,float dist,float rough){return c;}
vec3 bounce(vec3 base,vec3 p,vec3 n,float d){return base;}
'''+s[s.index('vec3 finishSurface('):]
  s=s.replace('texture(shadow,q+vec3(off,dot(off,deriv)-.000081))','textureLod(shadow,q+vec3(off,dot(off,deriv)-.000081),0.)')
  head=s.index(' for(int x=-1;x<=1;x++)')
  tail=s.index(' return v/9.',head)
  s=s[:head]+''.join('{vec2 off=vec2(%d.,%d.)/vec2(textureSize(shadow,0));v+=textureLod(shadow,q+vec3(off,dot(off,deriv)-.000081),0.);}'%(x,y) for x in range(-1,2) for y in range(-1,2))+s[tail:]
 return s
stages={k:src(file) for k,file in [('scene','scene.frag'),('tree','scene.vert'),('sky','sky.frag'),('craftV','craft.vert'),('craftF','craft.frag'),('lampV','lamp.vert'),('lampF','lamp.frag'),('depth','depth.frag'),('pass','pass.vert'),('post','post.frag'),('drops','weather.vert'),('trails','weather.frag'),('floor','mirror.frag'),('roomsV','interior.vert'),('roomsF','interior.frag')]}
stages['model']=stages['tree'].replace('in vec4 shift,tint;','const vec4 shift=vec4(0.,0.,0.,1.),tint=vec4(1.,1.,1.,0.);')
stages['tree']=stages['tree'].replace('in vec4 paneCoord;','const vec4 paneCoord=vec4(0);').replace('in vec4 shadeCode;', 'const vec4 shadeCode=vec4(4./255.,0.,4./255.,0.);')
pics={'storm':'orbit/storm.jpg','hero':'hero.jpg','stoneTex':'109.jpg','lib':'21.jpg','gateTex':'gate.jpg','arts':'west3.jpg','lab':'lab.png','leaf':'tree.png','signboard':'signs.png'}
credits=(data/'orbit/credits.txt').read_text('utf-8-sig')+'\n'+(data/'pbr/sources.txt').read_text('utf-8-sig')+'\n'+(data/'pbr/three-license.txt').read_text('utf-8-sig')
pics.pop('stoneTex')
if (data/'district'/'credits.txt').is_file():credits+='\n'+(data/'district'/'credits.txt').read_text('utf8')
credits+='\n'+(data/'steps/sources.txt').read_text('utf8')
metadata={'steps':json.loads((data/'steps/index.json').read_text('utf8')),'start':DEFAULT,'weather':WEATHER,'batches':json.loads((cache/'batches.json').read_text()),'lights':VALUES,'worlds':PROFILES,'src':stages,'sh':np.load(data/'orbit/probe.npy').reshape(len(NAMES),-1).tolist(),'avg':[j for m in mats for j in m['mean']],'pictures':pics,'credits':credits}
html=Path('orbitpage.html').read_text('utf-8-sig').replace('// DRIVER',Path('orbitdriver.js').read_text('utf-8-sig').replace('// INSIDE',Path('threeinside.js').read_text('utf-8-sig').replace('// PATHS',Path('threepath.js').read_text('utf-8-sig')+'\n'+Path('threeopen.js').read_text('utf-8-sig')))).replace('POSTER','data:image/jpeg;base64,'+B64((lib/'poster.jpg').read_bytes()))
left,right=html.split('<!--CACHE-->')
with open(out,'w',encoding='utf8',newline='\n')as f:
 f.write(left)
 def add(k,x):
  f.write('<script type="application/octet-stream" id="d-'+k+'">')
  f.write(B64(x.read_bytes()) if isinstance(x,Path) else x)
  f.write('</script>\n')
 add('config',json.dumps(metadata,ensure_ascii=False).replace('</','<\\/'))
 add('craft',data/'orbit/craft.gz');add('glow',data/'orbit/glow.gz')
 add('windowTrim',data/'inside/windowtrim.gz')
 add('stepBank',data/'steps/bank.gz');add('walkPath',data/'steps/paths.gz')
 from district_runtime import shadow_coordinates
 add('shadeUV',B64(gzip.compress(shadow_coordinates(data),compresslevel=3)))
 add('exposure',data/'pbr/exposure.gz')
 add('finishes',data/'inside/finish.gz')
 add('fixtures',data/'inside/fixtures.gz')
 add('bounced.png',data/'inside/bounce.png')
 add('insidePlans',B64(gzip.compress((data/'inside/manifest.json').read_bytes(),compresslevel=5)))
 for key,file in [('insideMesh','geometry.gz'),('outerMount','facades.gz'),('insideUV','faceUV.gz'),('insideText.png','titles.png'),('indoorLight.png','irradiance.png')]:add(key,data/'inside'/file)
 for i in ['core','module']:add(i,lib/('three.'+i+'.min.js'))
 add('shelter',B64(gzip.compress(Image.open(data/'orbit/cover.png').tobytes(),compresslevel=4)))
 for file in cache.glob('*.gz'):
  if file.stem not in ('paint','relief','paintHD','bumpHD'):add(file.stem,file)
 from finishmaps import web_finishes
 web_finishes(cache)
 add('paint',cache/'paintHD.gz');add('relief',cache/'bumpHD.gz')
 for file in pics.values():add(file,data/file)
 for i in range(len(NAMES)):add('sky'+str(i),data/'orbit'/f'{i}.jpg')
 f.write(right)
print(out,out.stat().st_size)

