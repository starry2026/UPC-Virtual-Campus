"""Bake ambient visibility and overhang exposure at metre scale on the original mesh.
Desktop and Three.js consume the very same per-vertex 1/8-texel coordinates.
"""
from pathlib import Path
import gzip,json,sys,time,os,hashlib
import numpy as np
import moderngl as gl
BASE=Path(__file__).parent/'data';ROOT=BASE/'inside'
WIDTH=8192
def select(v,f):
 tri=v[f[:,0]]
 # Prioritise occupied campus facades. Adjacent scenery receives a coarser sample.
 a=tri[:,:3]
 x,y,z=a.T
 campus=(x>-522)&(x<584)&(y>-242)&(y<764)
 visit=(x>860)&(x<995)&(y>-55)&(y<321)
 i=(f[:,1]==f[:,0]+1)&(f[:,2]==f[:,0]+2)&(f[:,0]<len(v)-3)
 mates=np.zeros(len(v),bool)
 mates[f[(f[:,1]==f[:,0]+2)&(f[:,2]==f[:,0]+3),0]]=True
 i&=mates[f[:,0]]
 wall=(abs(tri[:,5])<.54)
 i&=np.isin(tri[:,9],[0,3,14,15,20,21,22,27])
 i&=(campus | visit)&(z>-.61)&(wall|((z>1.6)&(z<69.)))
 verts=f[i,0];q=v[verts[:,None]+np.arange(4)]
 a,b,c,d=q[:,:,:3].transpose(1,0,2)
 n=q[:,0,3:6];typ=q[:,0,9]
 length=lambda r:np.linalg.norm(r,axis=1)
 w=(length(b-a)+length(d-c))*.5
 h=(length(d-a)+length(c-b))*.5
 rect=length((a+c)-(b+d))<.034
 upright=abs(n[:,2])<.54
 # Downward faces are especially important under balcony slabs and canopies.
 keep=rect & (w>.067)&(h>.067)&(w*h>.114)&(w<210.)&(h<108.)
 keep&=(np.min(q[:,:,9],1)==np.max(q[:,:,9],1))&(length(n)>.95)
 k=keep & (upright|((w*h<384)&(n[:,2]<-.8))|((w*h<44)&(n[:,2]>.8)))
 print('quad totals',len(verts),int(k.sum()),int(sum(w[k]*h[k])),flush=True)
 verts=verts[k].astype('i4')
 atlas=np.concatenate([a[k],b[k]-a[k],d[k]-a[k],n[k]],axis=1).astype('f4')
 density=np.where(upright[k],1.,.63)
 density*=np.where(typ[k]==3,.75,1.)
 density*=np.where(w[k]*h[k]>790.,.669,1.)
 density*=np.where(visit[i][k],.61,1.)
 return verts,atlas,np.stack([w[k]*density,h[k]*density],1)

def allocate(verts,faces,dims,vc):
 # Two pixels minimum on thin reveals. Each island uses centre-of-texel UVs.
 for scale in np.arange(7.85,1.49,-.125):
  sz=np.maximum(2,np.ceil(dims*scale).astype('i4')+1)
  if np.sum(sz[:,0]*sz[:,1])<WIDTH*7830:break
 # Orient long side horizontally. Reorder axes for the raster work groups only.
 swap=sz[:,1]>sz[:,0]
 diff=faces[swap,3:6].copy()
 faces[swap,3:6]=faces[swap,6:9]
 faces[swap,6:9]=diff
 sz[swap]=sz[swap,::-1]
 order=np.lexsort((-sz[:,0],-sz[:,1]))
 pos=np.zeros_like(sz);x=0;y=1;top=0
 for i in order:
  w,h=map(int,sz[i])
  if x+w>WIDTH:x=0;y+=top;top=0
  pos[i]=x,y
  top=max(h,top);x+=w
 height=(y+top+31)//32*32
 print('atlas',WIDTH,height,round(scale,3),'texels / m',int(np.sum(sz[:,0]*sz[:,1])),flush=True)
 assert height<=8192
 coords=np.full((vc,2),4,'<u2')
 origin=pos*8+4;end=origin+(sz-1)*8
 coords[verts]=origin;coords[verts+2]=end
 a1,a2=np.where(swap,3,1)+verts,np.where(swap,1,3)+verts
 coords[a1,0]=end[:,0];coords[a1,1]=origin[:,1]
 coords[a2,0]=origin[:,0];coords[a2,1]=end[:,1]
 return coords,pos,sz,height,float(scale)
