"""Blender 5.x. Eleven skies, each in clear, rainy and snowy conditions."""
import bpy,json,math
from pathlib import Path
from mathutils import Vector
ROOT=Path.cwd()/'data'/'orbit'
SKIES=json.loads((ROOT/'sets.json').read_text('utf8'))
COUNT=len(SKIES)
FRAMES=range(1,3*COUNT+1)
SEASONS=('晴天','下雨','下雪')
def state(f):
 # Preserve the 27 historic bookmarks and append each new pair, clear/rain/snow.
 if f<=27:return (f-1)%9,(f-1)//9
 return 9+(f-28)%2,(f-28)//2
def keyframe(sock,get):
 for f in FRAMES:
  sock.default_value=get(*state(f))
  sock.keyframe_insert(data_path='default_value',frame=f)
def load_image(name,packed=False):
 path=ROOT/name
 if (ROOT/'blender'/name).is_file():path=ROOT/'blender'/name
 im=bpy.data.images.load(str(path),check_existing=False)
 im.name='天幕 · '+name
 if packed:
  im.colorspace_settings.name='Non-Color';im.alpha_mode='CHANNEL_PACKED'
 im.pack()
 return im
def setup(sc,replace_world=True):
 sc['显存管理']='内嵌 4K 天空用于 Cycles 预览，桌面与 Three.js 使用原始 8K 星空。'
 sc.frame_start=1;sc.frame_end=3*COUNT
 sc['天空切换']='1–9 晴天，10–18 下雨，19–27 下雪。每组依次为地球、冥王星、火星、环星、船底座、冰裂星、熔岩星、双环星、黑洞。28 月夜、29 降临，30–31 雨夜，32–33 雪夜。'
 sc['天气说明']='时间轴为切换用的静态天气样片。雨雪粒子展示在当前相机附近。连续漫游和动态天气请用桌面程序或 Three.js。'
 sun=next(o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN')
 if replace_world:
  old=sc.world
  world=bpy.data.worlds.new('唐岛湾 · 十一种天空与天气');sc.world=world
  if old is not None and old.users==0:bpy.data.worlds.remove(old)
  world.use_nodes=True;tree=world.node_tree;nodes=tree.nodes;nodes.clear()
  def put(k,x,y):
   ob=nodes.new('ShaderNode'+k);ob.location=(x,y);return ob
  link=tree.links.new
  rot=put('VectorRotate',-2020,100);rot.rotation_type='AXIS_ANGLE'
  link(put('TexCoord',-2250,100).outputs['Generated'],rot.inputs['Vector'])
  rot.inputs['Axis'].default_value=(0,0,1);rot.inputs['Angle'].default_value=-math.pi/2
  sky=None
  for i,(name,d) in enumerate(SKIES):
   tex=put('TexEnvironment',-1730,740-334*i);tex.label=name
   tex.image=load_image(str(i)+'.jpg')
   link(rot.outputs[0],tex.inputs[0])
   if i==0:sky=tex.outputs['Color'];continue
   m=put('MixRGB',-1550+i*179,700-i*213);m.label=name
   link(sky,m.inputs[1]);link(tex.outputs['Color'],m.inputs[2])
   keyframe(m.inputs[0],lambda k,w:float(i==k))
   sky=m.outputs[0]
  cloud=put('TexEnvironment',-654,-1210);cloud.label='三维云层'
  cloud.image=load_image('storm.jpg',True)
  link(rot.outputs[0],cloud.inputs[0])
  channel=put('SeparateXYZ',-253,-1260);link(cloud.outputs[0],channel.inputs[0])
  mood=put('MixRGB',20,-990);mood.blend_type='MULTIPLY';mood.inputs[0].default_value=1.
  link(channel.outputs[0],mood.inputs[1])
  def atmosphere(i,w):
   if i==0:return (.323,.394,.468,1.) if w==1 else (.94,1.,1.17,1.)
   return (.061,.091,.14,1.) if w==1 else (.146,.213,.286,1.)
  keyframe(mood.inputs[2],atmosphere)
  clouds=put('MixRGB',276,-675);clouds.label='雨层与雪雾'
  keyframe(clouds.inputs[0],lambda i,w:0. if w==0 else .993 if i==0 else .41 if w==1 else .54)
  link(sky,clouds.inputs[1]);link(mood.outputs[0],clouds.inputs[2])
  lp=put('LightPath',236,-214)
  fill=put('MixRGB',509,-295);fill.label='漫反射补光';fill.blend_type='ADD'
  link(lp.outputs['Is Diffuse Ray'],fill.inputs[0]);link(clouds.outputs[0],fill.inputs[1])
  lighting=[(.114,.133,.148),(.086,.136,.246),(.17,.094,.082),(.155,.138,.147),(.112,.127,.251),(.075,.175,.224),(.247,.085,.073),(.159,.114,.218),(.156,.131,.177),(.033,.062,.112),(.043,.083,.098)]
  keyframe(fill.inputs[2],lambda i,w:tuple(v*(1.,.898,1.24)[w] for v in lighting[i])+(1.,))
  bg=put('Background',772,-199);link(fill.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1.155
  link(bg.outputs[0],put('OutputWorld',1006,-170).inputs[0])
 for m in list(sc.timeline_markers):
  if m.name in [a[0]for a in SKIES]:sc.timeline_markers.remove(m)
 for f in FRAMES:
  k,w=state(f)
  name,vector=SKIES[k]
  label=SEASONS[w]+' / '+name
  if label not in sc.timeline_markers:sc.timeline_markers.new(label,frame=f)
  sun.rotation_euler=(-Vector(vector)).to_track_quat('-Z','Y').to_euler()
  sun.keyframe_insert(data_path='rotation_euler',frame=f)
  sun.data.energy=[3.66,1.44,3.27,2.16,1.57,1.76,2.37,2.13,1.85,.573,.754][k]*(1.,.173,.241)[w]
  sun.data.angle=[.018,.005,.029,.015,.012,.017,.027,.019,.062,.116,.093][k] if not w else .38
  sun.data.color=[(1,.935,.855),(.49,.713,1),(1,.51,.24),(1,.746,.5),(.65,.775,1),(.475,.814,1.),(1.,.36,.129),(.825,.631,1.),(1.,.578,.341),(.542,.723,1.),(.478,.908,1.)][k]
  for field in ('energy','angle','color'):sun.data.keyframe_insert(data_path=field,frame=f)
 if replace_world:
  import blendweather
  blendweather.setup(sc)
 sc.frame_set(1)

