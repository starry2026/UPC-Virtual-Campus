"""Non-destructive material additions for both copies of the campus file."""
from pathlib import Path
import json,bpy,numpy as np,gzip
BASE=Path.cwd()
root=BASE/'data'/'inside'
def coatings(materials):
 stash=BASE/'webassets'/'finishes'
 images={}
 for rec in json.loads((root/'finish.json').read_text()):
  tag=rec['id']
  for what in ('Diffuse','Rough','nor_gl'):
   im=bpy.data.images.load(str(stash/(tag+'_'+what+'.jpg')))
   im.colorspace_settings.name='Non-Color';im.pack()
   im['来源']=rec['source'];im['许可']='CC0'
   images[tag,what]=im
 bounce=bpy.data.images.load(str(root/'bounce.png'));bounce.colorspace_settings.name='Non-Color'
 bounce.name='室内光场 · 漫反射二次反弹';bounce.pack()
 def new(tree,kind,x,y,label):
  ob=tree.nodes.new('ShaderNode'+kind);ob.location=(x,y);ob.label=label;return ob
 def use(m,key,size,effect,normal=.078,gloss=.31,room=False):
  tree=m.node_tree;link=tree.links.new
  shader=next((n for n in tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
  if shader is None:return
  x,y=shader.location;x-=960;y-=844
  coord=new(tree,'TexCoord',x,y,'以米为单位');mul=new(tree,'VectorMath',x+172,y,'纹理尺度')
  mul.operation='SCALE';mul.inputs['Scale'].default_value=1./size
  link(coord.outputs['Object'] if room else new(tree,'NewGeometry',x,y-181,'建筑空间').outputs['Position'],mul.inputs[0])
  tex=[]
  for i,(what,label) in enumerate((('Diffuse','饰面颜色'),('Rough','反射粗糙度'),('nor_gl','表面纹理'))):
   img=new(tree,'TexImage',x+396,y-i*292,key+' · '+label);img.image=images[key,what];img.projection='BOX';img.projection_blend=.112
   link(mul.outputs[0],img.inputs[0]);tex.append(img.outputs['Color'])
  col=shader.inputs['Base Color']
  if col.is_linked:
   tint=col.links[0].from_socket
   mix=new(tree,'MixRGB',x+720,y+18,'局部色差');mix.blend_type='SOFT_LIGHT'
   mix.inputs[0].default_value=effect;link(tint,mix.inputs[1]);link(tex[0],mix.inputs[2]);link(mix.outputs[0],col)
  rough=shader.inputs['Roughness']
  out=new(tree,'MixRGB',x+730,y-245,'粗糙度变化');out.inputs[0].default_value=gloss
  if rough.is_linked:link(rough.links[0].from_socket,out.inputs[1])
  else:out.inputs[1].default_value=(rough.default_value,)*3+(1.,)
  link(tex[1],out.inputs[2]);link(out.outputs[0],rough)
  bump=new(tree,'Bump',x+753,y-529,'细部凹凸')
  bump.inputs['Strength'].default_value=normal;bump.inputs['Distance'].default_value=.0029 if room else .006
  old=shader.inputs['Normal']
  if old.is_linked:link(old.links[0].from_socket,bump.inputs['Normal'])
  link(tex[0],bump.inputs['Height'])
  # Blend the scan normals at a low strength so existing rain and panel relief remain active.
  nm=new(tree,'NormalMap',x+923,y-774,'扫描法线');nm.space='OBJECT';nm.inputs['Strength'].default_value=.11
  link(tex[2],nm.inputs['Color'])
  comb=new(tree,'MixRGB',x+1165,y-643,'叠加原饰面法线');comb.inputs[0].default_value=.146
  link(bump.outputs[0],comb.inputs[1]);link(nm.outputs[0],comb.inputs[2]);link(comb.outputs[0],old)
  m['实景材质']=key
 def gi(m):
  tree=m.node_tree;link=tree.links.new
  lamp=next(n for n in tree.nodes if n.type=='EMISSION')
  direct=lamp.inputs[0].links[0].from_socket
  tex=new(tree,'TexImage',-758,1047,'二次漫反射');tex.image=bounce
  bump=new(tree,'MixRGB',-435,993,'家具与墙面间接色');bump.blend_type='MULTIPLY';bump.inputs[0].default_value=.385
  link(direct,bump.inputs[1]);link(tex.outputs[0],bump.inputs[2]);link(bump.outputs[0],lamp.inputs[0])
 names={m.name.split('.')[0]:m for m in bpy.data.materials}
 for n,k,scale,amt in [('Limestone','granite_tile_03',1.237,.371),('Concrete','painted_plaster_wall',1.41,.261),('Steel','metal_plate_02',.88,.281),('Library','granite_tile_03',1.21,.216),('Granite','terrazzo_tiles',1.44,.228),('Facade','painted_plaster_wall',1.44,.142)]:
  if n in names:use(names[n],k,scale,amt,gloss=.182)
 for n in ('Windows','Glass'):
  if n not in names:continue
  for node in names[n].node_tree.nodes:
   if node.type=='BSDF_PRINCIPLED':
    node.inputs['IOR'].default_value=1.51
    node.inputs['Coat Weight'].default_value=.352
    node.inputs['Coat Roughness'].default_value=.116
  names[n]['面层']='透明清漆与低粗糙度反射'
 gi(materials[0])
 for label,key,size,rough in [('书桌和柜体','oak_veneer_02',1.13,.395),('寝具与窗帘','cotton_jersey',.485,.864),('楼地面','terrazzo_tiles',1.204,.457),('座面','rough_linen',.41,.786),('阅览区木地板','white_oak_veneer',1.89,.441)]:
  mat=materials[0].copy();mat.name='楼内 / '+label
  next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Roughness'].default_value=rough
  use(mat,key,size,.38,normal=.183,gloss=.326,room=True);materials.append(mat)
 use(materials[0],'painted_plaster_wall',1.837,.292,.11,.252,True)
 use(materials[5],'granite_tile_03',1.038,.182)
 use(materials[6],'metal_plate_02',.728,.158,.141,.19)
 print('packed scanned finishes',len(images),'shaders',len(materials),flush=True)

def windows(scene,data,materials,mesh,rows,group,attach):
 section=group('16  外窗 · 窗框、压条与滴水檐',scene.collection)
 sources=group('窗框样件 · 由几何节点引用',section)
 sources.hide_render=True;sources.hide_viewport=True
 geo=bpy.data.node_groups.new('门窗 / 按实测模型窗洞布置','GeometryNodeTree')
 geo.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry')
 
 geo.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
 def n(kind,x,y):
  q=geo.nodes.new(kind);q.location=(x,y);return q
 inp=n('NodeGroupInput',-611,165);out=n('NodeGroupOutput',291,171)
 source=n('GeometryNodeCollectionInfo',-351,21)
 source.inputs['Collection'].default_value=sources
 source.inputs['Separate Children'].default_value=True
 source.inputs['Reset Children'].default_value=True
 index=n('GeometryNodeInputNamedAttribute',-353,-573);index.data_type='INT';index.inputs['Name'].default_value='template'
 rot=n('GeometryNodeInputNamedAttribute',-335,-279);rot.data_type='FLOAT_VECTOR';rot.inputs['Name'].default_value='orientation'
 ins=n('GeometryNodeInstanceOnPoints',-21,168)
 link=geo.links.new
 link(inp.outputs[0],ins.inputs['Points']);ins.inputs['Pick Instance'].default_value=True
 link(index.outputs['Attribute'],ins.inputs['Instance Index'])
 link(source.outputs[0],ins.inputs['Instance']);link(rot.outputs['Attribute'],ins.inputs['Rotation']);link(ins.outputs[0],out.inputs[0])
 raw=np.frombuffer(gzip.open(root/'windowtrim.gz').read(),'<f4').reshape(-1,5)
 for idx,k in enumerate(np.unique(raw[:,0])):
  f=raw[raw[:,0]==k];title='外窗 '+str(int(k)).zfill(3)
  g=mesh(title,rows(int(k)),materials,True);tmp=attach(sources,title+' · 样件',g)
  dots=bpy.data.meshes.new(title+' · 位置');dots.from_pydata(f[:,1:4].tolist(),[],[]);dots.update()
  a=dots.attributes.new(name='orientation',type='FLOAT_VECTOR',domain='POINT')
  r=np.zeros((len(f),3),'f4');r[:,2]=f[:,4];a.data.foreach_set('vector',r.ravel())
  holder=attach(section,title+' · '+str(len(f))+' 处',dots)
  dots.attributes.new(name='template',type='INT',domain='POINT').data.foreach_set('value',np.full(len(f),idx,'i4'))
  mod=holder.modifiers.new('布置窗框','NODES');mod.node_group=geo
  holder['数量']=len(f)
 scene['窗框与滴水边']=len(raw)
 bpy.context.view_layer.update()
 deps=bpy.context.evaluated_depsgraph_get()
 observed=sum(1 for o in deps.object_instances if o.is_instance and o.object.name.startswith('外窗 ') and '样件' in o.object.name)
 print('window instances',len(raw),observed,len(section.objects),flush=True)
 assert observed==len(raw),(observed,len(raw))
