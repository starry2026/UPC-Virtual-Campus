"""Audit the current installed drains and louvres against real world-space glass."""
import json,gzip,sys
from pathlib import Path
from math import sin,cos
from collections import Counter
import numpy as np
def audit():
 data=json.loads(Path('data/inside/manifest.json').read_text('utf8'))
 p=np.load('data/world.npz')
 v=p['vertices']
 first=np.load('data/orbit/glazing.npz')['first'].astype('i8')
 panes=v[first[:,None]+np.arange(4),:3];centre=panes.mean(1)
 meta=data['kits'];rows=np.frombuffer(gzip.open('data/inside/geometry.gz').read(),'<f4').reshape(-1,12)
 mount=np.frombuffer(gzip.open('data/inside/facades.gz').read(),'<f4').reshape(-1,5)
 issues=[];totals=Counter()
 for idx,(k,x,y,z,t) in enumerate(mount):
  m=meta[int(k)];title=m['name'];r=rows[m['at']:m['at']+m['n']]
  if '雨水斗' in title:
   kind='downpipes';u=.076;a=r[0,1]-.076;b=r[0,1]+.076;lo=.16;hi=r[0,2]+r[0,5]*.5
  elif '通风百叶' in title:
   kind='vents';u=.36;a=-.228;b=.027;lo=-.028;hi=.475
  else:continue
  totals[kind]+=1
  # The side planes and both ends of the actual pipe/louvre form a prism.
  dx=centre[:,0]-x;dy=centre[:,1]-y;cs=cos(t);sn=sin(t)
  loc=np.flatnonzero((abs(dx*cs+dy*sn)<5.)&(abs(dy*cs-dx*sn)<3.))
  q=panes[loc]-np.array([x,y,z]);X,Y,Z=q.transpose(2,0,1)
  U=X*cs+Y*sn;V=Y*cs-X*sn
  overlap=(U.min(1)<u)&(U.max(1)>-u)&(V.min(1)<b)&(V.max(1)>a)&(Z.min(1)<hi)&(Z.max(1)>lo)
  if overlap.any():issues.append([idx,kind,int(loc[np.argmax(overlap)])])
 print('audit',len(panes),'panes',dict(totals),'overlap',len(issues),issues[:3])
 return dict(glass=len(panes),totals=totals,issues=issues)
if __name__=='__main__':
 report=audit()
 if len(sys.argv)>1:Path(sys.argv[1],'fittings.json').write_text(json.dumps(report),'utf8')
 assert not report['issues']
