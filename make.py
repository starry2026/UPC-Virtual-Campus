import bpy, numpy as np, sys, os, time
from mathutils import Vector
from math import *
from pathlib import Path
root=Path.cwd()
D=Path('render')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
render=sc.render
render.engine='CYCLES'
def gpu():
 c=bpy.context.preferences.addons['cycles'].preferences
 c.compute_device_type='CUDA';c.refresh_devices()
 for d in c.devices:d.use=(d.type=='CUDA')
 sc.cycles.device='GPU'
gpu()
render.resolution_x=1920;render.resolution_y=1080;render.resolution_percentage=100
render.use_motion_blur=False;render.motion_blur_shutter=0;render.fps=60;sc.frame_end=1
render.use_persistent_data=True
render.image_settings.file_format='JPEG';render.image_settings.quality=97
render.filepath='//render/campus'
cy=sc.cycles
cy.samples=32;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_quality='BALANCED';cy.denoising_prefilter='FAST';cy.denoising_use_gpu=False;cy.use_adaptive_sampling=False
cy.max_bounces=3;cy.transparent_max_bounces=12;cy.diffuse_bounces=2;cy.glossy_bounces=2;cy.use_light_tree=False
cy.use_animated_seed=False;cy.sample_clamp_direct=7;cy.sample_clamp_indirect=3;cy.filter_width=1.03
sc.view_settings.view_transform='Khronos PBR Neutral'
sc.view_settings.exposure=-.05
def obj(name,data,coll=None):
 o=bpy.data.objects.new(name,data)
 (coll or sc.collection).objects.link(o)
 return o
def node(nt):
 n=nodes.new('ShaderNode'+nt)
 return n
def wire(n,key,x):
 if isinstance(x,bpy.types.NodeSocket):links.new(x,n.inputs[key])
 else:n.inputs[key].default_value=x[:3] if isinstance(x,tuple) and n.inputs[key].type=='VECTOR' else x
def calc(op,x,y=0):
 n=node('Math');n.operation=op;wire(n,0,x);wire(n,1,y);return n.outputs[0]
def vec(op,x,y):
 n=node('VectorMath');n.operation=op;wire(n,0,x);wire(n,1,y);return n.outputs[0]
def combine(x,y,z):
 n=node('CombineXYZ')
 for i,v in enumerate((x,y,z)):wire(n,i,v)
 return n.outputs[0]
def separate(x):
 n=node('SeparateXYZ');wire(n,0,x);return n.outputs
def mix(a,b,k,mode='MIX'):
 n=node('MixRGB');n.blend_type=mode;wire(n,0,k);wire(n,1,a);wire(n,2,b);return n.outputs[0]
def mul(a,b):return vec('MULTIPLY',a,b)
def scale(a,b):return mul(a,(b,b,b))
def add(a,b):return calc('ADD',a,b)
def times(a,b):return calc('MULTIPLY',a,b)
def noise(p,s,d=3.):
 n=node('TexNoise');wire(n,'Vector',p);wire(n,'Scale',s);wire(n,'Detail',d);return n.outputs[0]
def mapped(x,a,b,c=0,d=1):
 n=node('MapRange')
 for j,t in enumerate([x,a,b,c,d]):wire(n,j,t)
 return n.outputs[0]
def tex(file,coord=None):
 n=node('TexImage');n.image=bpy.data.images.load(str(root/'data'/file),check_existing=True)
 if coord is not None:wire(n,0,coord)
 return n
def layout():
 seen={}
 def lay(n,d=0):
  if n in seen and d<=seen[n]:return
  seen[n]=d
  for inp in n.inputs:
   for l in inp.links:lay(l.from_node,d+1)
 for n in nodes:
  if n.type.startswith('OUTPUT'):lay(n)
 ys={}
 for n,d in seen.items():
  n.location=(460-288*d,ys.get(d,400))
  ys[d]=n.location.y-410
def init(m):
 global nodes,links
 m.use_nodes=True;nodes=m.node_tree.nodes;links=m.node_tree.links;nodes.clear()