def occluders(v,f):
 g=v[f[:,0]]
 mask=(g[:,0]>-619)&(g[:,0]<1088)&(g[:,1]>-319)&(g[:,1]<805)&(g[:,2]<97)
 mask&=~np.isin(g[:,9],[9,21,24,26,34,35,36,37])
 t=v[f[mask],:3].copy()
 area=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)
 t=t[(area>.003)&(area<130000.)]
 # Include installed AC condensers, balcony furnishings and canopy trim.
 manifest=json.loads((ROOT/'manifest.json').read_text('utf8'))
 static=np.frombuffer(gzip.open(ROOT/'geometry.gz').read(),'<f4').reshape(-1,12)
 rig=np.frombuffer(gzip.open(ROOT/'facades.gz').read(),'<f4').reshape(-1,5)
 rig=np.concatenate([rig,np.array([[e['kit'],*e['world']]for e in manifest['doors']],'f4')])
 bits=np.array([[x,y,z] for x in (-.5,.5) for y in (-.5,.5) for z in (-.5,.5)],'f4')
 ix=np.array([[0,1,2],[1,3,2],[4,6,5],[6,7,5],[0,4,1],[1,4,5],[2,3,6],[3,7,6],[0,2,4],[2,6,4],[1,5,3],[3,5,7]])
 extra=[]
 for i in np.unique(rig[:,0]):
  k=manifest['kits'][int(i)];boxes=static[k['at']:k['at']+k['n']]
  boxes=boxes[(np.prod(np.sort(boxes[:,3:6])[:,1:3],axis=1)>.084)&(~np.isin(boxes[:,9],[6,7,12,13,14]))&(boxes[:,10]<2048)]
  if not len(boxes):continue
  x,y,z,r=rig[rig[:,0]==i,1:].T
  c,s=np.cos(r)[:,None,None],np.sin(r)[:,None,None]
  pts=boxes[:,None,3:6]*bits[None]
  A,B,J=pts.transpose(2,0,1)
  r1,t1=boxes[:,6:8].T
  c1,s1,c2,s2=[a[:,None] for a in (np.cos(r1),np.sin(r1),np.cos(t1),np.sin(t1))]
  localx=A*c1-(B*c2-J*s2)*s1+boxes[:,None,0]
  localy=A*s1+(B*c2-J*s2)*c1+boxes[:,None,1]
  localz=(J*c2+B*s2)+boxes[:,None,2]
  pts=np.stack([x[:,None,None]+c*localx-s*localy,y[:,None,None]+s*localx+c*localy,z[:,None,None]+localz],axis=-1)
  extra.append(pts[:,:,ix,:].reshape(-1,3,3))
 t=np.concatenate([t]+extra)
 print('occlusion mesh',len(t),'triangles',flush=True)
 return t
