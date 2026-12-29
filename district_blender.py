"""Editable neighbourhood layer. The source campus meshes are never cut or replaced."""
from pathlib import Path
import bpy,numpy as np,json
root=Path.cwd()/'data'/'district'
title='19  校外街区 · 建筑轮廓与街道'
styles=['住宅塔楼','玻璃幕墙','板式住宅','公共建筑','商业街区','低层店铺','街巷建筑']
def palette(code):
 # Weather-independent diffuse and an occupancy mask, packed in the alpha
 # channel. 8x8 windows repeat along the facade rather than around the block.
 n=1024;v,u=np.indices((n,n),dtype='f4')/128.
 rev=np.random.default_rng(code*211);rand=rev.random((8,8))[v.astype(int),u.astype(int)]
 x=u%1-.5;y=v%1-(.605 if code==4 else .532)
 size=[(.34,.302),(.467,.385),(.311,.286),(.372,.296),(.402,.18),(.31,.283),(.296,.272)][code]
 edge=np.minimum(size[0]-abs(x),size[1]-abs(y))
 wall=np.array([[.84,.796,.724],[.269,.381,.46],[.864,.789,.679],[.766,.689,.591],[.643,.693,.713],[.843,.745,.601],[.781,.573,.467]][code])
 col=np.ones((n,n,4),'f4');col[:,:,:3]=wall
 col[:,:,:3]*=np.where((v%1)<.053,.853,1.)[:,:,None]
 col[:,:,:3]*=np.where((u%1)<.018,.887,1.)[:,:,None]
 if code==0:col[:,:,:3][(u%4)<1]*=.79
 mask=(edge>.018)
 trim=(abs(edge)<.018)|((edge>0)&((abs(x)<.012)|(abs(y-size[1]*.39)<.014)))
 glass=np.ones((n,n,3),'f4')*[.222,.347,.417]
 glass*=((.57+rand*.627+.24*y)[:,:,None])
 curtain=(rand>.738)&((x<.116)&(y>.052))
 glass[curtain]=[.454,.477,.461]
 col[:,:,:3][edge<-.018]*=np.where((edge>-.053)[edge<-.018],.77,1.)[:,None]
 col[:,:,:3][mask]=glass[mask]
 col[:,:,:3][trim]=[.168,.224,.243]
 col[:,:,:3]**=2.2
 col[:,:,3]=np.where(mask&(~trim)&(rand>.616),.512+.433*rand,0.)
 image=bpy.data.images.new('街区立面 / '+styles[code],width=n,height=n,alpha=True,float_buffer=False)
 image.colorspace_settings.name='Non-Color';image.alpha_mode='CHANNEL_PACKED'
 image.pixels.foreach_set(col.ravel());image.update();image.file_format='PNG';image.pack()
 return image
def facade(code):
 m=bpy.data.materials.new('街区 / '+styles[code]);m.use_nodes=True
 tree=m.node_tree;bs=tree.nodes.get('Principled BSDF');link=tree.links.new
 bs.inputs['Roughness'].default_value=.33 if code==1 else .52
 bs.inputs['Metallic'].default_value=.195 if code==1 else .041
 tex=tree.nodes.new('ShaderNodeTexImage');tex.image=palette(code);tex.location=(-708,222)
 v=tree.nodes.new('ShaderNodeVertexColor');v.layer_name='饰面';v.location=(-625,-166)
 mix=tree.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.693;mix.location=(-293,217)
 link(tex.outputs['Color'],mix.inputs[1]);link(v.outputs['Color'],mix.inputs[2]);link(mix.outputs[0],bs.inputs['Base Color'])
 bs.inputs['Emission Color'].default_value=(.94,.591,.323,1)
 power=tree.nodes.new('ShaderNodeMath');power.operation='MULTIPLY';power.location=(-306,-157)
 link(tex.outputs['Alpha'],power.inputs[0]);link(power.outputs[0],bs.inputs['Emission Strength'])
 for f,x in ((1,0),(27,0),(28,1.67),(33,1.67)):
  power.inputs[1].default_value=x;power.inputs[1].keyframe_insert(data_path='default_value',frame=f)
 return m
def create(exterior,materials,group,attach):
 meta=json.loads((root/'geometry.json').read_text('utf8'))
 records=json.loads((root/'neighborhood.json').read_text('utf8'))['buildings']
 info={b['id']:b for b in records}
 with np.load(root/'district.npz')as data:
  points=data['vertices'];faces=data['indices'];keep=data['keep']
 with np.load(root.parent/'world.npz')as data:positions=data['trees']
 # Retain the original editable trees, hiding only those intersecting the new layer.
 def key(p):return tuple(int(round(float(k)*20.))for k in p[:2])
 covered={key(p)for p in positions[~keep]}
 forest=bpy.data.collections['11  林木 · 共享网格']
 hidden=0
 for obj in forest.objects:
  if key(obj.location) in covered:
   obj.hide_viewport=True;obj.hide_render=True
   obj['遮挡']='新增街区与建筑压盖，可恢复';hidden+=1
 col=group(title,exterior.collection)
 children={k:group(k+' · 街区',col)for k in ('西侧','北侧','东侧')}
 mats=materials[5:7]+[facade(i)for i in range(7)]
 for name,at,n,j,count in meta['blocks']:
  raw=points[at:at+n];tri=faces[j:j+count]-at
  mesh=bpy.data.meshes.new(name)
  center=(raw[:,:3].min(axis=0)+raw[:,:3].max(axis=0))*.5;center[2]=0
  mesh.from_pydata((raw[:,:3]-center).tolist(),[],tri.tolist());mesh.update()
  for m in mats:mesh.materials.append(m)
  mid=raw[:,9].astype('i4')
  tags=np.where(mid>=40,mid-38,np.isin(mid,[3,27]).astype('i4'))
  mesh.polygons.foreach_set('material_index',np.ascontiguousarray(tags[tri[:,0]],dtype='i4'))
  rgb=np.ones((n,4),'f4');rgb[:,:3]=np.power(raw[:,6:9],2.19)
  ids=np.nonzero(mid>=40)[0];phase=raw[ids,8]
  rgb[ids,:3]=np.stack([.74+.256*phase,.771+.198*phase,1.-.25*phase],1)
  attrib=mesh.color_attributes.new(name='饰面',type='FLOAT_COLOR',domain='POINT')
  attrib.data.foreach_set('color',rgb.ravel())
  uv=np.zeros((n,2),'f4')
  uv[ids]=raw[ids,6:8]*[16,8]+np.stack([np.floor(phase*8),np.floor(phase*43)%8],axis=1)/8.
  layer=mesh.uv_layers.new(name='立面开间')
  layer.data.foreach_set('uv',np.ascontiguousarray(uv[tri].ravel(),dtype='f4'))
  side,code=name.split(' / ')
  if code in info:
   rec=info[code];stype=styles[['tower','office','slab','civic','hall','shop','lane'].index(rec['style'])]
   o=attach(children[side],side+' · '+code+' · '+stype,mesh,tuple(center))
   o['数据编号']=code;o['模型檐高 m']=rec['h'];o['数据估计高度 m']=rec['sourceHeight'];o['示意风格']=stype
   o['底图']='GlobalBuildingAtlas LoD1 / CC BY-NC 4.0'
  else:attach(col,'人行道与支路',mesh)
 assert sum(len(c.objects)for c in children.values())==len(records)
 print('buildings',len(records),'masked trees',hidden,flush=True)
 return col