w=bpy.data.worlds.new('Qingdao | moving sky');sc.world=w
init(w)
w.cycles.sampling_method='AUTOMATIC'
v=node('TexCoord').outputs['Generated']
x,y,z=separate(v)
az=calc('ARCTAN2',x,y)
u=times(calc('ABSOLUTE',add(times(calc('FRACT',add(.235,times(az,.15915494))),2),-1)),.965)
h=calc('ABSOLUTE',z)
v=calc('MINIMUM',.994,add(.564,times(h,.61)))
cloud=tex('77.jpg',combine(add(.016,u),v,0)).outputs[0]
c=mix((.69,.826,.95,1),cloud,mapped(h,0,.132))
b=node('Background');wire(b,0,c);wire(b,1,add(.886,times(.244,node('LightPath').outputs['Is Camera Ray'])));wire(node('OutputWorld'),0,b.outputs[0]);layout()
sun=obj('Sun • warm afternoon',bpy.data.lights.new('Sun','SUN'))
sun.data.energy=3.56;sun.data.color=(1,.888,.754);sun.data.angle=.034
sun.rotation_euler=Vector((.58,.76,-.86)).to_track_quat('-Z','Y').to_euler()
files={20:'hero.jpg',21:'109.jpg',22:'21.jpg',23:'gate.jpg',24:'tree.png',31:'west3.jpg',32:'lab.png',37:'signs.png'}
names={0:'Concrete',3:'Windows',4:'Lawn',8:'City',9:'Bay water',15:'Limestone',20:'Facade',21:'Sculpture',22:'Library',23:'School name',24:'Foliage',25:'Granite',26:'Glass',27:'Steel',28:'Paving',31:'Arts',32:'Laboratory',38:'Asphalt',39:'Rubber safety tiles'}
materials={}
def mat(m):
 if m in materials:return materials[m]
 material=bpy.data.materials.new(names.get(m,'Surface %02d'%m));materials[m]=material
 init(material);material.cycles.emission_sampling='NONE'
 pos=node('NewGeometry').outputs['Position']
 dist=node('CameraData').outputs['View Distance']
 vc=node('VertexColor');vc.layer_name='Paint'
 col=vc.outputs[0]
 alpha=None
 if m in files:
  im=tex(files[m]);col=im.outputs[0]
  if m==32:col=mix((.022,.064,.118,1),col,im.outputs[1])
  if m==24:alpha=calc('GREATER_THAN',im.outputs[1],.36)
 if m==39:
  col=mul(col,mapped(noise(pos,91,2.3),.22,.76,.7,1.18))
 if m==38:
  grain=noise(pos,61,2.7)
  col=mul(col,mapped(noise(pos,.39,4.),.21,.79,.72,1.07))
  col=mul(col,mapped(grain,.24,.76,.73,1.21))
 if m in [0,15,2,14,28,4,34,35,36]:
  s={4:2.,34:.6,35:.04,36:4.}.get(m,4.6)
  shade=noise(pos,s,2.3)
  col=mul(col,mapped(shade,.19,.81,.5 if m in [4,34,36] else .82,1.15))
 if m in [28,2]:
  x,y,z=separate(pos)
  a=calc('FRACT',times(add(x,y),1.21))
  b=calc('FRACT',times(z,1.06)) if m==15 else calc('FRACT',times(y,1.68))
  mask=calc('LESS_THAN',calc('MINIMUM',a,b),.014)
  if m==15:mask=times(mask,calc('GREATER_THAN',b,.0001))
  col=mul(col,add(1,times(times(mask,mapped(dist,23,98,1,0)),-.31)))
 if m==24:
  col=mul(col,vec('ADD',scale(node('ObjectInfo').outputs['Random'],.53),(.768,.736,.854)))
 if m in [4,24,36]:
  col=mul(col,(.983,.88,1.34))
  col=mix(col,(.09,.118,.064,1),.102)
 if m in [0,28,15]:
  grain=noise(pos,20,2)
  col=mul(col,mapped(grain,.19,.81,.923,1.084))
 if m==0:
  col=mul(col,mapped(noise(pos,.21,2),.23,.81,.889,1.088))
 if m==31:col=mul(col,(2.75,2.16,1.67))
 if m==23:
  r,g,bl=separate(col)
  ink=mapped(calc('SUBTRACT',r,g),-.065,-.016)
  col=mix(mul(col,(.46,.87,1.07)),vec('ADD',scale(col,1.6),(.32,.36,.39)),ink)
 if m==8:
  x,y,z=separate(pos)
  a=times(add(x,y),.59);b=times(z,.255)
  rand=node('TexWhiteNoise');wire(rand,0,combine(calc('FLOOR',a),calc('FLOOR',b),0))
  col=mul(col,mapped(rand.outputs[0],0,1,.48,1.23))
  mask=calc('LESS_THAN',calc('FRACT',b),.34)
  col=mix(col,(.6,.56,.51,1) if m==8 else (.019,.033,.049,1),times(mask,.76))
  col=mix(col,(.48,.54,.57,1),times(.24,calc('LESS_THAN',calc('FRACT',a),.035)))
 # Architectural finishes, measured in scene metres.
 wall=m in (0,15,14)
 baseNormal=node('NewGeometry').outputs['Normal']
 nx,ny,nz=separate(baseNormal)
 wx,wy,wz=separate(pos)
 u=add(times(wx,ny),times(wy,calc('MULTIPLY',nx,-1)))
 vertical=mapped(calc('ABSOLUTE',nz),.1,.75,1,0)
 if wall:
  grain0=noise(pos,45,2)
  micro=noise(pos,118,1.5)
  grit=add(times(.65,grain0),times(.35,micro))
  weather=noise(mul(pos,(1.,1.,.26)),.83,3.1)
  col=mul(col,mapped(weather,.21,.77,.878,1.054))
  col=mul(col,mapped(grit,.26,.77,.895,1.093))
  base=times(vertical,mapped(wz,.24,2.45,.78,1))
  col=mul(col,add(base,calc('SUBTRACT',1,vertical)))
  if m!=14:
   red0,green0,blue0=separate(vc.outputs[0])
   brick=times(vertical,mapped(calc('SUBTRACT',red0,green0),.184,.33))
   row=times(wz,12.5)
   bx=add(times(u,3.85),times(.5,calc('MODULO',calc('FLOOR',row),2)))
   def mortar(a,b,fx,fy):
    j=mapped(calc('FRACT',a),0,fx,1,0)
    k=mapped(calc('FRACT',b),0,fy,1,0)
    return calc('MAXIMUM',j,k)
   joint=times(times(vertical,mapped(dist,34,131,1,0)),mortar(times(u,.805),times(wz,1.26),.017,.019))
   joint=times(joint,calc('SUBTRACT',1,brick))
   brickJoint=times(times(brick,mapped(dist,8,38,1,0)),mortar(bx,row,.049,.132))
   col=mul(col,add(1,times(-.265,joint)))
   col=mix(col,(.49,.369,.25,1),times(brickJoint,.54))
   col=mul(col,mix((1,1,1,1),(.84,.86,.82,1),brick))
   grit=calc('SUBTRACT',grit,add(joint,brickJoint))
 if m==3:
  pane=times(u,.608);level=times(wz,.26)
  rnd=node('TexWhiteNoise');wire(rnd,0,combine(calc('FLOOR',pane),calc('FLOOR',level),0))
  variation=rnd.outputs[0]
  col=mul(col,mapped(variation,0,1,.14,.76))
  curtain=times(mapped(variation,.675,.90),mapped(calc('FRACT',level),.71,.73))
  col=mix(col,(.174,.166,.14,1),times(.61,curtain))
  warp=noise(mul(pos,(.47,.47,.31)),1.,2)
 if m==25:col=(.006,.011,.015,1)
 if m==26:alpha=.43;col=(.072,.42,.55,1)
 if m==9:
  detail=mul(pos,(.23,.85,.36))
  mov=node('Value');dr=mov.outputs[0].driver_add('default_value').driver;dr.expression='frame*0.0055'
  p=vec('ADD',detail,combine(mov.outputs[0],0,0))
  waves=noise(p,1.32,3.5)
  broad=noise(mul(pos,(.84,1.41,1)),.008,4)
  col=mix((.021,.152,.254,1),(.066,.379,.485,1),mapped(broad,.19,.88))
  col=mul(col,mapped(waves,.22,.78,.709,1.31))
  swells=noise(mul(pos,(.085,.49,1)),1.9,2)
  col=mul(col,mapped(swells,.22,.78,.79,1.22))
  col=mix(col,(.065,.243,.415,1),mapped(dist,1600,3800))
 strength={20:.87,21:.82,22:.95,23:.76,31:.74,32:.89,24:.48,9:.59,26:.66,3:.36}.get(m,.394)
 reflect={3:.154,1:.88,27:.067,25:.122,26:.19,9:.125,30:.24,29:.24}.get(m,0)
 mist=mapped(dist,62,3900,0,.45)
 if m==9:mist=mapped(dist,1600,22000,0,.84)
 if m==35:mist=add(.21,mist)
 p=node('BsdfPrincipled')
 wire(p,'Base Color',scale(col,.32 if m in files and m not in (24,32) else .76))
 wire(p,'Roughness',.72)
 if m==38:
  wire(p,'Roughness',.87)
  bump=node('Bump');wire(bump,'Distance',.008);wire(bump,'Height',grain);wire(bump,'Strength',.28);wire(p,'Normal',bump.outputs[0])
 wire(p,'Specular IOR Level',.24)
 if m==32:
  wire(p,'Emission Color',col);wire(p,'Emission Strength',.204);wire(p,'Roughness',.41)
 if wall or m==28:
  bump=node('Bump');wire(bump,'Strength',times(.36,mapped(dist,18,107,1,0)))
  wire(bump,'Distance',.013 if wall else .005)
  wire(bump,'Height',grit if wall else grain);wire(p,'Normal',bump.outputs[0])
  wire(p,'Roughness',mapped(weather,.18,.86,.54,.86) if wall else .78)
 if m==27:
  wire(p,'Metallic',.48);wire(p,'Roughness',mapped(noise(pos,5,2),.24,.86,.24,.46))
 if m==3:
  wire(p,'Specular IOR Level',.55);wire(p,'Roughness',mapped(variation,0,1,.117,.235))
  wire(p,'IOR',1.52)
  ripple=node('Bump');wire(ripple,'Distance',.014);wire(ripple,'Strength',.21)
  wire(ripple,'Height',warp);wire(p,'Normal',ripple.outputs[0])
 if m in (4,24,36):wire(p,'Specular IOR Level',.13)
 light=mul(col,(strength*.85,strength*.969,strength*1.22))
 light=mix(light,(.623,.756,.88,1),mist)
 if m in [0,2,28,4,14,15,3,25,27,20,21]:
  ao=node('AmbientOcclusion');ao.samples=1
  wire(ao,'Distance',2.2)
  light=mul(light,add(.61,times(.39,ao.outputs['AO'])))
 # Keep existing photographic insets legible while letting sunlight and bounce light shape the walls.
 wire(p,'Emission Color',light)
 boost=.65 if m in files and m not in (24,32) else .28 if m in (4,24,36,9,35) else .059
 wire(p,'Emission Strength',boost)
 # Aerial perspective attenuates reflections as well as the diffuse component.
 haze=mapped(dist,90,2400,0,.52)
 out=p.outputs[0]
 if reflect:
  gl=node('BsdfAnisotropic')
  wire(gl,'Roughness',.12 if m==3 else .23 if m==27 else .084 if m!=9 else .045)
  if m==3:wire(gl,'Normal',ripple.outputs[0])
  if m==9:
   bump=node('Bump');wire(bump,'Strength',.86);wire(bump,'Distance',.17);wire(bump,'Height',waves)
   wire(gl,'Normal',bump.outputs[0])
  t=node('MixShader');wire(t,0,reflect);wire(t,1,out);wire(t,2,gl.outputs[0]);out=t.outputs[0]
 if m not in (9,24):
  veil=node('Emission');wire(veil,0,(.52,.655,.793,1));wire(veil,1,.88)
  aerial=node('MixShader');wire(aerial,0,times(haze,node('LightPath').outputs['Is Camera Ray']));wire(aerial,1,out);wire(aerial,2,veil.outputs[0]);out=aerial.outputs[0]
 if alpha is not None:
  t=node('MixShader');wire(t,0,alpha);wire(t,1,node('BsdfTransparent').outputs[0]);wire(t,2,out);out=t.outputs[0]
 wire(node('OutputMaterial'),0,out);layout()
 return material
