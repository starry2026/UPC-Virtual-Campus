"""Bake diffuse skylight / ceiling lights and contact occlusion on local geometry."""
from pathlib import Path
import json,sys,math,time,gzip,hashlib
import numpy as np
from PIL import Image
import moderngl as gl
from indoor import ROOT
D=json.loads((ROOT/'manifest.json').read_text('utf8'));kits=D['kits']
boxes=np.frombuffer(gzip.open(ROOT/'geometry.gz').read(),'<f4').reshape(-1,12)
def density(n):
 if n.startswith(('入口','生活阳台','空调','外窗')):return 0
 if n.startswith(('走廊','双跑','连廊')):return 5.4
 if n.startswith(('城市','街区')):return 0
 if n.startswith(('双人间','四人间','五人间','六人间','八人间')):return 21.
 if n.startswith(('训练 ·','展台 ·','吊灯 ·','卡座 ·')):return 7.4
 if n.startswith(('大厅 · 工科','大厅 · 逸夫','大厅 · 国际交流','大厅 · 基础实验','大厅 · 综合实验','大厅 · 行政中心')):return 2.35
 if n.startswith('教学 ·'):return 8.4
 if n.startswith('大厅 ·'):return 3.75
 if n.startswith(('取餐','档口','书架','阅览桌','餐桌')):return 12.
 if n in ('gym','pool'):return 3.1
 if n=='门厅':return 12.
 if n in ('office','reading','guest','clinic','class','lecture','lab','meeting','library','dining','food','fitness'):return 16.
 return 10.5
def part(k):return boxes[k['at']:k['at']+k['n']]
def atlas(width,factor=1.):
 table=np.zeros((len(boxes),6,4),'<u2');jobs={};order=[]
 for idx,k in enumerate(kits):
  r=density(k['name'])*factor
  if not r:continue
  b=part(k);jobs[idx]=[]
  dim=b[:,3:6];sz=np.ceil(dim*r).astype(int)+1
  skip=(b[:,11]!=0)|np.isin(b[:,9],[5,6,7,12,13,14,19])
  for ax in range(3):
   u=(ax+1)%3;v=(ax+2)%3
   for i in np.flatnonzero((dim[:,u]*dim[:,v]>.017)&~skip):
    i=int(i)
    for sign in (0,1):
     if ax==2 and not sign and b[i,2]<0:continue
     if ax==2 and sign and b[i,9]==0 and dim[i,0]*dim[i,1]>5:continue
     order.append((int(sz[i,v]),int(sz[i,u]),idx,i,2*ax+sign))
 x=y=top=0
 for h,w,k,i,face in sorted(order,reverse=True):
  if x+w>width:y+=top;x=top=0
  top=max(top,h)
  table[kits[k]['at']+i,face]=[x,y,w-1,h-1]
  for m in range(0,w,8):
   for n in range(0,h,8):
    jobs[k].append([x+y*65536,w+h*65536,m+n*65536,6*i+face])
  x+=w
 return table,jobs,(y+top+15)//16*16
