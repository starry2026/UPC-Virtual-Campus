"""Blender 5.3 build. Run in the engine directory, using the existing two campus files."""
from pathlib import Path
from math import sin,cos,pi
from mathutils import Vector
import bpy,sys,os,math,json,gzip,csv
import numpy as np
from functools import lru_cache
sys.path.insert(0,str(Path.cwd()))
root=Path.cwd()/'data'/'inside'
data=json.loads((root/'manifest.json').read_text('utf8'))
total_floors=sum(len(b['levels'])for b in data['buildings'])
raw=np.frombuffer(gzip.open(root/'geometry.gz').read(),'<f4').reshape(-1,12)
rects=np.frombuffer(gzip.open(root/'faceUV.gz').read(),'<u2').reshape(-1,6,4)
tw,th,_,digest=json.loads((root/'irradiance.json').read_text('utf8'))
import hashlib
assert hashlib.sha256(raw.tobytes()).hexdigest()==digest
kinds=['木作与墙面 · 烘焙光照','室内构件','窗玻璃','铭牌与门牌','室内灯具','入口 · 石材和漆面','入口 · 拉丝金属']
indoor_name='02  楼内漫游 · 按帧切换楼层'
facade_name='13  入口细部 · 127 处'
stack_name='14  楼内分层 · 按需启用'
def create_material(label,idx,titles,light):
 m=bpy.data.materials.new('楼内 / '+label)
 if not m.use_nodes:m.use_nodes=True
 tree=m.node_tree;tree.nodes.clear();connect=tree.links.new
 def new(k,x,y):
  node=tree.nodes.new('ShaderNode'+k);node.location=x,y;return node
 vc=new('VertexColor',-722,348);vc.layer_name='饰面'
 rgb=vc.outputs['Color']
 out=new('OutputMaterial',550,148)
 if idx==2:
  clear=new('BsdfTransparent',-222,232)
  clear.inputs['Color'].default_value=(.852,.946,.975,1)
  mix=new('MixShader',302,150);mix.inputs[0].default_value=.096
  base=new('BsdfPrincipled',-46,-6);base.inputs['Roughness'].default_value=.11;connect(rgb,base.inputs['Base Color'])
  connect(clear.outputs[0],mix.inputs[1]);connect(base.outputs[0],mix.inputs[2])
  connect(mix.outputs[0],out.inputs[0]);m.diffuse_color=(.42,.72,.78,.179);return m
 if idx in(3,4):
  e=new('Emission',0,242);connect(rgb,e.inputs[0]);e.inputs[1].default_value=1.094 if idx==3 else 2.61
  if idx==4:connect(e.outputs[0],out.inputs[0]);return m
  clear=new('BsdfTransparent',4,0)
  tex=new('TexImage',-463,-14);tex.image=titles;tex.interpolation='Linear'
  mix=new('MixShader',289,133);connect(tex.outputs[0],mix.inputs[0]);connect(clear.outputs[0],mix.inputs[1]);connect(e.outputs[0],mix.inputs[2])
  connect(mix.outputs[0],out.inputs[0]);m.diffuse_color=(.88,.91,.87,1);return m
 base=new('BsdfPrincipled',26,45)
 base.inputs['Roughness'].default_value=.623 if idx!=6 else .238
 base.inputs['Metallic'].default_value=.67 if idx==6 else .036
 connect(rgb,base.inputs['Base Color'])
 pos=new('NewGeometry',-712,-229);noise=new('TexNoise',-489,-305)
 connect(pos.outputs['Position'],noise.inputs['Vector'])
 noise.inputs['Scale'].default_value=94.7;noise.inputs['Detail'].default_value=2.4
 bump=new('Bump',-216,-326);bump.inputs['Distance'].default_value=.004;bump.inputs['Strength'].default_value=.116
 connect(noise.outputs['Fac'],bump.inputs['Height']);connect(bump.outputs[0],base.inputs['Normal'])
 if idx in (0,1):
  e=new('Emission',71,364);connect(rgb,e.inputs[0]);e.inputs[1].default_value=.713
  if idx==0:
   tex=new('TexImage',-753,688);tex.image=light;tex.interpolation='Linear'
   dot=new('VectorMath',-472,616);dot.operation='DOT_PRODUCT';dot.inputs[1].default_value=(.413,.666,.477)
   connect(tex.outputs[0],dot.inputs[0]);op=new('Math',-210,640);op.operation='ADD';op.inputs[1].default_value=.135
   connect(dot.outputs['Value'],op.inputs[0]);connect(op.outputs[0],e.inputs[1])
  a=new('MixShader',341,245);a.inputs[0].default_value=.752
  connect(base.outputs[0],a.inputs[1]);connect(e.outputs[0],a.inputs[2]);connect(a.outputs[0],out.inputs[0])
 else:connect(base.outputs[0],out.inputs[0])
 return m