def mesh(name,v,f):
 ids,ind=np.unique(f.reshape(-1),return_inverse=True)
 a=v[ids];me=bpy.data.meshes.new(name)
 me.vertices.add(len(a));me.vertices.foreach_set('co',np.ascontiguousarray(a[:,:3]).ravel())
 me.loops.add(len(ind));me.loops.foreach_set('vertex_index',ind.astype('i4'))
 me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,len(ind),3,dtype='i4'))
 me.update(calc_edges=True)
 codes,slots=np.unique(v[f[:,0],9],return_inverse=True)
 for k in codes:me.materials.append(mat(int(k)))
 me.polygons.foreach_set('material_index',slots.astype('i4'))
 colors=np.ones((len(a),4),'f4');colors[:,:3]=np.clip(a[:,6:9],0,1)**2.23
 me.color_attributes.new(name='Paint',type='FLOAT_COLOR',domain='POINT').data.foreach_set('color',colors.ravel())
 if any(k in files for k in codes):
  coords=a[ind,6:8].copy();coords[:,1]=1.-coords[:,1]
  me.uv_layers.new(name='UV').data.foreach_set('uv',coords.ravel())
 me.update()
 return me
geo=np.load('world-source.npz');v=geo['v'];f=geo['f'];start=geo['starts']
for i,label in enumerate(geo['labels'][:-1]):
 fs=f[start[i]:start[i+1]]
 if not len(fs):continue
 if label=='moving traffic':
  for code in [11,13]:
   car=obj('Vehicles '+str(code),mesh('cars',v,fs[v[fs[:,0],9]==code]))
   car.driver_add('location',0).driver.expression=f'(frame-1)*{(12-code)*.128}'
 else:
  ob=obj(str(label),mesh(str(label),v,fs))
  if label=='Tangdao Bay':ob.visible_shadow=False
