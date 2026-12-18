"""Bake warm pools of spill light from actual luminaire meshes onto the ground."""
import numpy as np
from pathlib import Path
import json
a=np.load('data/world.npz');v=a['vertices']
u=v[(v[:,9]==27)&(v[:,2]>2.67)&(v[:,2]<12.7)]
power=np.zeros((1024,1024),'f4')
def scatter(x,y,rad,level):
 x=(x+640.)*1024/1280;y=(y+320.)*1024/1160
 if not (0<=x<1024 and 0<=y<1024):return
 j,i=int(y),int(x);h=int(rad*2.2)+1
 window=np.s_[max(0,j-h):j+h+1,max(0,i-h):i+h+1]
 yy,xx=np.mgrid[max(0,j-h):min(1024,j+h+1),max(0,i-h):min(1024,i+h+1)]
 d2=(((xx+.5-x)*1.25)**2+((yy+.5-y)*1.133)**2)/(rad*rad)
 power[window]+=level*np.exp(-d2)/(1+.55*d2)
for color,radius,level in [('ebe9de',8.7,.88),('f8f0d1',9.4,.96),('eceadc',11.6,.54),('fff1c7',2.83,.21)]:
 t=u[np.all(abs(u[:,6:9]-np.frombuffer(bytes.fromhex(color),'u1')/255)<.001,axis=1)]
 print(color,len(t)//24)
 if len(t)%24==0:
  for x,y,z in t[:,:3].reshape(-1,24,3).mean(1):scatter(x,y,radius,level)
for i,name,(x,y),(u,v1) in json.load(open('annex_plan.json',encoding='utf8')):
 scatter(x+u*3.3,y+v1*3.3,3.97,.66)
np.save('data/orbit/pools.npy',np.minimum(255,power*237).astype('u1'))
