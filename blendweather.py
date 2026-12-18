"""Shared physically-based weather layer for the packaged Cycles model."""
import bpy,numpy as np
from orbitalworld import load_image,FRAMES,keyframe,COUNT,state
class Nodes:
 def __init__(self,t,x=0,y=0):
  self.t=t;self.x=x;self.y=y
 def link(self,n,i,p):
  a=n.inputs[i]
  if isinstance(p,bpy.types.NodeSocket):self.t.links.new(p,a)
  elif p!=None:a.default_value=p
 def node(self,k,x,y,**kw):
  n=self.t.nodes.new('ShaderNode'+k);n.location=(self.x+x,self.y+y)
  for attr,value in kw.items():setattr(n,attr,value)
  return n
 def math(self,act,a,b,x,y,clip=False):
  n=self.node('Math',x,y,operation=act,use_clamp=clip)
  self.link(n,0,a);self.link(n,1,b);return n.outputs[0]
 def noise(self,p,scale,detail,x,y):
  n=self.node('TexNoise',x,y)
  for k,v in [('Vector',p),('Scale',scale),('Detail',detail),('Roughness',.54)]:self.link(n,k,v)
  return n.outputs[0]
def layer():
 t=bpy.data.node_groups.new('风雪 · 遮挡与表面','ShaderNodeTree')
 for name in ['露天','雨膜','积雪','粉雪','细纹']:
  t.interface.new_socket(name=name,in_out='OUTPUT',socket_type='NodeSocketFloat')
 out=t.nodes.new('NodeGroupOutput');out.location=(1220,65)
 a=Nodes(t)
 geo=a.node('NewGeometry',-1570,52);pos=geo.outputs['Position']
 sep=a.node('SeparateXYZ',-1340,0);a.link(sep,0,pos)
 x,y,z=sep.outputs
 normal=a.node('SeparateXYZ',-1290,-333);a.link(normal,0,geo.outputs['Normal'])
 slope=a.math('MULTIPLY',normal.outputs[2],1.14,-990,-305,True)
 map0=a.node('VectorMath',-1300,402,operation='MULTIPLY_ADD')
 a.link(map0,0,pos);a.link(map0,1,(1/1280,-1/1160,0));a.link(map0,2,(.5,840/1160,0))
 img=a.node('TexImage',-1020,511);img.image=load_image('cover.png',True);img.interpolation='Closest';img.extension='CLIP'
 a.link(img,0,map0.outputs[0]);bits=a.node('SeparateXYZ',-663,547);a.link(bits,0,img.outputs[0])
 hi=a.math('MULTIPLY',bits.outputs[0],255.,-467,639)
 lo=a.math('MULTIPLY',bits.outputs[1],.99609375,-467,432)
 height=a.math('ADD',hi,lo,-195,526)
 exposed=a.math('LESS_THAN',height,a.math('ADD',z,4.16,-447,190),26,260)
 wet=a.node('Value',-150,-174,label='降雨');snow=a.node('Value',-150,-279,label='降雪')
 keyframe(wet.outputs[0],lambda i,w:float(w==1));keyframe(snow.outputs[0],lambda i,w:float(w==2))
 n=a.noise(pos,.79,4,-1010,-596)
 grain=a.noise(pos,72.,2.5,-1000,-1074)
 speck=a.math('ADD',a.math('MULTIPLY',n,1.98,-683,-602),-.44,-458,-602,True)
 water=a.math('MULTIPLY',exposed,wet.outputs[0],276,128)
 puddle=a.math('MULTIPLY',speck,slope,15,-598)
 film=a.math('MULTIPLY',water,a.math('ADD',puddle,.083,270,-477,True),492,133)
 sr=a.math('MULTIPLY',snow.outputs[0],exposed,260,-166)
 powder=a.math('MULTIPLY',sr,slope,555,-220)
 fine=a.math('MULTIPLY',speck,powder,760,-470)
 for i,v in enumerate((exposed,film,powder,fine,grain)):a.link(out,i,v)
 return t