trees=bpy.data.collections.new('Planted avenues');sc.collection.children.link(trees)
leaf=mesh('Canopy',geo['leaves'],geo['tips'])
for x,y,z,h,_,__,___,r in geo['tr']:
 if abs(x)<8 and -170<y<-77:h*=.87
 if x<-1255 or x>1280:continue
 o=obj('Tree',leaf,trees);o.location=(x,y,z);o.scale=(h*(1.04+.14*sin(8*r)),h*(1.08+.12*cos(7*r)),h);o.rotation_euler.z=r
for i in range(57):
 x,y,z,h=([33.85+1.6*sin(i*3.5),-145.56+6*(1 if i%2 else -1)+.38*cos(i*2.2),.02,1.6+.36*sin(i)] if i<31 else [42.7+.61*cos(i*4.5),-163+(i-31)*.35,-.2,2.53+.53*sin(i*1.2)])
 o=obj('Privet',leaf,trees);o.location=(x,y,z);o.scale=(h*1.26,h*1.3,h);o.rotation_euler.z=i*.9
cam=obj('Camera',bpy.data.cameras.new('Lens'))
sc.camera=cam
cam.data.clip_end=38000;cam.data.clip_start=.21
cam.data.sensor_width=36

sc.name='唐岛湾校区 · 室外漫游'
sc['地理数据']='© OpenStreetMap contributors · ODbL · https://www.openstreetmap.org/copyright'
sc['说明']='南门为校轴起点。楼高与地形为估算。按小键盘 0 切换相机，选择相机后 Ctrl + 小键盘 0。'
shots=[('校园总览',163,-949,1250,0,-46,30),('体育场馆',-278,804,121,186,-32,36),('图书馆东馆',140,209,124,85,-24,32),('讲堂群与北门',235,765,121,168,-27,34),('学生生活区',-59,392,123,245,-29,36),('滨海中轴',-44,203,89,164,-13,35),('工科楼群',-495,-275,137,34,-24,37),('研究生公寓',151,-119,96,54,-23,36),('东馆与唐岛湾',385,486,188,179,-27,37),('南门',-12,-227,6,9,3,34),('中心广场',-29,133,31,6,0,33),('全校鸟瞰',187,266,1530,0,-89.99,32.4),('公寓庭院',-274,104,25,90,-9,33),('沿海全景',148,1020,538,180,-28,37),('西侧河岸与海上嘉年华',-314,97,116,237,-8,35),('北侧天际线',-10,151,146,0,-9,34),('东侧城市界面',36,325,166,125,-15,37),('校内街景',-230,333,3.4,180,-2,36),('北门',301,696,9,201,-7,32),('西北门入口',-175,759,11,222,-9,32),('体育馆东侧',-119,728,201,209,-51,29),('荟萃苑',-291,134,11,22,-8,31),('西北门分岔',-159,802,135,209,-49,29),('东门',490,-155,6.42,281,-7,32),('黄山路',510,-200,119,329,-46,31),('荟萃苑楼梯',-273.6,144.2,6.96,0,-1,33),('地球仪广场',160,311,9.2,356,-5,30),('能源报国',212,299,8.43,330,-5,31),('蕴',-212,-156,5,347,-2,29),('景观石',186,172,8.1,323,-6,32),('北门题字',285,671,3,181,-4,29),('西北门题字',-207,746,4.2,211,-7,29),('北门校训',285,640,3.8,180,-7,32),('子元广场旗杆',-18,234,9.7,22,4,32),('研楼缓坡',421,6,10,248,-15,32),('研楼东侧健身路径',409,-1,5,240,-12,30),('唐岛湾餐厅',163,5,6.8,43,0,32),('唐岛湾餐厅西入口',168,29,5.3,63,2,30),('时光隧道',161,213,6.38,180,1,30),('北油路停车位',-312,502,10,1,-17,31),('研一研二楼间距',370,-4,113,0,-89.9,35)]
shots.extend([('研二楼便利店',274,19.1,3.36,63,-5,37),('唐岛湾餐厅楼梯',273.1,11.3,7.2,334,-9,33),('东南角平台',272,42,16,214,-44,36),('研一楼器械',398,1.1,6,234,-16,34),('工科楼健身区',-314,53,10,223,-19,36),('田径场健身区',-161,522,9,316,-19,36),('玉兰苑健身区',-245,410,9,328,-17,36),('五人制足球场健身区',64,559,5,11,-9,33)])
shots.extend([('图书馆东馆入口拱廊',267,204,7.6,90,5,35),('图书馆东馆内院',316,204,5.6,90,6,39),('东馆退台与报告厅',223,247,92,97,-24,34),('东馆西南全景',286,109,37,39,-11,33)])
shots.append(('华东路与子元广场南缘',0,86,115,0,-56,42))
shots.extend([('逸夫楼 · 东立面',16,-115,30,273,-12,39),('逸夫楼 · 会议区',-12,-60,6.5,274,1,40),('工科楼B座南侧',-307,-156,6.5,350,5,38),('工科楼A至D座',-344,-233,102,0,-32,44),('工科楼 · 芳华路连廊',-360,-150,4,1,10,41),('工科楼E座北侧',221,-26,42,180,0,41)])
shots.extend([('唐岛湾餐厅 · 东南角',279,10,10,314,-4,40),('二层平台',261.37,29.35,7.18,270,0,43),('二层就餐区',226,34,7.2,15,0,44),('民族餐厅',211,33.15,7.2,270,0,42)])
shots.extend([('唐岛湾餐厅 · 西南街景',165,11,6,46,4,41),('玉兰苑 · 南门',-190,401,6,0,0,44),('后勤服务大厅',-180,165,6,180,-4,42),('创造太阳 · 花坛',0,-36,6,0,0,40),('餐厅南侧人行道',219,14,130,0,-89.8,41)])
shots.extend([('18、19号公寓西侧', -267, 105, 17, 90, -2, 39), ('18、19号公寓院落', -251, 154, 45, 121, -25, 39), ('10、11号公寓', -360, 550, 52, 180, -23, 39), ('学生公寓东侧', -94, 253, 112, 270, -31, 39), ('研究生公寓', 391, 155, 124, 180, -38, 39), ('过街长廊', -340, 467, 3, 90, 9, 40)])
shots.extend([('研三北侧配色',380,181,48,180,-11,40),('研二楼南侧',347,-3,13,0,1,42),('研一楼北侧',350,6,13,180,1,42)])
shots.extend([('图书馆总馆 · 塔楼与广场', 70, 247, 81, 335, -18, 38), ('图书馆总馆 · 南门', -58, 276, 6, 0, 10, 38), ('图书馆总馆 · 弧形柱廊', 12, 348, 7, 332, 6, 38), ('南教楼 · 西门', 10, 78, 6, 90, 7, 38), ('南教楼 · 西南转角', 24, 31, 6, 44, 13, 38), ('南教楼 · 内院', 96, 79, 57, 0, -86, 38)])
import json
for label,ex,ey,px,py,z,yaw,angle in json.loads(Path('data/doorviews.json').read_text('utf8')):
 shots.append(('入口 · '+label,px,py,z,yaw,angle,38))