def pack_bvh(tri,limit=5):
 # Median splits along the widest centroid axis. Vectorised, threaded traversal
 # on the GPU skips a whole subtree on a missed AABB.
 lo=tri.min(axis=1)-.0014;hi=tri.max(axis=1)+.0014
 ctr=(lo+hi)*.5
 count=len(tri)
 height=max(0,int(np.ceil(np.log2(count/limit))))
 size=1<<height
 items=np.arange(size*limit,dtype='i4')
 items[count:]=count-1
 idx=np.array([0],'i4')
 nodes=np.empty((size*2-1,8),'f4')
 for level in range(height+1):
  ids=items.reshape(1<<level,-1)
  h=height-level
  nodes[idx,:3]=lo[ids].min(axis=1);nodes[idx,4:7]=hi[ids].max(axis=1)
  nodes[idx,3]=-1;nodes[idx,7]=idx+(2<<h)-1
  if not h:nodes[idx,3]=np.arange(size)*limit;break
  span=nodes[idx,4:7]-nodes[idx,:3]
  axis=np.argmax(span,axis=1)
  center=ctr[ids,axis[:,None]]
  p=np.argpartition(center,ids.shape[1]//2,axis=1)
  items=np.take_along_axis(ids,p,axis=1).ravel()
  idx=(idx[:,None]+np.array([1,1<<h],'i4')).ravel()
 packed=np.zeros((len(items),3,4),'f4')
 packed[:,:,:3]=tri[items]
 packed[:,1:,:3]-=packed[:,0:1,:3]
 return nodes,packed

def bake(out,samples=96,chunk=132,resume=True):
 t=time.perf_counter()
 out.mkdir(exist_ok=True,parents=True)
 w=np.load(BASE/'world.npz')
 v=w['vertices'];f=w['indices'].reshape(-1,3)
 vert,quads,metres=select(v,f)
 coords,xy,sz,H,scale=allocate(vert,quads,metres,len(v))
 res=out/'exposure.raw'
 region=int(chunk)
 # Partition by facade midpoint, with a halo of the full ray length.
 tile=np.floor((quads[:,:2]+(quads[:,3:5]+quads[:,6:8])*.5)/region).astype('i4')
 labels,tiles=np.unique(tile,axis=0,return_inverse=True);tiles=tiles.ravel()
 tag=hashlib.sha256(quads.tobytes()+coords.tobytes()+str((samples,chunk)).encode()+Path('exposure.comp').read_bytes()).hexdigest()
 if not resume or not (out/'state').exists() or not (out/'state').read_text().startswith(tag) or not res.exists():
  (out/'state').write_text(tag+' 0');res.write_bytes(bytes(WIDTH*H*2))
 prev=int((out/'state').read_text().split()[1])
 print('tiles',len(labels),'resume',prev,flush=True)
 atlas=np.memmap(res,mode='r+',dtype='u1',shape=(H,WIDTH,2));atlas[0,:]=255
 if prev!=len(labels):
  tri=occluders(v,f)
  lo=tri.min(axis=1);hi=tri.max(axis=1)
  del v,f
  ctx=gl.create_standalone_context(require=430)
  prog=ctx.compute_shader(Path('exposure.comp').read_text('utf-8-sig'))
  prog['samples']=samples
  print(ctx.info['GL_RENDERER'],'rays/texel',samples,flush=True)
  # 32-bit work buffer avoids floating-point conversions when storing the two coefficients.
  target=ctx.buffer(np.zeros((H,WIDTH),'u4'));target.bind_to_storage_buffer(4)
  span=684
  partial=ctx.buffer(reserve=span*64*16)
  partial.bind_to_storage_buffer(5)
  sequence=list(range(len(labels)))
  # Stress the dense central sector first.
  if len(sequence)>26:sequence[0],sequence[26]=sequence[26],sequence[0]
  for iteration,i in enumerate(sequence):
   if iteration<prev:continue
   face=np.flatnonzero(tiles==i);data=quads[face]
   X=data[:,:3];U=data[:,3:6];V=data[:,6:9]
   mn=(X+np.minimum(U,0)+np.minimum(V,0)).min(axis=0)-9.65
   mx=(X+np.maximum(U,0)+np.maximum(V,0)).max(axis=0)+9.65
   valid=(hi[:,0]>=mn[0])&(lo[:,0]<=mx[0])&(hi[:,1]>=mn[1])&(lo[:,1]<=mx[1])&(hi[:,2]>=mn[2])&(lo[:,2]<=mx[2])
   if not valid.any():continue
   print('sector',i+1,len(face),int(valid.sum()),flush=True)
   nodes,packed=pack_bvh(tri[valid])
   print('tree',len(nodes),len(packed),flush=True)
   tileSize=(sz[face]+7)//8
   nums=tileSize[:,0]*tileSize[:,1]
   idx=np.repeat(np.arange(len(face),dtype='i4'),nums)
   off=np.arange(len(idx),dtype='i4')-np.repeat(np.cumsum(nums,dtype='i4')-nums,nums)
   a1=off%tileSize[idx,0]*8;b1=off//tileSize[idx,0]*8
   ids=face[idx]
   jobs=np.stack([xy[ids,0]+xy[ids,1]*65536,sz[ids,0]+sz[ids,1]*65536,a1+b1*65536,idx],axis=1).astype('u4')
   print('jobs',len(jobs), 'largest',sz[face].max(axis=0), 'last',np.max(xy[face]+sz[face],axis=0),flush=True)
   assert np.all(np.isfinite(packed)) and np.all(np.isfinite(data))
   prog['total']=len(nodes)
   buffers=[ctx.buffer(np.ascontiguousarray(q))for q in (nodes,packed,data,jobs)]
   for j,buf in enumerate(buffers):buf.bind_to_storage_buffer(j)
   for j in range(0,len(jobs),span):
    prog['task0']=j
    for ray0 in range(0,samples,4):
     prog['ray0']=ray0
     prog.run(group_x=min(span,len(jobs)-j))
     ctx.memory_barrier(gl.SHADER_STORAGE_BARRIER_BIT)
     if ray0%16==12:ctx.finish()
    if iteration==0 and j%(span*4)==0:print('job',j,flush=True)
   ctx.finish()
   assert ctx.error=='GL_NO_ERROR'
   for buf in buffers:buf.release()
   # Map back only the spans written by this tile. A stopped bake resumes at the last complete sector.
   if iteration%3==0 or iteration+1==len(labels):
    pix=np.frombuffer(target.read(),'<u4').reshape((H,WIDTH))
    mask=pix!=0
    atlas[:,:,0][mask]=pix[mask]&255;atlas[:,:,1][mask]=pix[mask]>>8
    atlas.flush();(out/'state').write_text(tag+' '+str(iteration+1))
   print(iteration+1,'/',len(labels),labels[i],len(face),int(sum(nums)),int(valid.sum()),round(time.perf_counter()-t,1),flush=True)
  target.release()
 atlas[0,:]=255
 for name,data in [('shadeuv',coords),('exposure',atlas)]:
  with gzip.GzipFile(filename=str(BASE/'pbr'/(name+'.gz')),mode='wb',mtime=0,compresslevel=4)as g:g.write(data.tobytes())
 rec={'engine':'OpenGL compute, triangle BVH','samples':samples,'width':WIDTH,'height':H,'quads':len(vert),'density':scale,'coverage':int(np.sum(sz[:,0]*sz[:,1])),'tag':tag}
 (BASE/'pbr'/'exposure.json').write_text(json.dumps(rec,indent=2),'utf8')
 print('done',rec,'seconds',round(time.perf_counter()-t,2),flush=True)
if __name__=='__main__':bake(Path(sys.argv[1]),int(sys.argv[2])if len(sys.argv)>2 else 96)

