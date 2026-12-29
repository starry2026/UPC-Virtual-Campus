"""Pack the generated campus, including its complete static geometry, for offline Three.js."""
from pathlib import Path
import numpy as np,sys,json,gzip
from concurrent.futures import ThreadPoolExecutor
from orbits import pane_data
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
from district_runtime import load_world
a=load_world('data/world.npz')
v=a['vertices'];f=a['indices']
def emit(pair):
 name,arr=pair
 buf=memoryview(np.ascontiguousarray(arr)).cast('B')
 compressed=gzip.compress(buf,compresslevel=4)
 (out/(name+'.gz')).write_bytes(compressed)
 print(name,len(buf),len(compressed),flush=True)
def delta(ar):
 return np.diff(ar,axis=0,prepend=np.zeros_like(ar[:1]))
# Keep float precision for spans with near-coplanar lettering and paving.
pos=v[:,:3].copy()
packed={
 'pos':delta(pos.view('u4')).T,
 'nor':np.clip(np.rint(v[:,3:6]*127),-127,127).astype('i1'),
 'col':np.rint(np.clip(v[:,6:9],0,1)*65535).astype('u2'),
 'mat':np.rint(v[:,9]).astype('u1'),
 'pane':pane_data(len(v)),
 'indices':delta(f.reshape(-1).view('u4')),
 'trees':a['trees'].astype('f4'),
 'leaf':a['leaf'].astype('f4'),
 'branches':a['branches'].astype('u2'),
 'pools':np.load('data/orbit/pools.npy')}
with ThreadPoolExecutor(max_workers=7)as pool:list(pool.map(emit,packed.items()))
(out/'batches.json').write_text(json.dumps(a['batches'].round(4).tolist()))

