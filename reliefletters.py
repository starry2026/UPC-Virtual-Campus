# Winding for the front face follows horizontal baseline x world up.
letters=json.loads(Path('inscriptions.json').read_text('utf8'))
def cutletter(key,center,direction,z,width,height=None,depth=.09,color='ffdc89',side='975222',back=True):
 dx,dy=direction;x,y=center
 data=letters[key]
 if height is None:height=width/data['ratio']
 def point(q,t):
  u=(q[0]-.5)*width
  return (x+dx*u+dy*t,y+dy*u-dx*t,z+height*q[1])
 for rings in data['pieces']:
  vertices=np.concatenate(rings).astype('float64')
  ix=ear.triangulate_float64(vertices,np.cumsum([len(q) for q in rings]).astype('uint32')).reshape(-1,3)
  f0=[point(q,0)for q in vertices]
  f1=[point(q,depth)for q in vertices]
  for a,b,c in ix:
   face([f1[a],f1[b],f1[c]],color,0,(dy,-dx,0))
   if back:face([f0[c],f0[b],f0[a]],side,0,(-dy,dx,0))
  for ring in rings:
   for p,q in zip(ring,ring[1:]+ring[:1]):
    face([point(p,0),point(p,depth),point(q,depth),point(q,0)],side,27)
def chars(t,p,d,z,size,color='edeae0',side='9e988a',depth=.061):
 for i,ch in enumerate(t):
  u=(i-(len(t)-1)/2)*size*1.14
  cutletter(ch,(p[0]+d[0]*u,p[1]+d[1]*u),d,z,size,size,depth,color,side,False)
