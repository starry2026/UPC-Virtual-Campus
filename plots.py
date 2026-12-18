from survey import *
import json
fp=json.load(open('footprints.json',encoding='utf8'))
p={t['name']:Polygon(pt(xy(e))).buffer(0) for e in d['geometry']['elements']for t in [e.get('tags',{})] if 'landuse'in t and 'name'in t}
print('named buildings in plots',sum(n in p for n,b,h in fp['city']))
print('outside',[(n,list(map(round,Polygon(b).centroid.coords[0])),round(Polygon(b).difference(p[n]).area))for n,b,h in fp['city']if n in p and Polygon(b).difference(p[n]).area>1])
print('river',[(n,list(map(round,Polygon(b).centroid.coords[0])))for n,b,h in fp['city']if Polygon(fp['water']).intersects(Polygon(b))])
print('overlap',[(a,c,round(Polygon(b).intersection(Polygon(d)).area))for i,(a,b,h) in enumerate(fp['city']) for c,d,t in fp['city'][:i] if Polygon(b).intersection(Polygon(d)).area>1])
