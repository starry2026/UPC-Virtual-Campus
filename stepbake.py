"""Build the shared PCM variation bank, room impulse responses and surface map."""
from pathlib import Path
import sys,gzip,json,io,zipfile,subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import cv2
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from imageio_ffmpeg import get_ffmpeg_exe
root=Path('data/steps');root.mkdir(exist_ok=True)
sr=24000
def save(name,a):
 with gzip.GzipFile(filename=str(root/(name+'.gz')),mode='wb',compresslevel=6,mtime=0)as f:f.write(a.tobytes())
def ground():
 w=np.load('data/world.npz');v=w['vertices'];tri=w['indices'].reshape(-1,3)
 q=v[tri[:,0]]
 # Three cells per metre, snapped to the same world axes as the walk collision field.
 grid=np.zeros((3600,4896),'u1')
 pt=v[tri,:3]
 active=(abs(q[:,5])>.72)&(q[:,2]<2.76)&(q[:,2]>-.41)&(q[:,0]<1030)&(q[:,0]>-672)&(q[:,1]>-412)&(q[:,1]<841)
 xy=np.rint((pt[:,:,:2]+np.array([640,390],'f4'))*3).astype('i4')
 for m,tag in [([4],1),([38,28,2,15,14,39],0),([36],2)]:
  mask=active&np.isin(q[:,9],m)
  if tag==1:mask&=(q[:,7]>q[:,6]*1.04)
  t=xy[mask]
  t=t[(np.ptp(t[:,:,0],1)+np.ptp(t[:,:,1],1))>1]
  for a in t:cv2.fillConvexPoly(grid,a,tag)
  print('terrain',tag,len(t))
 save('paths',grid)
 print('surface map',np.bincount(grid.ravel()))
def sample(data):
 r=subprocess.run([get_ffmpeg_exe(),'-nostdin','-hide_banner','-loglevel','error','-i','pipe:0','-ac','1','-ar',str(sr),'-f','f32le','pipe:1'],input=data,capture_output=True,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
 if r.returncode:raise RuntimeError(r.stderr[:200])
 s=np.frombuffer(r.stdout,'<f4').astype(float)
 s=sosfilt(butter(2,[58,9300],btype='bandpass',fs=sr,output='sos'),s)
 idx=np.flatnonzero(abs(s)>np.max(abs(s))*.021);start=max(int(idx[0])-.007*sr,0);end=min(len(s),int(idx[-1])+.032*sr,start+.525*sr)
 s=s[int(start):int(end)]
 ramp=np.clip(np.arange(len(s))/(sr*.004),0,1)*np.clip(np.arange(len(s))[::-1]/(sr*.027),0,1)
 s=s*ramp
 return s/max(.001,float(abs(s).max()))
def ir(rt,s,early):
 rng=np.random.default_rng(s)
 t=np.arange(int(rt*sr*.862))/sr
 k=rng.normal(size=len(t))*np.exp(-6.91*t/rt)*(1.-np.exp(-t/.028))
 k=sosfilt(butter(1,3330,btype='low',fs=sr,output='sos'),k)
 k=.258*k/np.linalg.norm(k);k[0]=1.
 for ms,gain in early:k[int(ms*.001*sr)]+=gain
 return k
def prepare(input):
 z=zipfile.ZipFile(input/'footsteps_0.zip')
 refs=['Campus footsteps','Footsteps on different surfaces, compiled by congusbongus','https://opengameart.org/content/footsteps-on-different-surfaces','CC BY 3.0 https://creativecommons.org/licenses/by/3.0/','Edits: converted to 24 kHz mono, trimmed, level matched, equalized, varied pitch and convolved with room reflections. Sources below.']
 files={}
 for k in ('boots','grass','tile','wood','metal','gravel','water'):
  prefix='footsteps/'+k+'/'
  files[k]=[z.read(n)for n in sorted(z.namelist()) if n.startswith(prefix)and n.endswith('.ogg')]
  refs+=[k,z.read(prefix+'license.txt').decode('utf8','ignore')]
 refs+=['4 dry snow steps by qubodup, CC0','https://opengameart.org/content/4-dry-snow-steps',(input/'qubodup-snow_steps_dry'/'info.txt').read_text('utf-8-sig',errors='ignore')]
 files['snow']=[n.read_bytes()for n in sorted((input/'qubodup-snow_steps_dry').glob('*.flac'))]
 (root/'sources.txt').write_text('\n'.join(refs),'utf8')
 with ThreadPoolExecutor(4)as pool:
  samples={k:list(pool.map(sample,f))for k,f in files.items()}
 corridor=ir(.488,37,[(13.8,.139),(24.7,-.088),(43,.072),(77.3,.047)])
 stairs=ir(.738,283,[(8.4,.091),(21.4,.153),(39.3,-.104),(61.7,.097)])
 small=ir(.233,418,[(7.3,.111),(17.8,-.068),(34.9,.047)])
 hall=ir(.864,118,[(23.7,.142),(48.4,.113),(72.1,-.067),(93.7,.106)])
 modes=[('paving','boots',None,1.),('grass','grass',None,.774),('wood','wood',small,.83),('gravel','gravel',None,.847),('tile','tile',corridor,.767),('room','boots',small,.709),('stair','boots',stairs,.891),('hall','tile',hall,.776),('metal','metal',small,.61),('wet','water',None,.823),('snow','snow',None,.726)]
 data=[];index={};offset=0
 for n,(name,src,amb,volume)in enumerate(modes):
  index[name]=[]
  for j,s in enumerate(samples[src]):
   # Blend a subdued rubber sole underneath sharper floor recordings.
   s=resample_poly(s,1000,int((.932+((j*739+n*225)%117)*.001)*1000))
   if src in ['tile','metal','grass','water','snow']:
    sole=samples['boots'][j%len(samples['boots'])]
    mix={'tile':.457,'grass':.208,'water':.357,'snow':.226,'metal':.36}[src]
    s=np.pad(s,(0,max(0,len(sole)-len(s))))*.81
    s[:len(sole)]+=mix*sole
   cutoff=3620 if name in ('stair','room','hall')else 6210 if name in ('paving','tile','metal') else 8110
   s=sosfilt(butter(2,cutoff,fs=sr,output='sos'),s)
   if amb is not None:s=fftconvolve(s,amb)
   # Match short-term energy before peak limiting.
   s*=volume*min(.817/max(.001,np.max(abs(s))),.087/max(.001,np.sqrt(np.mean(s[:int(.193*sr)]**2))))
   s=np.rint(np.tanh(s*1.21)*28200.).astype('<i2')
   index[name].append([offset,len(s)]);offset+=len(s);data.append(s)
 bank=np.concatenate(data)
 save('bank',bank)
 (root/'index.json').write_text(json.dumps(index),'utf8')
 print('variations',[(k,len(v))for k,v in index.items()],len(bank),bank.max(),bank.min())
if __name__=='__main__':prepare(Path(sys.argv[1]));ground()

