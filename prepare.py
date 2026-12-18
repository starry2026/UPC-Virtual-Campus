from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,math
d=Path('data')
src=Path('../axis')
a=np.load('world-source.npz')
v=a['v'];f=a['f'];s=a['starts'];tr=a['tr']
tr=tr[(tr[:,0]>-1255)&(tr[:,0]<1280)]
tr[(abs(tr[:,0])<8)&(tr[:,1]<-77)&(tr[:,1]>-170),3]*=.87
extras=[[33.85+1.6*math.sin(i*3.5),-145.56+6*(1 if i%2 else -1)+.38*math.cos(i*2.2),.02,1.6+.36*math.sin(i),1,1,1,i*.9] if i<31 else [42.7+.61*math.cos(i*4.5),-163+(i-31)*.35,-.2,2.53+.53*math.sin(i),1,1,1,i*.9] for i in range(57)]
tr=np.vstack([tr,np.asarray(extras,'f4')])
# Partition by block for view-frustum rejection, keep all the large terrain triangles together
m=v[f[:,0],9]
mid=v[f,:3].mean(1)
cell=(np.floor(mid[:,1]/48)*100+np.floor(mid[:,0]/48)).astype(int)
cell[(np.ptp(v[f,:2],axis=1).max(1)>52)|(abs(mid[:,0])>1000)|(abs(mid[:,1])>880)]=100000
cell[(m==26)]=100001
idx=np.argsort(cell);cells,first,count=np.unique(cell[idx],return_index=True,return_counts=True)
batches=[]
for c,i,n in zip(cells,first,count):
 xyz=v[f[idx[i:i+n]],:3].reshape(-1,3)
 lo,hi=xyz.min(0),xyz.max(0)
 batches.append([i*3,n*3,*((hi+lo)/2),*((hi-lo)/2)])
leaf=a['leaves'];lf=a['tips']
np.savez_compressed(d/'world.npz',vertices=v,indices=f[idx],trees=tr,leaf=leaf,branches=lf,batches=np.array(batches))
print(len(tr),len(batches),flush=True)
# Height and obstacle tiles at 12.5 cm/pixel. Exclude roof slabs above the walking layer.
scale=8
W=1600*scale;H=1200*scale
im=Image.new('L',(W,H));draw=ImageDraw.Draw(im)
def xy(x,y):return (round((x+610)*scale),round((y+390)*scale))
def rect(x,y,X,Y,h=255):draw.rectangle([xy(x,y),xy(X,Y)],h)
z=v[f,2];lo=z.min(1);hi=z.max(1)
ok=(lo<1.96)&(hi>.41)&(abs(mid[:,0])<991)&(mid[:,1]<785)&(mid[:,1]>-280)
for g in [2,16,17,18,19,20,21,29]:ok[s[g]:s[g+1]]=False
for j in [11,27]:
 sl=slice(s[j],s[j+1]);ok[sl]&=~((mid[sl,0]<44.5)&(abs(mid[sl,1]+145.56)<5.3))
ok&=(m!=23)&(m!=21)
ok&=~((abs(mid[:,0])<9.5)&(mid[:,1]<-185)&(mid[:,1]>-193))
for ii,tag in enumerate(a['labels'][:-1]):
 if tag in ('研楼缓坡与场地','国旗广场 · 旗座与旗杆','小黄山 · 林地与起伏','公共道路与人行道','地球仪广场 · 天球与经纬支架'):ok[s[ii]:s[ii+1]]=False
ok[(mid[:,0]>-281.4)&(mid[:,0]<-266.2)&(mid[:,1]>167.44)&(mid[:,1]<184)]=False
def low_part(pts):
 out=[]
 for a,b in zip(pts, np.roll(pts,-1,axis=0)):
  if a[2]<=1.96:out.append(a[:2])
  if (a[2]<=1.96)!=(b[2]<=1.96):
   out.append((a+(b-a)*((1.96-a[2])/(b[2]-a[2])))[:2])
 return out
gym_groups=[(s[j],s[j+1])for j,t in enumerate(a['labels']) if t in ('体育馆','训练馆')]
for k in np.flatnonzero(ok)[np.argsort(hi[ok])]:
 pts=v[f[k],:2]
 if hi[k]>10 and any(a0<=k<b0 for a0,b0 in gym_groups):
  pts=low_part(v[f[k],:3])
  if len(pts)<3:continue
 val=255 if hi[k]>1.43 else round(hi[k]*100)
 poly=[xy(*p) for p in pts]
 draw.polygon(poly,val)
 draw.line(poly+[poly[0]],val,1)
