"""Optional 8K environment for a single Cycles still, with no changes to the .blend.
blender -b campus.blend --disable-autoexec --python-exit-code 1 -P render_frame.py -- 6 output.jpg
"""
from pathlib import Path
import sys,bpy
path=Path(__file__).resolve().parent/'data'/'orbit'
args=sys.argv[sys.argv.index('--')+1:]
frame=int(args[0]);output=Path(args[1]).resolve()
sc=bpy.context.scene
assert 1<=frame<=sc.frame_end==27
sc.frame_set(frame)
i=(frame-1)%9
name=str(i)+'.jpg'
source=path/name
assert source.exists(),source
img=bpy.data.images.load(str(source),check_existing=False)
found=0
for n in sc.world.node_tree.nodes:
 if n.type=='TEX_ENVIRONMENT' and 'storm' not in n.image.name:
  n.image=img;found+=1
assert found==9
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=97
sc.render.filepath=str(output)
print('Frame',frame,'single sky',name,tuple(img.size),sc.camera.name,flush=True)
bpy.ops.render.render(write_still=True)
