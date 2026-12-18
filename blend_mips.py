"""Compile Cycles preview mipmaps. Full-size skies remain in data/orbit for native and WebGL."""
from pathlib import Path
import sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
d=Path('data/orbit')
target=d/'blender';target.mkdir(exist_ok=True)
width=int(sys.argv[1]) if len(sys.argv)>1 else 4096
def bake(i):
 f=str(i)+'.jpg'
 with Image.open(d/f)as im:
  im.resize((width,width//2),Image.Resampling.LANCZOS).save(target/f,quality=97,subsampling=0)
with ThreadPoolExecutor(4)as pool:list(pool.map(bake,range(1,9)))
print(width,'x',width//2,flush=True)
