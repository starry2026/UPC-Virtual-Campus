"""Load the separable neighbourhood without invalidating campus mesh indices."""
from pathlib import Path
import gzip,json
import numpy as np

def load_world(path):
 path=Path(path)
 with np.load(path) as old:a={key:old[key]for key in old.files}
 addon=path.parent/'district'/'district.npz'
 if not addon.is_file():return a
 with np.load(addon)as z:
  base=len(a['vertices'])
  extra=z['batches'].copy();extra[:,0]+=a['indices'].size
  # The last draw is the original transparent surface, always drawn last.
  a['batches']=np.concatenate((a['batches'][:-1],extra,a['batches'][-1:]))
  a['vertices']=np.concatenate((a['vertices'],z['vertices']))
  a['indices']=np.concatenate((a['indices'],z['indices']+base))
  a['trees']=a['trees'][z['keep']]
 return a

def shadow_coordinates(data):
 data=Path(data)
 with gzip.open(data/'pbr'/'shadeuv.gz','rb')as stream:uv=stream.read()
 if (data/'district'/'district.npz').is_file():
  n=json.loads((data/'district'/'geometry.json').read_text('utf8'))['stats']['verts']
  uv+=bytes((4,0,4,0))*n
 return uv

def district_obstacles(data,im):
 from PIL import ImageDraw
 src=Path(data)/'district'/'neighborhood.json'
 if not src.is_file():return
 points=json.loads(src.read_text('utf8'))['buildings']
 draw=ImageDraw.Draw(im)
 for b in points:
  draw.polygon([(round((x+610)*8),round((y+390)*8)) for x,y in b['outline']],fill=255)
 furniture=src.parent/'ground.json'
 if furniture.exists():
  for shape in json.loads(furniture.read_text('utf8')):
   draw.polygon([(round((x+610)*8),round((y+390)*8))for x,y in shape],fill=255)

def roof_limits(data):
 from PIL import Image,ImageDraw
 im=Image.open(data/'roofs.png')
 src=data/'district'/'neighborhood.json'
 if src.exists():
  from relief import terrain
  from math import ceil
  draw=ImageDraw.Draw(im)
  for b in json.loads(src.read_text('utf8'))['buildings']:
   xy=b['outline']
   z=max(terrain(x,y)for x,y in xy)+b['h']+2.92
   poly=[(round(x+1250),round(y+750))for x,y in xy]
   draw.polygon(poly,fill=ceil(z))
   draw.line([*poly,poly[0]],fill=ceil(z),width=3)
 return np.asarray(im)