def upload(k):
 b=part(k);q=np.zeros((len(b),16),'f4')
 q[:,:3]=b[:,:3];q[:,4:7]=b[:,3:6]*.5
 a,h=b[:,6],b[:,7];c,s,u,v=np.cos(a),np.sin(a),np.cos(h),np.sin(h)
 q[:,8:12]=np.stack((c,s,u,v),axis=1)
 color=b[:,8].astype('u4')
 q[:,13:16]=np.power(np.stack([(color>>s)&255 for s in (16,8,0)],axis=1)/255.,2.16)
 q[:,12]=(abs(s)+abs(v)>.0001).astype('f4')
 x,y,z=q[:,4:7].T
 d=abs(y*u)+abs(z*v)
 size=np.stack((abs(c*x)+abs(s*d),abs(s*x)+abs(c*d),abs(y*v)+abs(z*u)),axis=1)
 lo=b[:,:3]-size;hi=b[:,:3]+size
 nodes=[]
 def split(ind):
  l=lo[ind].min(axis=0);r=hi[ind].max(axis=0)
  node=[*l,-1,*r,0];nodes.append(node)
  if len(ind)==1:node[3]=int(ind[0])
  else:
   axis=(r-l).argmax()
   order=ind[np.argsort(q[ind,axis])]
   num=len(order)//2
   split(order[:num]);split(order[num:])
  node[7]=len(nodes)
 visible=(~np.isin(b[:,9],[6,7,12,13,14]))&(b[:,3:6].max(axis=1)>.064)
 split(np.flatnonzero(visible))
 lights=[]
 for p in b:
  if p[9]==6 and p[3]>.51 and p[4]>.16 and p[5]<.1:
   lights.append([*p[:2],p[2]-.077,0,p[3]+.29,p[4]+.23,0,5.51])
  elif p[9]==6 and p[4]>.37 and 1.0<p[2]<1.65:
   lights.append([p[0]-.11*np.sign(p[0]),p[1],p[2]-.035,0,.122,p[4],0,1.61])
  if p[9]==14 and p[3]>.98:
   lights.append([p[0],p[1]-.095,p[2],1,p[3]*.96,0,p[5]*.96,9.51])
 if not lights:lights.append([0,0,3.,0,0,0,0,0])
 return q,np.asarray(nodes,'f4'),np.array(lights,'f4')
def bake(samples):
 t=time.perf_counter()
 ctx=gl.create_standalone_context(require=430)
 shader=ctx.compute_shader(Path('bake_interior.comp').read_text('utf-8-sig'))
 width=8192
 factor=1.
 while True:
  rects,tasks,height=atlas(width,factor)
  if height<=16128:break
  del rects,tasks
  factor*=min(.974,(15840/height)**.61)
  if factor<.49:raise RuntimeError('Too many unique faces for a 16k lightmap')
 print('texel density factor',round(factor,4),flush=True)
 print('light atlas',width,height,'samples',samples,'kits',len(tasks),ctx.info['GL_RENDERER'],flush=True)
 target=ctx.texture((width,height),4,dtype='f1');target.bind_to_image(0,read=False,write=True)
 indirect=ctx.texture((width,height),4,dtype='f1');indirect.bind_to_image(1,read=False,write=True)
 assert height<16380
 for nth,(idx,task)in enumerate(tasks.items()):
  k=kits[idx];a,b,c=upload(k);buf=[]
  for j,x in enumerate((a,b,np.array(task,'u4'),c)):
   v=ctx.buffer(x);v.bind_to_storage_buffer(j);buf.append(v)
  shader['nNodes']=len(b);shader['nLights']=len(c);shader['samples']=samples
  for base in range(0,len(task),2048):
   shader['task0']=base
   shader.run(group_x=min(2048,len(task)-base))
  ctx.finish()
  for v in buf:v.release()
  if nth%12==0:print(nth,k['name'],len(task),round(time.perf_counter()-t,1),flush=True)
 print('saving',ctx.error,flush=True)
 pixels=np.frombuffer(target.read(),np.uint8).reshape(height,width,4)
 raw=pixels[:,:,:3].copy()
 # A gentle 5/6/5 quantisation avoids storing stochastic noise as high-frequency detail.
 for j in range(3):raw[:,:,j]&=252
 bounced=np.frombuffer(indirect.read(),np.uint8).reshape(height,width,4)[:,:,:3].copy()
 bounced&=248
 Image.fromarray(bounced).save(ROOT/'bounce.png',compress_level=6)
 Image.fromarray(raw).save(ROOT/'irradiance.png',compress_level=5)
 with gzip.open(ROOT/'faceUV.gz','wb',compresslevel=7)as f:f.write(rects.tobytes())
 (ROOT/'irradiance.json').write_text(json.dumps([width,height,samples,hashlib.sha256(boxes.tobytes()).hexdigest()]))
 print('done',round(time.perf_counter()-t,2),'seconds',round((ROOT/'irradiance.png').stat().st_size/1e6,2),'MB')
if __name__=='__main__':bake(int(sys.argv[1]) if len(sys.argv)>1 else 64)
