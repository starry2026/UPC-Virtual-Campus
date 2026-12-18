# Coordinates are tied to the two gatehouse polygons and the angled western gatehouse.
def lodge(x,y,w,d,a):
 P,B=local(x,y,a)
 solid(Polygon([P(i*w/2,j*d/2) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]))
 B(0,0,.03,w,d,4.15,'d2c9ba',15)
 B(0,0,.08,w+.21,d+.21,.46,'706f69',15)
 B(0,0,1,w+.05,d+.05,2.44,'356271',3)
 for s in [-1,1]:
  for r in np.linspace(-.5*w,.5*w,ceil(w/1.32)+1):B(r,s*d/2,.96,.084,.17,2.55,'365157',27)
  for r in np.linspace(-.5*d,.5*d,ceil(d/1.32)+1):B(s*w/2,r,.96,.17,.084,2.55,'365157',27)
  for u in [-1,1]:
   B(u*(w/2-.27),s*(d/2-.24),.08,.74,.7,4.3,'cdc3b2',15)
   B(u*(w/2-.27),s*(d/2-.24),.11,.8,.76,.53,'767873',15)
  B(0,s*(d/2+.05),.21,2.47,.08,3.19,'254957',3)
  for u in (-1.22,0,1.22):B(u,s*(d/2+.11),.22,.081,.081,3.22,'cccec4',27)
  for u in (-.17,.17):B(u,s*(d/2+.18),1.12,.044,.092,.84,'dad7ca',27)
  B(0,s*(d/2+.66),3.55,3.94,1.66,.14,'a8bcb7',27)
  B(0,s*(d/2+.3),.02,3.27,1.61,.18,'bab5a9',15)
 for z,h,extra,col in [(.94,.09,.21,'b3af9d'),(2.97,.06,.14,'45595c'),(3.46,.12,.21,'d3cfc1'),(4,.15,1.36,'5d696c'),(4.15,.48,1.48,'dfdcd3'),(4.64,.093,1.61,'a7adab'),(4.74,.05,.46,'889699')]:
  B(0,0,z,w+extra,d+extra,h,col,27 if h<.17 else 15)
 for s in (-1,1):
  for u in (-.61,.61):
   B(u,s*(d/2+.116),1.04,1.16,.043,.064,'e1c48d',27)
  for u in (-1,1):
   B(u*1.43,s*(d/2+.15),2.46,.14,.11,.43,'fbebc3',27)
   B(u*1.43,s*(d/2+.15),2.91,.21,.19,.064,'44515b',27)
 for s in (-1,1):
  B(0,s*(d/2+.52),3.67,w+.56,.27,.11,'4a6164',27)
