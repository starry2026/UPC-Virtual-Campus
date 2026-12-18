"""Extend the original nine skies in place, keeping all 27 weather bookmarks."""
import bpy,gzip,math
from pathlib import Path
import numpy as np
from orbitalworld import SKIES,load_image,state,setup
ROOT=Path.cwd()/'data/orbit'
NEW=range(28,34)
def extra(sock,get):
 for f in NEW:
  sock.default_value=get(*state(f))
  sock.keyframe_insert(data_path='default_value',frame=f)
def skies(sc):
 setup(sc,False)
 world=sc.world;tree=world.node_tree;nodes=tree.nodes
 world.name='唐岛湾 · 十一种天空与天气'
 clouds=next(n for n in nodes if n.label=='雨层与雪雾')
 fill=next(n for n in nodes if n.label=='漫反射补光')
 angle=next(n for n in nodes if n.type=='VECTOR_ROTATE')
 old=clouds.inputs[1].links[0].from_socket
 for i in (9,10):
  image=nodes.new('ShaderNodeTexEnvironment');image.location=(-1030,-2070-(i-9)*404)
  image.label=SKIES[i][0];image.image=load_image(str(i)+'.jpg')
  tree.links.new(angle.outputs[0],image.inputs[0])
  m=nodes.new('ShaderNodeMixRGB');m.location=(-511+237*(i-9),-1770)
  m.label=SKIES[i][0]
  tree.links.new(old,m.inputs[1]);tree.links.new(image.outputs[0],m.inputs[2])
  m.inputs[0].default_value=0.;m.inputs[0].keyframe_insert(data_path='default_value',frame=27)
  extra(m.inputs[0],lambda k,w:float(k==i));old=m.outputs[0]
 tree.links.new(old,clouds.inputs[1])
 mood=clouds.inputs[2].links[0].from_node
 extra(mood.inputs[2],lambda i,w:(.041,.071,.105,1.)if w==1 else(.128,.167,.224,1.))
 extra(clouds.inputs[0],lambda i,w:[0.,.29,.357][w])
 extra(fill.inputs[2],lambda i,w:tuple(c*[1.,.92,1.18][w]for c in ((.042,.064,.125)if i==9 else(.04,.092,.112)))+(1.,))
 for tree in list(bpy.data.node_groups)+[m.node_tree for m in bpy.data.materials if m.node_tree]:
  for n in tree.nodes:
   if n.type!='VALUE':continue
   if n.label=='降雨':extra(n.outputs[0],lambda i,w:float(w==1))
   if n.label=='降雪':extra(n.outputs[0],lambda i,w:float(w==2))
   if n.label=='枝梢落雪':extra(n.outputs[0],lambda i,w:.76 if w==2 else 0.)
   if n.label=='夜间室内照明':extra(n.outputs[0],lambda i,w:.806)
 for ob in bpy.data.collections['12  风雪 · 天气预览'].objects:
  mode=1 if '雨' in ob.name else 2
  for f in NEW:
   ob.hide_render=ob.hide_viewport=state(f)[1]!=mode
   for k in ('hide_render','hide_viewport'):ob.keyframe_insert(data_path=k,frame=f)
def on_arrival(o):
 for f in (1,27,*NEW):
  o.hide_render=o.hide_viewport=state(f)[0]!=10
  for key in ('hide_render','hide_viewport'):o.keyframe_insert(data_path=key,frame=f)