for label,px,py,z,yaw,angle in json.loads(Path('data/avenueviews.json').read_text('utf8')):
 shots.append(('道路 · '+label,px,py,z,yaw,angle,38))
for title,px,py,pz,yaw,angle in json.loads(Path('data/finishviews.json').read_text('utf8')):
 shots.append(('实景材质 · '+title,px,py,pz,yaw,angle,38))
# Preserve IDs of all previously published camera views.
shots=[s for s in shots if not s[0].endswith('侧门')]+[s for s in shots if s[0].endswith('侧门')]
cameras=[]
for i,(name,x,y,z,a,p,half) in enumerate(shots):
 c=cam if i==0 else obj('Lens',cam.data.copy())
 c.name='%02d  '%(i+1)+name
 c.location=(x,y,z);c.rotation_euler=(radians(90+p),0,-radians(a));c.data.lens=18/tan(radians(half));c.data.display_size=4
 cameras.append(c)
cn={'Sculpture':'创造太阳','library north':'图书馆总馆与行政中心','south teaching':'南教楼','Yifu':'逸夫实验楼','Laboratory sign':'深层油气全国重点实验室 · 屋顶字与实验楼','Humanities courtyard':'文理楼 · 庭院','Arts and Sciences west entrance':'文理楼 · 西入口与台阶','Engineering tower':'工科楼E座 · 塔楼','Gate plaza':'南门广场','Monument':'南门校名墙','Gatehouses':'南门门房','Wing trusses':'南门双翼钢架','Tangdao Bay':'唐岛湾海面','Central promenade':'中轴与地面'}
colls=[]
for idx,title in enumerate(['相机 · 校园与各楼入口','南门与光华大道','教学科研与图书馆','公寓与餐厅','运动场馆','公共服务与附房','校园道路与景观','海岸与远景','周边城区','校训与公共艺术','东门与门前设施']):
 k=bpy.data.collections.new(f'{idx:02d}  '+title);sc.collection.children.link(k);colls.append(k)