# Keep one mesh per construction kit. The same mesh is shared by every storey.
def card(n,coord,tri):
 if n==7:
  col,row=data['atlas'];x=coord%col;y=coord//col
  return [((x+u)/col,1.-(y+1.-v)/row)for u,v in tri]
 if n==12:
  return [((coord+u)/10/data['atlas'][0],1.-(1.-v)/data['atlas'][1])for u,v in tri]
def mesh(name,rows,materials,outer=False):
 vertices=[];polys=[];tags=[];paint=[];uv=[]
 def emit(pts,faces,tint,types,maps):
  start=len(vertices)
  vertices.extend(pts);paint.extend([tint]*len(pts))
  for j,face in enumerate(faces):
   polys.append(tuple(start+i for i in face));tags.append(types[j])
   uv.extend(maps[j] if maps else [(0,0)]*len(face))
 for row,source,serial in rows:
  x,y,z,w,d,h,r,t,co,mat,word,cyl=map(float,row)
  mid=int(mat);tc=int(co);tag=int(word)
  tint=tuple(((tc>>i&255)/255.)**2.19 for i in (16,8,0))+(1.,)
  c,s,ct,st=cos(r),sin(r),cos(t),sin(t)
  def pos(u,v,l):
   a=v*ct-l*st
   return (x+u*c-a*s,y+u*s+a*c,z+v*st+l*ct)
  if mid in (7,12,13):
   if mid==7:digits=[tag];typ=7
   elif serial:
    number=serial*100+tag if mid==12 else serial
    digits=list(map(int,str(number)));typ=12
   else:continue
   for m,index in enumerate(digits):
    tri=((0,0),(1,0),(1,1),(0,1))
    pts=[pos(((m+u)/len(digits)-.5)*w,-.004,(v-.5)*h)for u,v in tri]
    emit(pts,[(0,1,2,3)],tint,[3],[card(typ,index,tri)])
   continue
  m=2 if mid==14 else 4 if mid==6 else (6 if mid in (15,2) else 5) if outer else 1
  if cyl:
   n=10;pts=[pos(.5*w*cos(2*pi*j/n),.5*d*sin(2*pi*j/n),h*u)for u in (-.5,.5)for j in range(n)]
   faces=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(j,(j+1)%n,n+(j+1)%n,n+j)for j in range(n)]
   emit(pts,faces,tint,[m]*len(faces),None);continue
  corners=[(j%2,(j//2)%2,j//4)for j in range(8)]
  pts=[pos((u-.5)*w,(v-.5)*d,(a-.5)*h)for u,v,a in corners]
  faces=[];maps=[];mt=[]
  for ax in range(3):
   u=(ax+1)%3;v=(ax+2)%3
   for sign in (0,1):
    tri=((0,0),(1,0),(1,1),(0,1))
    if sign==0:tri=tri[::-1]
    indices=[(sign<<ax)+(i<<u)+(j<<v)for i,j in tri];faces.append(indices)
    if not outer and rects[source][ax*2+sign,2]>0:
     X,Y,dx,dy=map(float,rects[source][ax*2+sign])
     maps.append([((X+.5+i*dx)/tw,1-(Y+.5+j*dy)/th)for i,j in tri]);mt.append({1:7,4:8,3:9,8:9,9:10,17:11}.get(mid,0))
    else:maps.append([(0,0)]*4);mt.append(m)
  emit(pts,faces,tint,mt,maps)
 if not vertices:return
 g=bpy.data.meshes.new(name)
 g.from_pydata(vertices,[],polys);g.update()
 for m in materials:g.materials.append(m)
 g.polygons.foreach_set('material_index',np.asarray(tags,'i4'))
 colors=g.color_attributes.new(name='饰面',type='FLOAT_COLOR',domain='POINT')
 colors.data.foreach_set('color',np.asarray(paint,'f4').ravel())
 layer=g.uv_layers.new(name='灯光与标牌')
 layer.data.foreach_set('uv',np.asarray(uv,'f4').ravel())
 return g
def group(name,parent=None):
 c=bpy.data.collections.new(name)
 if parent:parent.children.link(c)
 return c
def attach(parent,name,g,where=(0,0,0),r=0):
 obj=bpy.data.objects.new(name,g);parent.objects.link(obj);obj.location=where;obj.rotation_euler[2]=r;return obj
def instance(parent,name,g,where=(0,0,0),r=0):
 obj=attach(parent,name,None,where,r)
 obj.instance_type='COLLECTION';obj.instance_collection=g;obj.empty_display_size=.331
 return obj
def rows(ki):
 k=data['kits'][ki];i=k['at']
 return ((raw[t],t,0)for t in range(i,i+k['n']))
def environment(scene):
 world=bpy.data.worlds.new('室内 · 天窗与日光')
 scene.world=world
 if not world.use_nodes:world.use_nodes=True
 n=world.node_tree;n.nodes.clear()
 tex=n.nodes.new('ShaderNodeTexEnvironment');tex.image=bpy.data.images['天幕 · 0.jpg'];tex.location=(-340,0)
 bg=n.nodes.new('ShaderNodeBackground');bg.inputs['Strength'].default_value=.59
 exit=n.nodes.new('ShaderNodeOutputWorld');exit.location=(244,0)
 n.links.new(tex.outputs[0],bg.inputs[0]);n.links.new(bg.outputs[0],exit.inputs[0])
 scene.render.engine='CYCLES';scene.cycles.samples=40;scene.cycles.use_denoising=True
 scene.cycles.max_bounces=4;scene.cycles.transparent_max_bounces=12
 scene.render.resolution_x=1920;scene.render.resolution_y=1080;scene.render.resolution_percentage=100
 scene.render.image_settings.file_format='PNG'
 scene.view_settings.view_transform='AgX'
 scene.view_settings.look='AgX - Medium High Contrast'
 scene.view_settings.exposure=.012
 scene.unit_settings.system='METRIC'
def build(source,output,indexfile):
 bpy.ops.wm.open_mainfile(filepath=str(source),load_ui=True,use_scripts=False)
 exterior=bpy.context.scene
 # Evaluate both camera-driven weather objects before comparing saved geometry.
 for f in (10,19,1):exterior.frame_set(f)
 old={obj.name:(tuple(obj.location),len(obj.data.vertices)if obj.type=='MESH'else obj.type)for obj in exterior.objects}
 base_count=len(old);assert base_count==7202
 assert exterior.frame_end==27 and len(bpy.data.scenes)==1
 labels,irr=[bpy.data.images.load(str(root/name))for name in ('titles.png','irradiance.png')]
 for k,tex in enumerate((labels,irr)):
  tex.colorspace_settings.name='Non-Color';tex.name=['楼层门牌 · 字库','室内光场 · 窗光灯光与遮挡'][k];tex.pack()
 materials=[create_material(n,i,labels,irr)for i,n in enumerate(kinds)]
 from blend_finish import coatings,windows
 coatings(materials)
 inside=bpy.data.scenes.new(indoor_name);environment(inside)
 cameras=group('室内相机',inside.collection)
 body=bpy.data.cameras.new('室内 · 16 mm');body.lens=16.54;body.clip_start=.038
 cam=attach(cameras,'楼层视角 · 随帧切换',body)
 inside.camera=cam
 ext=group(facade_name,exterior.collection)
 for e in data['doors']:
  g=mesh('门厅 '+e['title'],rows(e['kit']),materials,True)
  x,y,z,r=e['world'];o=attach(ext,str(e['id']+1).zfill(3)+' '+e['title'],g,(x,y,z),r)
  o['对应楼栋']=data['buildings'][e['b']]['name']
 print('entrances',len(ext.objects),flush=True)
 mounted=group('15  立面 · 阳台、空调与排水构件',exterior.collection)
 rig=np.frombuffer(gzip.open(root/'facades.gz').read(),'<f4').reshape(-1,5)
 shared={}
 for ki,x,y,z,t in rig:
  ki=int(ki);name=data['kits'][ki]['name']
  if ki not in shared:shared[ki]=mesh(name,rows(ki),materials,True)
  attach(mounted,name,shared[ki],(x,y,z),float(t))
 print('fitted',len(mounted.objects),flush=True)
 windows(exterior,data,materials,mesh,rows,group,attach)
 from district_blender import create,title as district_name
 hood=create(exterior,materials,group,attach)
 if 'streets' in data:
  g=mesh('街区 · 交通与商业',rows(data['streets']),materials,True)
  attach(hood,'北门沿街商铺、公交站与石油大学站 D 口',g)
 street_cams=group('20  街区视角',exterior.collection)
 for i,view in enumerate(data.get('districtViews',[])):
  X,Y,Z,A,E=view['fly'];body=bpy.data.cameras.new(view['name'])
  body.lens=18.2;body.clip_start=.063;body.clip_end=9200
  unit=attach(street_cams,f'{i+1:02d} · '+view['name'],body,(X,Y,Z))
  unit.rotation_euler=(pi*.5+math.radians(E),0,-math.radians(A));unit['导览']=view['caption']
 note=bpy.data.texts.new('01 · 街区数据与许可.txt')
 note.write((root.parent/'district'/'credits.txt').read_text('utf8'))
 stack=group(stack_name,exterior.collection)
 stack.hide_render=True;stack.hide_viewport=True
 layers=group(f'逐层预览 · 1 至 {total_floors} 帧',inside.collection)
 @lru_cache(None)
 def kit(index):
  title=data['kits'][index]['name']
  return mesh('模组 '+data['labels'].get(title,title)+' '+str(index),rows(index),materials)
 @lru_cache(None)
 def floorplan(index):
  p=data['plans'][index]
  c=group('布局 '+str(index).zfill(3))
  for ki,x,y,z,r,num in p['pieces']:
   g=kit(ki);title=data['kits'][ki]['name']
   if g:
    o=attach(c,('房间 '+str(num).zfill(2)+'  'if num else '')+data['labels'].get(title,title),g,(x,y,z),r)
    metrics=data['kits'][ki].get('metrics',{})
    if 'bunks' in metrics:
     o['床位']=metrics['bunks'];o['书桌']=metrics['desks'];o['独卫']=bool(metrics.get('bath'))
    if num and str(num)in p.get('titles',{}):o['房间用途']=p['titles'][str(num)]
  return c
 frame=0;ref=[];lookup={}
 def labelrows(p,f):
  for ki,x,y,z,r,num in p['pieces']:
   if num:continue
   for q,idx,_ in rows(ki):
    if int(q[9])not in (12,13):continue
    u,v=q[:2];p0=q.copy();p0[0]=x+cos(r)*u-sin(r)*v;p0[1]=y+sin(r)*u+cos(r)*v;p0[2]+=z;p0[6]+=r
    yield p0,idx,f
 for idx,bi in enumerate(data['order']):
  b=data['buildings'][bi]
  order=str(idx+1).zfill(2)+'  '+b['name'];alllevels=group('层叠 '+order,stack)
  start=frame+1
  for j,pid in enumerate(b['levels']):
   p=data['plans'][pid];frame+=1;floor=j+1+b.get('offset',0)
   floorLabel=b['floorNames'][j] if 'floorNames' in b else str(floor)+'F'
   name=str(frame).zfill(3)+'  '+b['name']+' · '+floorLabel
   deck=group('楼层 '+name);deck.children.link(floorplan(pid))
   signs=mesh('楼层与房号 '+name,labelrows(p,floor),materials)
   if signs:attach(deck,'楼层与房号 '+name,signs)
   x,y,z,t=b['base'];unit=instance(alllevels,'实位 '+name,deck,(x,y,z+j*b['h']),t)
   chooser=instance(layers,'查看 '+name,deck);chooser['帧号']=frame;chooser['楼层']=floorLabel;chooser['楼名']=b['name']
   for prop in ('hide_render','hide_viewport'):
    fcu=chooser.driver_add(prop);fcu.driver.type='SCRIPTED';fcu.driver.expression='frame != '+str(frame)
   # Choose a furnished room on each floor. Service areas and sports halls use the primary landing.
   first=next((r for r in p['rooms'] if r[4]==b['kind']),p['rooms'][0]if p['rooms'] else None)
   dz=0.
   chosen=next((r for r in data.get('highlights',[]) if r['b']==bi and r['f']==j and r['n']),None)
   if chosen:first=p['rooms'][chosen['n']-1]
   if first and p.get('open'):
    cx,cy,yaw,pitch=p['areas'][first[0]-1][4:8];a=-yaw
    for l0,d0,r0,t0,h0 in p.get('risers',[]):
     if l0<=cx<=r0 and d0<=cy<=t0:dz=h0;break
    if p.get('rotSteps'):
     px,py,c0,s0,levels=p['rotSteps']
     du=(cx-px)*c0+(cy-py)*s0;dv=(cy-py)*c0-(cx-px)*s0
     dz=next((h for l,d,r,t,h in levels if l<=du<=r and d<=dv<=t),dz)
    for ex,ey,c0,s0,L0,D0,steps in p.get('sectors',{}).values():
     du=(cx-ex)*c0+(cy-ey)*s0;dv=(cy-ey)*c0-(cx-ex)*s0
     if abs(du)<=L0 and abs(dv)<=D0:
      dz=next((h for l,r,h in steps if l<=du<=r),0.);break
   elif first:
    _,cx,cy,s,which,_=first;cy+=s*.534;a=0 if s>0 else pi;pitch=-.073
   else:
    x,y,yaw=data['doors'][b['doors'][0]]['inside'];cx,cy=x,y;a=-yaw;pitch=-.089
    if b['kind'] in ('pool','gym'):cx=-p['L']/2+1.79;cy=-p['D']/2+1.94;a=-1.122;pitch=-.036
   cam.location=(cx,cy,1.637+dz);cam.rotation_euler=(pi*.5+pitch,0,a)
   cam.keyframe_insert(data_path='location',frame=frame)
   cam.keyframe_insert(data_path='rotation_euler',frame=frame)
   ref.append([frame,b['name'],floorLabel,len(p['rooms']),sum(q[4]=='dorm'for q in p['rooms']),sum(data['kits'][q[-1]]['metrics'].get('bunks',0)for q in p['rooms'] if q[4]=='dorm'),p.get('titles',{}).get(str(first[0]),'')if first else ''])
  lookup[bi]=(start,frame)
  inside.timeline_markers.new(b['name'],frame=start)
  if idx%16==0:print('built',order,frame,flush=True)
 assert frame==total_floors
 with indexfile.open('w',newline='',encoding='utf-8-sig') as f:
  out=csv.writer(f);out.writerow(['Blender 帧号','楼宇','对应层号','房间或分区数','寝室数','模型床位数','默认视角']);out.writerows(ref)
 inside.frame_start=1;inside.frame_end=frame;inside.frame_set(1)
 inside['说明']='切换到楼内场景，逐帧选择楼层。每栋楼首层有时间轴标记。'
 exterior['室内模型']=f'右上角切换到 02 楼内漫游，时间轴 1 至 {total_floors} 帧。14 号集合按模型中心分层排列，默认禁用。19 号集合为新增街区。'
 note=bpy.data.texts.new('00 · 楼内漫游说明.txt')
 note.write('楼内漫游    /    唐岛湾校区\n\n右上角场景切到“02  楼内漫游”，第 1 帧是 1 号公寓的双人间示意。按小键盘 0 切相机。各楼逐层排列，帧号见下。\n选择楼层实例，在对象菜单中可将实例转为真实物体。编辑以前请先另存副本。\n室外视图保留原始 27 帧天气和相机。14 号集合默认关闭，包含在楼栋中心叠放的楼层，外壳尚未剖切。\n门窗转场和碰撞在桌面程序与离线 Three.js 中实现。公共空间与公寓为推定布局，房号不对应实际住宿信息。19 号集合是街区，20 号集合是街景相机。\n\n')
 for i in data['order']:
  start,end=lookup[i];note.write(f'{start:03d} – {end:03d}    '+data['buildings'][i]['name']+'\n')
 from blend_night import install
 install(exterior)
 exterior.frame_set(1);bpy.context.view_layer.update()
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.file.pack_all()
 bpy.ops.wm.save_as_mainfile(filepath=str(output),compress=True)
 bpy.ops.wm.open_mainfile(filepath=str(output),load_ui=False,use_scripts=False)
 main=next(sc for sc in bpy.data.scenes if sc.name!=indoor_name)
 sc=bpy.data.scenes[indoor_name]
 assert len([o for o in main.objects if o.type=='CAMERA'])==189+len(data.get('districtViews',[]))
 assert main.frame_end==33 and sc.frame_end==total_floors
 assert sum(len(c.objects)for c in bpy.data.collections[district_name].children)==318
 for name,val in old.items():
  o=main.objects.get(name)
  assert o and val==(tuple(o.location),len(o.data.vertices)if o.type=='MESH'else o.type),name
 assert len(bpy.data.collections[facade_name].objects)==127
 assert len(bpy.data.collections[stack_name].children)==78
 assert all(i.packed_file for i in bpy.data.images if i.source=='FILE')
 bpy.context.window.scene=sc
 for n in (1,3,34,126,191,216,300,total_floors-1,total_floors):
  sc.frame_set(n);bpy.context.view_layer.update()
  visible=[int(i['帧号'])for i in sc.objects if i.type=='EMPTY'and not i.hide_render]
  assert visible==[n],(n,visible[:5])
 print('BLEND OK',output,base_count,len(main.objects),len(sc.objects),len(sc.timeline_markers),flush=True)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:] if '--'in sys.argv else []
 if len(args)==2:
  final=Path(args[1]);build(Path(args[0]),final,final.with_name('Blender楼层索引.csv'))
 else:raise ValueError('blender -b --factory-startup -P blend_inside.py -- original.blend output.blend')
