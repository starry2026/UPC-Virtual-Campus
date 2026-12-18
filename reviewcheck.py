import numpy as np,json
from shapely import *
from shapely.ops import unary_union
d=json.load(open('footprints.json',encoding='utf8'))
trees=np.load('world-source.npz')['tr']
site=Polygon(d['bounds']).buffer(-2)
for name,arr in [('road',[LineString(p).buffer(w/2-.1,cap_style=2) for p,w in d['lanes'] if w>5]),('path',[LineString(p).buffer(w/2-.1,cap_style=2) for p,w in d['lanes'] if w<=5]),('building',[Polygon(p).buffer(0)for p in d['buildings']]),('lot',[Polygon(p)for p in d['parking']])]:
 a=unary_union(arr).intersection(site)
 prepare(a)
 v=trees[contains_xy(a,*trees[:,:2].T)]
 print(name,len(v),v[:10,:2].round(1).tolist())
print('lanes',( [(np.round(p,1).tolist()[:4],w)for p,w in d['lanes']if any(168<x<265 and 10<y<85 for x,y in p)][:13]))