rect(-9.43,-191.25,9.43,-188.75)
for x,y,z,h,*_ in tr:
 if x<-608 or x>980 or y<-385 or y>780:continue
 r=max(.14,h*.021)
 draw.ellipse([xy(x-r,y-r),xy(x+r,y+r)],255)
for i in (-1,1):
 rect(min(i*17.66,i*(15.86 if i<0 else 8.67)),-191.05,max(i*17.66,i*(15.86 if i<0 else 8.67)),-190.57)
 for x in [10.2,12.9,15.6]:rect(x*i-.19,-188.98,x*i+.19,-187.06,119)
 rect(min(i*25.77,i*25.93),30,max(i*25.77,i*25.93),123,105)
rect(25.57,72.4,26.12,83.64,0)
# Structures without a complete base in the visual model
rect(-7.43,-2.6,7.43,2.6)
rect(31.7,-150.81,44.6,-150.29);rect(31.7,-140.82,44.6,-140.31)
rect(44.32,-150.8,45.4,-140.31)
rect(31.68,-150.22,44.24,-140.91,0)
# Avoid isolated empty shells inside major buildings
for x0,y0,x1,y1 in [(51,42.7,139,65),(51,92,139,116),(46,55,62,100),(130,55,143,100),(-49,394,47,425),(45,-161,51,-71),(-69.4,-31,-62.6,-23.6)]:
 rect(x0,y0,x1,y1)
import json
fp=json.load(open('footprints.json',encoding='utf8'))
rect(-64.7,551,-33,667)
rect(156.35,327.98,160.67,332.27)
for u,v,R in ((-292.5,642,43),(-352,566,21.3)):
 w=.415*R
 for i in [-1,1]:
  x=u+i*(R+5);y=v+i*(R+5)
  rect(x-5.5,v-w,x+5.5,v+w,0)
  rect(u-w,y-5.5,u+w,y+5.5,0)
for points in fp['buildings']:draw.polygon([xy(*p) for p in points],255)
rect(31.68,-150.22,44.24,-140.91,0)
rect(-281.31,167.36,-266.35,177.56,0)
rect(-273.55,174.18,-266.35,183.62,0)
rect(-273.98,167.56,-273.63,174.55)
rect(-273.96,175.9,-273.71,183.86)
rect(-281.36,177.62,-273.81,184.08)
rect(-273.76,183.68,-266.12,184.12)
rect(-281.65,167.48,-281.4,177.86)
rect(-266.34,167.46,-266.08,183.86)
for j in range(1,42,3):
 y=(167.45 if j<21 else 175.87)+(j%21)*.34+.17
 rect(-267.13,y-.182,-266.62,y+.182)

for x in (323,335,347):rect(x-1.2,-6.42,x+1.2,-5.67)
for x in (323,337,346):draw.ellipse([xy(x-1.54,-11.54),xy(x+1.54,-8.46)],255)
for x in (323,335,347,364,380,398,406):rect(x-.11,6.56,x+.11,6.78)
for x,y,k in fp['machines']:
 w=[.89,.75,.39,1.15,.32,.48,1.02,1.04,1.35,.47,.53,1.12][k];depth0=[.28,.43,1.1,.1,.88,.69,.41,.99,.46,.77,.45,.36][k]
 rect(x-w,y-depth0,x+w,y+depth0)
# Preserve stair edges and the divider. World.ground samples each tread.
rect(258.08,27.88,265.99,39.72,0)
rect(258,27.76,262,28.01)
rect(257.92,30.63,258.18,39.8)
rect(257.67,28.28,258.62,30.37,0)
rect(265.88,30.72,266.12,39.8)
rect(258,39.55,266.06,39.86)
rect(261.84,27.8,262.2,36.24)
for x,r in [(290,6.29),(316,8.26),(325,13.89)]:
 for t in (-1,1):rect(x-.12,204+t*r-.12,x+.12,204+t*r+.12)
for a,b in fp['fence']:draw.line([xy(*a),xy(*b)],255,2)
# Exterior stair treads use World.ground. Clear only the approach up to each glass threshold.
rect(34.81,72.99,38.14,83.01,0)
rect(-16.85,388.32,-3.15,391.58,0)
rect(-64.18,300.12,-51.82,303.38,0)
# Permit access through turnstiles. The campus path starts at the same point as before.
im.save(d/'collision.png')
print('done',flush=True)


