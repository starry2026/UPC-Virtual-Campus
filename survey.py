import json, numpy as np, math
from PIL import Image,ImageDraw,ImageFont
from collections import Counter
d=json.load(open('school.json',encoding='utf8'))
def coords(item):return np.array([[a['lon'],a['lat']]for a in item['geometry']])
peri=d['boundary']['elements'][0]
p0=coords(peri).mean(axis=0)
def xy(item):return (coords(item)-p0)*[111320*math.cos(math.radians(p0[1])),110990]
poly=xy(peri)
def inside(pt):
 x,y=pt
 a,b=poly[:-1].T;c,e=poly[1:].T
 return np.sum(((b>y)!=(e>y))&(x<(c-a)*(y-b)/(e-b+1e-14)+a))%2==1
B=[];L=[]
for e in d['geometry']['elements']:
 t=e.get('tags',{})
 q=xy(e)
 m=(q.min(0)+q.max(0))/2
 if not inside(m):continue
 if 'building'in t:
  B.append((t,q,m))

 else:L.append((t,q,m))
cap={t['name']:m for t,q,m in B if 'name'in t}
o=np.mean([m for t,q,m in B if t.get('name')=='门卫室' and m[1]<-400],axis=0)
a=math.atan2(.599,.8)
R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])
def pt(z):return (z-o)@R-[0,190]

from shapely.geometry import Polygon,LineString,Point,box as rect
from shapely import make_valid
def polyfix(q):return Polygon(pt(q)).buffer(0)
site=polyfix(poly)
blocks=[(t.get('name',''),polyfix(q),t) for t,q,m in B]
ways=[(t,pt(q)) for t,q,m in L if 'highway' in t]
if __name__=='__main__':
 for i,(name,b,t) in enumerate(blocks):
  print(i,name,*[round(k) for k in b.bounds],round(b.area))
 for i,(t,q,m) in enumerate(L):
  if t.get('leisure')=='pitch' or (pt(m)[0]>190 and pt(m)[1]>80 and not 'highway'in t and np.ptp(q,axis=0).max()>98):print(i,t.get('sport'),t.get('name'),pt(q).min(0).round(),pt(q).max(0).round(),str(list(t))[:50])
