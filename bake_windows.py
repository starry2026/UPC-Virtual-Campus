"""Index groups of coplanar glass triangles in the shipped world, independent of cameras."""
import numpy as np
a=np.load('data/world.npz')
v=a['vertices'];f=a['indices']
f=f[np.isin(v[f[:,0],9],[3,26]) & (abs(v[f[:,0],5])<.065)]
q=v[f,:3]
n=v[f[:,0],3:5].copy()
n/=np.maximum(.001,np.linalg.norm(n,axis=1)[:,None])
n[np.where(abs(n[:,0])>.707,n[:,0],n[:,1])<0]*=-1
xyz=q.mean(1)
area=np.linalg.norm(np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]),axis=1)*.5
k=np.sum(xyz[:,:2]*n,axis=1)
idx,key=np.unique(np.round(np.c_[n*30,k*1.75,xyz/9]).astype('i4'),return_inverse=True,axis=0)
key=key.ravel()
size=np.bincount(key,area)
c=np.stack([np.bincount(key,r*area)/np.maximum(size,.001) for r in np.c_[xyz,n].T],1)
keep=(size>.44)&(np.max(abs(c[:,:2]),axis=1)<1270)
c=c[keep];c[:,3:]/=np.linalg.norm(c[:,3:],axis=1)[:,None]
np.save('data/windowpanels.npy',np.c_[c,np.minimum(size[keep],87)].astype('f4'))
print(len(c),'panels')