def craft(col):
 raw=np.frombuffer(gzip.open(ROOT/'craft.gz').read(),'<f4').reshape(-1,4,9)
 verts=raw[:,:,:3].reshape(-1,3)
 mesh=bpy.data.meshes.new('蚀星来客 · 护甲、悬挂核心与引擎')
 mesh.from_pydata(verts.tolist(),[],np.arange(len(verts)).reshape(-1,4).tolist());mesh.update()
 ob=bpy.data.objects.new('降临 · 母舰',mesh);col.objects.link(ob)
 ob.location=(-62.,873.,252.)
 colors=[(.123,.172,.221),(.203,.245,.259),(.234,.183,.137),(.055,.067,.088),(.141,.178,.201),(.078,.081,.1),(.207,.866,1.),(1.,.382,.089)]
 ids=[]
 for j,albedo in enumerate(colors):
  for k in range(3):
   a=bpy.data.materials.new(['装甲','夹层','黄铜','龙骨','导流板','内槽','冷光','信号灯'][j]+' · '+str(k+1))
   a.use_nodes=True;p=a.node_tree.nodes.get('Principled BSDF')
   value=tuple(c*(.54,.804,1.03)[k] for c in albedo)+(1.,)
   a.diffuse_color=value;p.inputs['Base Color'].default_value=value
   p.inputs['Metallic'].default_value=.61 if j<6 else .12
   p.inputs['Roughness'].default_value=.33+.08*k
   if j>=6:
    p.inputs['Emission Color'].default_value=value
    p.inputs['Emission Strength'].default_value=2.39 if j==6 else 1.75
   mesh.materials.append(a)
 ids=raw[:,0,6].astype('i4')*3+np.clip(((raw[:,0,7]-.544)*3.476).astype('i4'),0,2)
 mesh.polygons.foreach_set('material_index',np.ascontiguousarray(ids,'i4'))
 on_arrival(ob)
 ob['帧号']='29、31、33；动态降临在自由漫游中播放'
 l=bpy.data.lights.new('引擎 · 核心天光','POINT');l.color=(.071,.739,.97);l.energy=14246.;l.shadow_soft_size=13.7
 beam=bpy.data.objects.new('引擎 · 核心天光',l);col.objects.link(beam)
 beam.location=(-62.,873.,183.);on_arrival(beam)
 return ob
def pools(col):
 points=np.frombuffer(gzip.open(ROOT/'glow.gz').read(),'<f4').reshape(-1,4)
 sources={}
 for i,(x,y,z,k) in enumerate(points):
  # Two luminous strips above one entrance share one physical light.
  if k<.4 and (len(points)-i)%2:continue
  if k<.4:x,y,z=(points[i,:3]+points[i+1,:3])/2
  entry=k<.54
  desc='门灯' if entry else '廊灯' if z<5. else '路灯' if z<9.5 else '球场灯'
  if desc not in sources:
   light=bpy.data.lights.new(desc,'POINT');light.color=(1.,.683,.396)if z<5. else (1.,.777,.552)
   light.energy=0.;light.keyframe_insert(data_path='energy',frame=27)
   light.shadow_soft_size=.274 if z<5. else .43
   light.energy=8.76 if entry else 13.45 if z<5. else 113.1 if z<9.5 else 156.
   light.keyframe_insert(data_path='energy',frame=28);sources[desc]=light
  lamp=bpy.data.objects.new(desc+' %03d'%(i+1),sources[desc]);col.objects.link(lamp)
  lamp.location=(x,y,z-(.229 if z<5. else .314))
  lamp.hide_select=True
 return len(col.objects)
def install(sc):
 skies(sc)
 def make(name):
  col=bpy.data.collections.new(name);sc.collection.children.link(col);return col
 ship=craft(make('17  蚀星 · 降临'))
 lights=pools(make('18  月夜 · 门厅和道路灯具'))
 sc['夜景']='28 月夜 · 29 母舰 · 30、31 雨中 · 32、33 雪中。原有 1–27 帧顺序保留。'
 for f in [1,10,19,27,28,29,30,31,32,33]:
  sc.frame_set(f)
  i,w=state(f)
  assert ship.hide_render==(i!=10)
  assert sum(int(not o.hide_render)for o in bpy.data.collections['12  风雪 · 天气预览'].objects)==int(w>0)
 sc.frame_set(1)
 print('Lunar extension',lights,'lights,',len(ship.data.polygons),'hull panels',flush=True)
