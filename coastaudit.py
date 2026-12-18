"""Inspect every vertex on the seafront plaza including projecting roof slabs and wheel supports."""
import numpy as np,json
from pathlib import Path
a=np.load('world-source.npz')
i=list(a['labels']).index('海上嘉年华 · 摩天轮')
f=a['f'][slice(*a['starts'][i:i+2])]
mesh=a['v'][np.unique(f),:3]
clearance=-265.216-float(mesh[:,1].max())
print('coast geometry',len(mesh),'vertices, road clearance',round(clearance,3))
assert clearance>9.5
p=json.loads(Path('footprints.json').read_text('utf8'))
assert sum(n=='海上嘉年华' for n,q,h in p['city'])==4
from audit import inspect
q=inspect('footprints.json')
assert q['coast_road']==q['coast_walk']==q['colliding']==0
