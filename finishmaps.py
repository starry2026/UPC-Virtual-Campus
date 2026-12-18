"""Pack CC0 reflectance maps and indexed architectural lighting for GL and WebGL."""
from pathlib import Path
import numpy as np
import json,sys,gzip,hashlib
from PIL import Image
from indoor import ROOT
NAMES=['oak_veneer_02','cotton_jersey','terrazzo_tiles','painted_plaster_wall','metal_plate_02','rough_linen','granite_tile_03','white_oak_veneer']
def finishes(root):
 # Tileable data texture. Luminance detail / micro-roughness / tangent normal XY.
 # The constant surface tint stays editable on individual instances.
 sources=[]
 with gzip.GzipFile(filename=str(ROOT/'finish.gz'),mode='wb',compresslevel=5,mtime=0) as f:
  for title in NAMES:
   info=json.loads((root/(title+'.json')).read_bytes())
   row=dict(id=title,source='https://polyhaven.com/a/'+title,license='CC0',channels={})
   def read(channel,fmt):
    filename=root/(title+'_'+channel+'.jpg')
    source=info[channel]['1k']['jpg']
    assert hashlib.md5(filename.read_bytes()).hexdigest()==source['md5']
    row['channels'][channel]=source
    return np.asarray(Image.open(filename).convert(fmt))[:1024,:1024][::-1]
   g=read('Diffuse','L').astype('f4')
   nr=read('nor_gl','RGB')
   r=read('Rough','L')
   row['mean']=[round(float(a.mean())/255,5)for a in [g,r]]
   packed=np.empty((1024,1024,4),'u1')
   packed[:,:,0]=np.clip((g-g.mean())*2.55+128.,0,255).astype('u1')&252
   packed[:,:,1]=r&248;packed[:,:,2:]=nr[:,:,:2]&252
   f.write(packed.tobytes());sources.append(row)
 (ROOT/'finish.json').write_text(json.dumps(sources,indent=2),'utf8')
 refs=ROOT.parent/'pbr'/'sources.txt'
 prev=refs.read_text('utf-8-sig').split('Indoor finishes')[0].rstrip()
 refs.write_text(prev+'\n\nIndoor finishes (CC0) https://polyhaven.com/license\n'+'\n'.join(r['source']for r in sources)+'\n','utf8')
 print('material layers',len(sources),(ROOT/'finish.gz').stat().st_size)
def emitters():
 data=json.loads((ROOT/'manifest.json').read_text('utf8'))
 boxes=np.frombuffer(gzip.open(ROOT/'geometry.gz').read(),'<f4').reshape(-1,12)
 poses=np.zeros((len(boxes),2,4),'f4')
 poses[:,0,:3]=boxes[:,:3];poses[:,0,3]=boxes[:,6]
 # Each unique kit has one list of area fixtures and window apertures.
 lights=[];count=0
 for kit in data['kits']:
  a=kit['at'];b=a+kit['n'];raw=boxes[a:b]
  offset=2*len(boxes)+len(lights)
  lamps=[];windows=[]
  for x,y,z,w,d,h,angle,_,c,typ,*rest in raw:
   if typ==6 and (w>.46 and d>.111 and h<.11 or d>.38 and w<.17 and 1<z<1.64 or w>1. and d>.038 and z>2.25):
    lamps.append([[x,y,z-.023,w*.5],[d*.5,float(z<1.76),np.sin(angle),np.cos(angle)]])
   if typ==14 and w>.93 and h>1.17 and abs(angle)<.02:
    windows.append([[x,y,z,w*.5],[h*.5,0.,0.,1.]])
  for pair in lamps+windows:lights.extend(pair)
  poses[a:b,1,:]=[offset,len(lamps),len(windows),2. if kit['name'].startswith('升降厅')else float(kit['name'].startswith('入口'))]
  count+=int(len(lamps)+len(windows)>0)
 table=np.concatenate([poses.reshape(-1,4),np.array(lights,'f4')])
 table=np.pad(table,((0,-len(table)%1024),(0,0)))
 with gzip.GzipFile(filename=str(ROOT/'fixtures.gz'),mode='wb',compresslevel=6,mtime=0)as f:f.write(table.tobytes())
 print('fixtures',len(lights)//2,'kits with lighting',count)
if __name__=='__main__':
 emitters()
 if len(sys.argv)>1:finishes(Path(sys.argv[1]))

def web_finishes(cache):
 if (cache/'paintHD.gz').exists()and(cache/'bumpHD.gz').exists()and(cache/'paintHD.gz').stat().st_mtime>(ROOT.parent/'orbit/courts.npy').stat().st_mtime:return
 from livegraphics import readset
 from concurrent.futures import ThreadPoolExecutor
 data=ROOT.parent
 mat=json.loads((data/'pbr/assets.json').read_text())
 with ThreadPoolExecutor(6) as pool:sources=list(pool.map(readset,[(entry['id'],1024)for entry in mat]))
 spill=np.load(data/'orbit/courts.npy')
 stone=np.zeros((1024,1024,4),'u1')
 stone[:682]=np.array(Image.open(data/'109.jpg').convert('RGBA'))
 stone[682:]=stone[681]
 for i,name in enumerate(('paintHD','bumpHD')):
  with gzip.GzipFile(filename=str(cache/(name+'.gz')),mode='wb',compresslevel=3,mtime=0) as f:
   for entry in sources:f.write(entry[i].tobytes())
   if not i:
    f.write(spill.tobytes())
    f.write(stone.tobytes())