def portal(x,y,a,kind):
 P,B=local(x,y,a)
 north=kind=='北门'
 def label(t,u,v,z,w,h,side=1):
  sign(t,P(u,v),(-side*cos(a),-side*sin(a)),w,h,z)
  if t.startswith('CHINA'):
   idx=len(badges)-1;X=idx%4*1024;Y=idx//4*176
   at.rectangle((X,Y,X+1023,Y+175),fill='#795642')
   eng=True
   font=ImageFont.truetype('C:/Windows/Fonts/'+'arialbd.ttf',54)
   at.text((X+515,Y+95),t,font=font,fill='#463228',anchor='mm',stroke_width=1 if eng else 4)
   at.text((X+511,Y+90),t,font=font,fill='#ffe2a2',anchor='mm',stroke_width=0 if eng else 3)
 def stonewall(u,v,width,base):
  B(u,v,.08,width+1,1.98,.41,'635d53',15)
  B(u,v,.47,width,1.34,base,'916c55',15)
  B(u,v,.54+base,width+.24,1.55,.16,'c9b79b',15)
  for t in np.linspace(-width*.5,width*.5,9):
   B(u+t,v,.48,.019,1.36,base,'65564c',15)
  for side in (-1,1):
   cutletter('校名',P(u,v+side*.679),(-side*cos(a),-side*sin(a)),.996,width-.99,depth=.096)
  label('CHINA UNIVERSITY OF PETROLEUM',u,v+.7,.61,width*.84,.29)
  for i in [-1,1]:
   B(u+i*(width/2+.07),v,.31,.46,1.76,base+.84,'cebdab',15)
   B(u+i*(width/2+.07),v,1.15+base,.62,1.89,.107,'5c625f',27)
  solid(Polygon([P(u+i*(width/2+.39),v+j) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]))
 def walkport(u,v,w):
  for side in [-1,1]:
   for t in [-1,1]:
    B(u+side*(w/2-.18),v+t*1.8,.09,.23,.23,3.64,'386063',27)
   B(u+side*(w/2-.18),v,.23,.16,3.66,.78,'a8bcba',27)
  B(u,v,3.62,w+.39,5.5,.19,'c7d5d3',27)
  for i in np.linspace(-w/2,w/2,7):B(u+i,v,3.81,.067,5.5,.115,'4b6267',27)
  for t in [-1,1]:
   B(u,v+t*2.74,3.46,w+.55,.175,.62,'2b545d',27)
   chars(kind,P(u,v+t*2.833),(-t*cos(a),-t*sin(a)),3.54,.46,'f7f2cf','b0a175',.05)
  for u0 in (-1,1):
   B(u+u0*w*.228,v,3.571,.108,4.56,.051,'faf2d9',27)
  for i in np.linspace(-w/2+.21,w/2-.21,4):
   B(u+i,v,.14,.24,1.38,.94,'8a9998',27)
   B(u+i,v,1.06,.26,1.41,.113,'244348',27)
   B(u+i,v,1.18,.12,.25,.04,'82cbac',27)
 def posts(u):
  for j in range(-2,3):
   cyl(*P(u,j*1.89),.13,.104,.79,'536367',27,8)
   for h in [.62,.8]:cyl(*P(u,j*1.89),h,.11,.071,'e6d5a0',27,8)
 def rail(u,v):
  for j in range(12):
   i=u+j*.16
   B(i,v,.13,.042,.07,1.43,'4b6264',27)
   if j:
    for k in [-1,1]:tube((*P(i-.16,v+.06),.84-k*.57),(*P(i,v+.06),.84+k*.57),.021,'c3caca',27,4)
  for h in [.22,1.42]:B(u+.87,v,h,1.91,.095,.066,'bcc6c4',27)
 if north:
  stonewall(0,.22,10.02,2.24)
  for s in [-1,1]:
   walkport(14.75*s,0,4.65)
   rail(s*6.36-.88,0);posts(s*12.26)
   B(0,s*3.29,.11,9.7,2.39,.25,'998978',15)
   for j in range(19):ball(P((j-9)*.49,s*3.27)[0],P((j-9)*.49,s*3.27)[1],.58,.46,.78,.42,pick(['446537','52743c','688344']),4,6,.13)
 else:
  stonewall(-11.2,0,8.28,1.98)
  walkport(9.45,0,5.62)
  posts(-5.43);posts(5.59);rail(-5.07,0);rail(3.38,0)
  B(0,0,.14,1.25,6.72,.22,'d2cec0',15)
  B(0,0,.36,1.08,2.17,1.03,'969891',27)
  B(0,0,1.38,1.09,2.18,1.67,'395862',3)
  for i in [-1,1]:
   for j in [-1,1]:B(.54*i,j*1.08,.39,.077,.075,2.71,'98a5a4',27)
  B(0,0,3.05,1.74,2.89,.22,'d4d7d1',27)
  for j in [-1,1]:label('西北门',0,j*1.102,.65,.96,.47,j)
group('北门 · 门房与出入口')
lodge(260.52,653.82,14.12,9.32,-.079)
lodge(308.61,652.69,14.12,9.32,-.079)
portal(284.56,653.47,-.023,'北门')
for x in (240,250,320,330):
 for y in (598,610,632,643):
  box(x,y,.12,5.47,5.54,.31,'a3a18d',15)
  box(x,y,.43,5.16,5.22,.42,'587043',4)
  tree(x,y,9.8,.61)
group('西北门 · 斜向入口与门房')
lodge(-195.13,711.46,9.84,7.22,-.66)
portal(-206.75,725.1,-.688,'西北门')
for j in range(2):
 for i in range(8):
  x=-200+i*1.9;y=686.8+j*3.32
  ball(x,y,.67,1.39,1.27,U(.68,1.08),pick(['436641','617d47','527643']),4,7,.14)
for x,y in [(-201,693),(-197,689),(-193,699),(-187,691),(-183,702),(-203,699),(-190,707),(-181,720)]:
 tree(x,y,U(8.3,12.4))