def finishes(sc,group):
 for m in list(bpy.data.materials):
  name=m.name.split('.')[0]
  if not m.node_tree or name in ('Laboratory','School name','Sculpture','Arts','Bay water','City','Library','Facade','Glass'):continue
  t=m.node_tree
  p=next((n for n in t.nodes if n.type=='BSDF_PRINCIPLED'),None)
  if not p:continue
  leaf=name=='Foliage'
  a=Nodes(t,p.location.x-1110,p.location.y-1040)
  field=a.node('Group',0,0,node_tree=group,label='露天 · 雨膜 · 积雪')
  road=name=='Asphalt'
  weight=.29 if road else .61 if name in ('Paving','Rubber safety tiles') else .841 if name in ('Lawn','Concrete') else .93
  if leaf:
   snow=a.node('Value',-18,-312,label='枝梢落雪')
   keyframe(snow.outputs[0],lambda i,w:.76 if w==2 else 0.)
   image=next(n for n in t.nodes if n.type=='TEX_IMAGE')
   tone=a.node('RGBToBW',-243,-631);a.link(tone,0,image.outputs[0])
   snowMask=a.math('MULTIPLY',snow.outputs[0],a.math('MULTIPLY',tone.outputs[0],4.46,0,-529,True),230,-204)
  else:
   snowMask=a.math('MULTIPLY',field.outputs[3 if road else 2],weight,254,-271)
  col=p.inputs['Base Color']
  source=col.links[0].from_socket if col.is_linked else tuple(col.default_value)
  wet=a.node('MixRGB',423,75,label='湿面色阶');wet.blend_type='MULTIPLY'
  a.link(wet,0,field.outputs[1]);a.link(wet,1,source);a.link(wet,2,(.36,.434,.559,1.))
  snowCol=a.node('MixRGB',687,-117,label='冬雪');a.link(snowCol,0,snowMask)
  a.link(snowCol,1,wet.outputs[0]);a.link(snowCol,2,(.797,.857,.907,1.))
  a.link(p,'Base Color',snowCol.outputs[0])
  if name not in ('Windows','Foliage'):
   film=a.math('MULTIPLY',field.outputs[1],.99 if road else .707,398,-547)
   a.link(p,'Coat Weight',film);a.link(p,'Coat Roughness',.075 if road else .119)
   a.link(p,'Coat IOR',1.331)
   bump=a.node('Bump',699,-583,label='雨膜细纹')
   a.link(bump,'Height',field.outputs[4]);a.link(bump,'Strength',.18);a.link(bump,'Distance',.0016)
   a.link(p,'Coat Normal',bump.outputs[0])
  if name=='Windows':
   g=a.node('NewGeometry',-620,-766)
   q=a.node('VectorMath',-359,-772,operation='MULTIPLY');a.link(q,0,g.outputs['Position']);a.link(q,1,(.383,.383,.287))
   floor=a.node('VectorMath',-127,-780,operation='FLOOR');a.link(floor,0,q.outputs[0])
   rnd=a.node('TexWhiteNoise',118,-817);a.link(rnd,0,floor.outputs[0])
   bulb=a.math('GREATER_THAN',rnd.outputs[0],.757,342,-768)
   bright=a.node('Value',335,-1036,label='夜间室内照明');keyframe(bright.outputs[0],lambda i,w:.05 if i==0 and w==0 else .32 if i==0 else 1.095)
   cast=a.math('MULTIPLY',bulb,bright.outputs[0],612,-863)
   a.link(p,'Emission Color',(.907,.59,.281,1.));a.link(p,'Emission Strength',cast)
def shower(sc,group,col,mode):
 rng=np.random.default_rng(1000+mode);rain=mode==1
 n=24600 if rain else 17700
 name='雨丝 · 相机周围' if rain else '雪片 · 相机周围'
 centers=rng.uniform(-.5,.5,(n,1,3))*rng.choice([17.,31.,49.],(n,1,1))
 if rain:
  body=np.array([[-1,0,0],[1,0,0],[0,0,1],[0,-1,0],[0,1,0],[0,0,1]],'f')
  v=body[None,:,:]*rng.uniform(.0012,.0036,(n,1,1))
  v[:,[2,5],:]=rng.uniform(.136,.421,(n,1,1))*np.array([-.113,-.028,1.])
  tri=np.arange(n*6).reshape(-1,3)
 else:
  body=np.array([[-1,0,0],[1,0,0],[0,-1,0],[0,1,0],[0,0,-1],[0,0,1]],'f')
  v=body[None,:,:]*rng.uniform(.0039,.0211,(n,1,1))*rng.uniform(.64,1.38,(n,1,3))
  shape=np.array([[a,b,c]for a in (0,1) for b in (2,3)for c in (4,5)])
  tri=(shape[None,:,:]+np.arange(n)[:,None,None]*6).reshape(-1,3)
 mesh=bpy.data.meshes.new(name)
 mesh.from_pydata((v+centers).reshape(-1,3).tolist(),[],tri.tolist());mesh.update()
 ob=bpy.data.objects.new(name,mesh);col.objects.link(ob)
 ob.visible_shadow=ob.visible_diffuse=ob.visible_glossy=ob.visible_transmission=False
 for j in range(3):
  fc=ob.driver_add('location',j);drv=fc.driver;drv.type='SUM'
  val=drv.variables.new();val.type='SINGLE_PROP'
  target=val.targets[0];target.id_type='SCENE';target.id=sc;target.data_path='camera.location[%d]'%j
 for f in FRAMES:
  ob.hide_render=ob.hide_viewport=state(f)[1]!=mode
  for path in ('hide_render','hide_viewport'):ob.keyframe_insert(data_path=path,frame=f)
 m=bpy.data.materials.new(name);m.use_nodes=True
 m.cycles.emission_sampling='NONE';t=m.node_tree;t.nodes.clear();a=Nodes(t)
 field=a.node('Group',-613,130,node_tree=group)
 camera=a.node('CameraData',-635,405)
 fade=a.math('GREATER_THAN',camera.outputs['View Distance'],.89,-438,356)
 sky=a.math('MULTIPLY',field.outputs[0],fade,-231,323)
 strength=a.math('MULTIPLY',sky,.213 if rain else .796,-10,372)
 s=a.node('MixShader',242,264);a.link(s,0,strength)
 a.link(s,1,a.node('BsdfTransparent',-27,99).outputs[0])
 white=a.node('Emission',-30,-70);a.link(white,0,(.433,.535,.677,1.) if rain else (.878,.958,1.,1.))
 a.link(white,1,.823 if rain else 1.118);a.link(s,2,white.outputs[0])
 a.link(a.node('OutputMaterial',461,289),0,s.outputs[0]);mesh.materials.append(m)
def setup(sc):
 group=layer();finishes(sc,group)
 col=bpy.data.collections.new('12  风雪 · 天气预览');sc.collection.children.link(col)
 for mode in [1,2]:shower(sc,group,col,mode)
 sc.frame_set(1)
