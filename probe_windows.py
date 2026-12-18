"""Build 3-band environment probes and local glazing coordinates from geometry."""
import numpy as np,json
from pathlib import Path
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
root=Path('data/orbit')
def probe(i):
 if i==0:return np.zeros((9,3),'f4')
 im=Image.open(root/(str(i)+'.jpg')); im.draft('RGB',(512,256));im=im.resize((512,256))
 lum=(np.array(im)/255.)**2.2
 yy,xx=np.mgrid[0:256,0:512]
 el=(.5-(yy+.5)/256)*np.pi;az=((xx+.5)/512-.5)*2*np.pi
 x=np.cos(el)*np.sin(az);y=np.cos(el)*np.cos(az);z=np.sin(el)
 # Three.js LightProbeGenerator / SphericalHarmonics3 basis (Y00 ... Y22)
 sh=[.282095+0*x,.488603*y,.488603*z,.488603*x,1.092548*x*y,1.092548*y*z,.315392*(3*z*z-1),1.092548*x*z,.546274*(x*x-y*y)]
 wt=np.cos(el);coeffs=np.einsum('ihw,hwc->ic',np.stack(sh)*wt,lum)*4*np.pi/wt.sum()
 return coeffs.astype('f4')
def build_probes():
 with ThreadPoolExecutor(4) as pool:np.save(root/'probe.npy',np.stack(list(pool.map(probe,range(len(json.loads((root/'sets.json').read_text('utf8'))))))))
if __name__=='__main__':
 build_probes()
 a=np.load('data/world.npz')
 v=a['vertices'];f=a['indices']
 tri=f[(v[f[:,0],9]==3)&(abs(v[f[:,0],5])<.1)]
 ids,counts=np.unique(tri[:,0],return_counts=True)
 ids=ids[counts==2]; vi=ids[:,None]+np.arange(4)
 q=v[vi,:3]
 u=np.array([v[ids,4],-v[ids,3]]).T
 xs=np.sum(q[:,:,:2]*u[:,None,:],axis=-1);ys=q[:,:,2]
 dx=np.ptp(xs,axis=1);dy=np.ptp(ys,axis=1)
 ok=(dx>.48)&(dy>.74)&(dx<15)&(dy<20)&(np.min(v[vi,9],axis=1)==3)&(np.max(v[vi,9],axis=1)==3)&(q.mean(1)[:,2]>1.05)
 vi=vi[ok];c=q[ok].mean(1)
 def local(t):return np.rint(255*(t[ok]-np.min(t[ok],1)[:,None])/np.ptp(t[ok],1)[:,None])
 values=np.zeros((len(vi),4,4),'u1')
 values[:,:,0]=local(xs);values[:,:,1]=local(ys)
 values[:,:,2]=np.floor(255*np.mod(np.sin(c@[18.145,9.821,2.91])*521.384,1))[:,None]
 values[:,:,3]=(np.clip(np.round(dx[ok]/2.76),1,12)+16*np.clip(np.round(dy[ok]/3.42),1,9))[:,None]
 np.savez_compressed(root/'glazing.npz',first=vi[:,0].astype('u4'),values=values)
 print('glazing faces',len(vi),'probe',np.load(root/'probe.npy')[:,0,:].round(3))
 
 