trees.name='11  林木 · 共享网格'
for ob in list(sc.collection.objects):
 n=ob.name;ob.name=cn.get(n,n)
 if ob.type=='CAMERA':j=0
 elif n.startswith(('地球仪广场','求索园 · 能源','工科楼A座南','求索园东南','北门广场 ·','室外健身区','国旗广场')):j=9
 elif n.startswith('东门'):j=10
 elif ob.type!='MESH':continue
 elif n.startswith(('校外','岔河','海上嘉年华')):j=8
 elif n in ['skyline','Qingdao hills','Island and light','Distant architecture','Coastal park','Tangdao Bay','Timber quay and mooring','coastal promenade']:j=7
 elif n in ['Gate plaza','Monument','Gatehouses','Wing trusses','Sculpture','gate and'] or n.startswith(('Guanghua','Ziyuan')):j=1
 elif any(t in n for t in ['公寓','餐厅','荟萃苑','留培楼']):j=3
 elif any(t in n for t in ['体育','田径','游泳','训练','攀岩','运动场']):j=4
 elif n in cn and n!='Central promenade' or any(t in n for t in ['实验楼','讲堂','工科楼','图书馆','南教楼','南堂']):j=2
 elif n.startswith(('北门','西北门')) or n[:2].isdigit() or n in ['东门','北门广场与校训石']:j=5
 else:j=6
 colls[j].objects.link(ob);sc.collection.objects.unlink(ob)
sc.camera=cameras[78]
for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   space=area.spaces.active
   space.clip_end=42000;space.clip_start=.21
   space.overlay.show_overlays=False;space.shading.type='SOLID';space.shading.color_type='VERTEX'
   space.region_3d.view_location=(110,246,1);space.region_3d.view_distance=1270
   space.region_3d.view_perspective='CAMERA';space.region_3d.view_camera_zoom=8
sys.path.insert(0,str(Path.cwd()))
import orbitalworld
orbitalworld.setup(sc)

bpy.context.preferences.filepaths.save_version=0
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=str(root/'TangdaoFlight.blend'),compress=True)
if 'preview' in sys.argv:
 cy.samples=12
 for i,c in enumerate(cameras):
  render.resolution_percentage=100 if i>=34 else 66
  sc.camera=c;render.filepath=str(root/f'bl{i}.jpg')
  bpy.ops.render.render(write_still=True)



