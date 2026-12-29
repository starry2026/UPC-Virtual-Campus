"""A compact instanced architectural kit shared by OpenGL, WebGL and Blender."""
from math import *
from pathlib import Path
import numpy as np,random,json,gzip
from PIL import Image,ImageFont,ImageDraw
from roomcatalog import D
PLASTER,WOOD,METAL,TILE,CLOTH,GLASS,LIGHT,TEXT,STONE,RUG,BOARD,PAINT,NUMBER,LEVEL,GLAZE,STEEL,WALL,WOODFLOOR,ASPHALT,SCREEN=range(20)
WALLC='efece2';BORDER='aeada4';IVORY='eae7db';EDGE='a4b0b2';INK='233641';OAK='bd8354';OAK2='936142';FRAME='44555a';GLASSC='9ec9cf';SUN='fff3d5';GREEN='216359';BLUE='2c5882';SKY='6095ae';CHALK='eff4e9'
COLORS=['5386a2','567d92','758fa0','668982','8697b3','acd1d7','b27f6f','887765','8c9da1','577492']
TAGS=['0123456789','楼层','出口','上楼','下楼']
class Kit:
 def __init__(self,name=''):
  self.name=name;self.boxes=[];self.blocks=[];self.count={}
 def b(self,x,y,z,w,d,h,col=WALLC,m=PLASTER,r=0.,pitch=0.,tag=0,cyl=0):
  if min(w,d,h)<.0008:return
  c=int(col,16)if isinstance(col,str)else col
  self.boxes.append([x,y,z+h*.5,w,d,h,r,pitch,c,m,tag,cyl])
 def stop(self,x,y,w,d):
  self.blocks.append([x-w*.5,y-d*.5,x+w*.5,y+d*.5])
 def post(self,x,y,z,r,h,c=EDGE,m=METAL):
  self.b(x,y,z,2*r,2*r,h,c,m,cyl=1)
 def bar(self,p,q,w,c=EDGE,m=METAL,roundbar=True):
  x,y,z=p;u,v,t=q
  d=hypot(u-x,v-y);l=hypot(d,t-z)
  if l>.001:self.b((x+u)/2,(y+v)/2,(z+t-l)/2,w,w,l,c,m,atan2(u-x,y-v),atan2(d,t-z),cyl=int(roundbar))
 def sign(self,x,y,z,w,h,word,c=CHALK,r=0):
  if word not in TAGS:TAGS.append(word)
  self.b(x,y,z-h/2,w,.005,h,c,TEXT,r,tag=TAGS.index(word))
 def tag(self,x,y,z,w,h,word,bg=GREEN,c=CHALK,r=0):
  self.b(x,y,z-h*.5,w,.036,h,bg,PAINT,r)
  self.sign(x+.023*sin(r),y-.023*cos(r),z,.932*w,.754*h,word,c,r)
 def serial(self,x,y,z,w,h,n,r=0.,bg=GREEN):
  self.b(x,y,z-.5*h,w,.038,h,bg,PAINT,r)
  self.b(x+.022*sin(r),y-.022*cos(r),z-.36*h,w*.86,.006,h*.72,CHALK,NUMBER,r,tag=n)
 def add(self,other,x=0,y=0,z=0,a=0):
  c=cos(a);s=sin(a)
  for u,v,w,dx,dy,dz,t,*rest in other.boxes:
   self.boxes.append([x+c*u-s*v,y+s*u+c*v,z+w,dx,dy,dz,t+a,*rest])
  for l,b,r,t in other.blocks:
   u,v=(l+r)*.5,(t+b)*.5
   self.stop(x+c*u-s*v,y+s*u+c*v,abs((r-l)*c)+abs((t-b)*s),abs((r-l)*s)+abs((t-b)*c))
  for k,n in other.count.items():self.inc(k,n)
 def inc(self,k,n=1):self.count[k]=self.count.get(k,0)+n
def materialize(kits,scene):
 index=[];data=[]
 for k in kits:
  index.append(dict(name=k.name,at=len(data),n=len(k.boxes),metrics=k.count))
  data.extend(k.boxes)
 arr=np.array(data,'<f4')
 assert arr.ndim==2 and arr.shape[1]==12 and np.all(np.isfinite(arr))
 scene['kits']=index;scene['tags']=TAGS
 with gzip.open(D/'geometry.gz','wb',compresslevel=6)as g:g.write(arr.tobytes())
 print('kits',len(kits),'records',len(data),'signs',len(TAGS),'size',round((D/'geometry.gz').stat().st_size/1e6,2))
 # Each label has its own normalized, anti-aliased mask. Digits share the first cell.
 fontdir=Path('C:/Windows/Fonts')
 W,H=384,80;cols=8;rows=max(8,ceil(len(TAGS)/cols));scene['atlas']=[cols,rows]
 im=Image.new('L',(W*cols,H*rows),0)
 for i,t in enumerate(TAGS):
  a=Image.new('L',(1500,132),0);d=ImageDraw.Draw(a)
  font=ImageFont.truetype(str(fontdir/'msyhbd.ttc'),92)
  if i==0:
   for j,ch in enumerate(t):d.text((75+j*150,65),ch,font=font,fill=255,anchor='mm')
   a=a.crop((0,18,1500,121))
  else:
   d.text((11,63),t,font=font,fill=255,anchor='lm')
   a=a.crop(a.getbbox())
  im.paste(a.resize((W-4,H-6),Image.Resampling.LANCZOS),((i%cols)*W+2,(i//cols)*H+3))
 im.save(D/'titles.png')
def light(k,x,y,z,w=1.17,d=.31):
 k.b(x,y,z-.039,w+.065,d+.065,.058,'c6cecd',METAL)
 k.b(x,y,z-.055,w,d,.025,'fff8e3',LIGHT)
 for s in (-1,1):k.b(x,y+s*d*.32,z-.057,w*.98,.012,.006,'e1e6df',METAL)
def ledge(k,x,y,z,w,d,h,col=IVORY,r=0):
 k.b(x,y,z,w,d,h,col,WOOD,r)
 k.b(x,y,z+h,w+.018,d+.018,.026,'d8c7ac',WOOD,r)
def plant(k,x,y,s=1.,pot='b7805d'):
 k.post(x,y,.002,.177*s,.339*s,pot,TILE);k.post(x,y,.299*s,.194*s,.052*s,'dfd7c5',TILE)
 k.post(x,y,.345*s,.163*s,.018*s,'4a3831',RUG);k.stop(x,y,.33*s,.33*s)
 for j in range(13):
  a=2.4*j;d=(.22+.052*sin(j*.96))*s;z=(.86+.31*sin(1.45*j))*s
  u=x+sin(a)*d;v=y+cos(a)*d
  k.bar((x,y,.345*s),(u,v,z),.017*s,'426043',PAINT)
  k.b(u,v,z-.26*s,.121*s,.02*s,.53*s,('335940','417751','61885a')[j%3],PAINT,-a,(-.47-.41*sin(j)))
def chair(k,x,y,r=0,c='497283',scale=1.,collide=True):
 a=Kit()
 a.b(0,0,.414,.437,.416,.063,c,CLOTH);a.b(0,.189,.56,.441,.047,.318,c,CLOTH)
 for i in (-1,1):
  for j in (-1,1):a.b(.173*i,.159*j,.009,.035,.035,.416 if j<0 else .81,FRAME,METAL)
  a.b(.173*i,0,.176,.028,.332,.024,FRAME,METAL)
 if collide:a.stop(0,0,.401,.415)
 k.add(a,x,y,0,r)
def table(k,x,y,w,d,h=.755,c='cea573',frame=FRAME):
 k.b(x,y,h-.067,w,d,.066,c,WOOD);k.b(x,y,h-.094,w-.02,d-.02,.03,frame,METAL)
 for i in (-1,1):
  for j in (-1,1):k.b(x+i*(w*.5-.077),y+j*(d*.5-.062),.001,.044,.045,h-.071,frame,METAL)
 k.stop(x,y,w-.041,d-.03)
def bookrow(k,x,y,z,w,seed,r=0):
 a=Kit();rng=random.Random(seed)
 u=-w/2
 while u<w/2-.043:
  dx=rng.uniform(.026,.071);h=rng.uniform(.142,.251)
  col=rng.choice(['486278','b66e52','dca24c','567b72','624c51','d7c4a3','3e5258','b44f40','827c6a','e0e2d7'])
  a.b(u+dx/2,0,0,dx-.002,.139,h,col,CLOTH)
  if rng.random()<.423:a.b(u+dx/2,-.07,.053,dx*.91,.002,.019,IVORY,PAINT)
  u+=dx
 k.add(a,x,y,z,r)
def monitor(k,x,y,z,r=0,glow=False):
 a=Kit()
 a.b(0,0,0,.22,.153,.021,INK,METAL);a.b(0,.034,.012,.053,.038,.213,FRAME,METAL)
 a.b(0,0,.129,.548,.048,.33,INK,METAL)
 a.b(0,-.026,.15,.508,.006,.29,'285069' if glow else '182930',SCREEN)
 if glow:
  a.b(-.065,-.031,.185,.304,.005,.193,'c1dae2',PAINT)
  for j in range(4):a.b(-.088,-.034,.215+.039*j,.143+.021*j,.004,.009,'60788c',PAINT)
 a.b(0,-.207,.008,.42,.129,.021,'41484e',METAL)
 k.add(a,x,y,z,r)
def window(k,x,y,z,w,h,curtain=False):
 # Interior looking towards positive Y. Open lights remain transparent to the world.
 f='d8e1df' if curtain else '497780'
 k.b(x,y,z,w,.029,h,GLASSC,GLAZE)
 for j in (-1,1):k.b(x+j*w*.5,y-.011,z-.061,.071,.137,h+.124,f,METAL)
 for j in (0,.713,1):k.b(x,y-.022,z+h*j-.038,w,.119,.076 if j!=.713 else .042,f,METAL)
 for i in (-.166,.166):k.b(x+i*w,y-.016,z,.049,.128,h,f,METAL)
 k.b(x,y-.104,z-.093,w+.21,.251,.086,'d1c9b9',STONE)
 if curtain:
  k.bar((x-.63*w,y-.213,z+h+.22),(x+.63*w,y-.213,z+h+.22),.032,'bcbdbc')
  for i in (-1,1):
   for j in range(7):
    d=(.38+.027*j)*w
    k.b(x+i*d,y-.229+.037*cos(pi*j),z-.144,.039*w,.045,h+.376,('627c9e','496991','3d6389')[j%3],CLOTH,.22*i*sin(j))
def bayEnd(k,W,D,H,color=WALLC,curtain=False,balcony=False):
 w=W*.713;z=.759 if curtain else .724;h=min(2.02,H-z-.38)
 k.b(0,D,z+h,W,.158,H-z-h,color,WALL)
 k.b(0,D,0,W,.168,z,color,WALL)
 for s in(-1,1):k.b(s*(w+W)/4,D,z,(W-w)/2,.161,h,color,WALL)
 window(k,0,D-.026,z,w,h,curtain)
 k.b(0,D-.1,.007,W,.055,.108,BORDER,STONE)
 if balcony:
  for j in range(9):k.b((j-4)*w/8,D+.32,.739,.025,.026,.472,'718b8d',METAL)
  k.b(0,D+.32,1.18,w+.07,.056,.06,'598189',METAL)
def base(k,W,D,H,c=STONE,ceiling=True):
 k.b(0,D/2,-.126,W,D,.126,'c7c3b8' if c!=WOODFLOOR else 'c59867',c)
 if ceiling:k.b(0,D/2,H-.129,W,D,.122,'eeeee8',PLASTER)
def wallSides(k,W,D,H,c=WALLC):
 for s in (-1,1):
  x=s*(W*.5-.036);k.stop(x,D*.5,.085,D)
  k.b(x,D*.5,0,.072,D,H-.098,c,WALL)
  k.b(x-.053*s,D/2,.006,.047,D,.111,BORDER,STONE)
  k.b(x-.06*s,D/2,H-.211,.05,D,.091,IVORY,PLASTER)
def roomDoor(k,W,H,col=GREEN,style=0):
 w=1.342 if W<5.2 else 1.536
 for s in(-1,1):
  k.b(s*(W+w)/4,0.,0,(W-w)/2,.15,H-.123,'e7e6dd',WALL)
  k.stop(s*(W+w)/4,0,(W-w)/2,.166)
  k.b(s*w*.5,0,0,.075,.189,2.51,col,METAL)
  k.b(s*(W+w)/4,-.082,.004,(W-w)*.5,.019,.127,'939c95',STONE)
 k.b(0,0,2.51,w,.159,H-2.61,WALLC,WALL)
 k.b(0,0,2.19,w,.182,.079,col,METAL);k.b(0,0,2.459,w,.176,.059,col,METAL)
 k.b(0,0,2.248,w,.048,.226,'819ba0',GLASS)
 # A fully open leaf keeps the centre aisle clear.
 if style==0:
  k.b(-w*.5+.016,.594,0,.064,1.134,2.178,col,WOOD)
  k.b(-w*.5+.06,.58,1.223,.028,.604,.726,GLASSC,GLASS)
  k.b(-w*.5+.037,.599,.144,.091,.912,.506,'547e76',PAINT)
  k.b(-w*.5+.132,.966,1.007,.127,.047,.052,EDGE,METAL)
  k.b(-w*.5+.174,.91,1.01,.03,.184,.03,'c7c8b7',METAL)
  k.stop(-w*.5+.016,.592,.069,1.136)
 k.b(0,.0,.002,w,.219,.012,'777571',STONE)
 k.b(w*.5+.17,-.09,1.09,.103,.061,.137,IVORY,METAL)
def dorm(W,D,H,seed,grad=False,layout=None):
 k=Kit(layout[0] if layout else '六人间');base(k,W,D,H,TILE);wallSides(k,W,D,H)
 if grad:bayEnd(k,W,D,H,curtain=True,balcony=True)
 else:balconyBay(k,W,D,H,seed)
 roomDoor(k,W,H,'397469' if not grad else '536c76')
 frame='dce1db' if seed%3 else 'b2bfbe';oak=('c29167','bf895e','c99c76','a97952')[seed%4]
 L=min(2.09,(D-.74)/3)
 for j in range(3):
  for a in (-1,1):
   if layout and (j,a) not in layout[1]:continue
   person=layout[1].index((j,a)) if layout else 2*j+(a>0)
   x=a*(W/2-.612);y=.323+(j+.5)*L
   k.inc('bunks');k.inc('desks')
   # Each sleeping place includes its own desk, storage, ladder, light and guard rails.
   k.stop(x,y,1.046,L-.018)
   for side in (-1,1):
    for end in (-1,1):
     k.b(x+side*.484,y+end*(L*.5-.046),.0,.051,.052,2.261,frame,METAL)
    k.b(x+side*.48,y,1.756,.06,L-.035,.132,frame,METAL)
   k.b(x,y,1.803,.935,L-.099,.097,oak,WOOD)
   k.b(x,y,1.902,.926,L-.141,.096,'e7e2d2',CLOTH)
   k.b(x,y-L*.5+.308,1.998,.71,.349,.103,('edece3','d4dfdf')[person%2],CLOTH)
   k.b(x,y+.192,1.995,.93,L-.63,.057,COLORS[(seed*3+person)%10],CLOTH,tag=91+person)
   for m in (0,1):
    k.b(x,y+L*.5-.29,2.053+.068*m,.843,.357,.066,COLORS[(seed*3+person+2)%10],CLOTH)
   for t in (-1,1):
    k.b(x,y+t*(L*.5-.046),2.22,.99,.05,.049,frame,METAL)
    k.b(x,y+t*(L*.5-.046),1.74,1.,.038,.068,frame,METAL)
   side=x-a*.493
   for h in (2.11,2.282):k.bar((side,y-L*.5+.06,h),(side,y+L*.5-.588,h),.032,frame)
   for t in (-.91,-.57,-.16,.36):k.post(side,y+t*(L*.5-.093),1.884,.017,.398,frame)
   # Bed access does not intrude into the walkable centre.
   fy=y+L/2-.314
   for l in (-1,1):
    k.bar((side-a*.102,fy+l*.176,.01),(side,fy+l*.176,2.238),.034,frame)
   for h in np.arange(.257,1.872,.286):k.bar((side-a*(.102-h*.045),fy-.18,h),(side-a*(.102-h*.045),fy+.18,h),.035,frame)
   k.b(x+a*.217,y-.074,.744,.648,L-.167,.059,oak,WOOD)
   k.b(x+.233*a,y+L*.5-.378,.0,.576,.573,1.709,oak,WOOD)
   k.b(x-a*.056,y+L*.5-.378,.076,.031,.521,1.566,'cda67e',WOOD)
   k.b(x-a*.101,y+L*.5-.558,.828,.034,.021,.18,EDGE,METAL)
   k.b(x+.427*a,y-.292,1.27,.255,1.31,.039,oak,WOOD)
   k.b(x+.5*a,y-.29,.806,.066,1.306,.464,'d9c9a8',WOOD)
   k.b(x+.183*a,y-L*.5+.227,.089,.562,.347,.639,oak,WOOD)
   for h in (.18,.366,.559):
    k.b(x-.105*a,y-L*.5+.227,h,.036,.296,.159,'c8a277',WOOD)
    k.b(x-.123*a,y-L*.5+.227,h+.08,.028,.075,.024,'685748',METAL)
   k.b(x+.375*a,y-.17,1.239,.076,.495,.026,'fff2c6',LIGHT)
   if (person+seed)%3!=0:monitor(k,x+.232*a,y-.156,.804,-a*pi/2,(person+seed)%4==1)
   else:
    k.b(x+.147*a,y-.202,.806,.299,.382,.024,'e8e1ca',CLOTH,.15)
    k.post(x+.31*a,y-.58,.807,.042,.18,'77969f')
   studybits(k,x,y,a,person+seed)
   bookrow(k,x+.413*a,y-.517,1.293,.512,seed+person,-a*pi/2)
   k.b(x+.382*a,y+.104,1.294,.159,.271,.216,('879e9f','c1ae86')[person%2],CLOTH)
   chair(k,a*(W/2-1.148),y-.152,-a*pi/2,COLORS[(person+seed+1)%8])
 for y in (1.6,D-1.65):light(k,0,y,H-.14,1.214,.253)
 for j in range(5):k.b(0,(j+1)*D/6,H-.16,.031,.024,.021,'a2aaa5',METAL)
 k.b(0,D-.39,H-.69,1.32,.358,.422,'e2e2d9',PAINT)
 k.b(0,D-.575,H-.606,1.152,.026,.054,'4b5858',METAL)
 k.b(.443,D-.58,H-.459,.107,.024,.032,'99dcdf',LIGHT)
 k.post(.071,D*.493,H-.47,.031,.343,IVORY)
 k.post(.071,D*.493,H-.526,.129,.121,IVORY)
 for j in range(3):
  t=j*tau/3+.32
  k.b(.071+.386*cos(t),D*.493+.386*sin(t),H-.546,.674,.116,.021,IVORY,PAINT,t)
 rx=0 if grad else 1.136
 k.b(rx,D-.29,.116,.83,.299,.535,'dde0db',METAL)
 for j in range(13):k.b(rx-.39+j*.065,D-.45,.144,.047,.033,.474,'e9e7e0',METAL)
 k.stop(rx,D-.28,.872,.37)
 return k

def balconyBay(k,W,D,H,seed):
 # Central walk-through glazing with a side-hinged leaf opening into the loggia.
 j=.573;side=1.096;fy=D-.053;color='e8e9e4'
 for a in(-1,1):
  x=a*1.109
  k.b(a*(W*.25+.846),D,0,W*.5-1.687,.186,H-.11,'ede9df',WALL)
  k.b(x,D,0,1.126,.193,.779,WALLC,WALL)
  k.stop(a*(W*.25+j*.5),D,W*.5-j,.202)
  window(k,x,fy,.793,side,1.79,True)
  for i in range(3):k.b(x,fy+.119,.929+i*.145,1.07,.027,.02,'82908b',METAL)
  for n in range(2):k.b(x+(n-.5)*.931,fy+.12,.768,.026,.026,.588,EDGE,METAL)
  k.b(a*j,fy-.04,.01,.066,.12,2.644,color,METAL)
  for n in range(5):
   k.b(a*(1.582+.043*n),fy-.202+(.021 if n%2 else -.018),.631,.069,.054,2.078,('355a80','456c95','44678e')[n%3],CLOTH)
 k.b(0,D,2.617,W,.174,H-2.698,WALLC,WALL)
 k.b(0,fy-.056,2.222,1.168,.119,.055,color,METAL);k.b(0,fy,2.282,1.092,.036,.319,GLASSC,GLAZE)
 k.b(0,fy,2.562,1.173,.12,.065,color,METAL)
 # Extend the curtain rod to the full bay. No fabric over the opening.
 k.bar((-1.921,D-.253,2.756),(1.921,D-.253,2.756),.031,EDGE)
 k.b(.559,D+.443,0,.068,.898,.687,'e1dfd7',PAINT)
 k.b(.559,D+.443,.696,.034,.901,1.457,GLASSC,GLAZE)
 for i in (0,1):k.b(.559,D+.884*i,.066,.069,.057,2.094,color,METAL)
 for z in (.077,.658,2.142):k.b(.557,D+.441,z,.071,.922,.065,color,METAL)
 k.b(.497,D+.791,.975,.133,.033,.066,FRAME,METAL)
 k.stop(.551,D+.443,.104,.891)
 k.b(0,D,.005,1.121,.25,.024,'a6aca6',STONE)
 k.b(0,D+.63,-.173,W,1.295,.174,'c3b5a9',TILE)
 k.b(0,D+.64,H-.177,W,1.32,.161,'d1cebe',PLASTER)
 k.b(0,D+1.231,.011,W,.146,.23,'ada797',STONE)
 for a in(-1,1):
  k.b(a*(W*.5-.05),D+.621,0,.097,1.272,H-.131,'b75f48',WALL)
  k.b(a*(W*.5-.158),D+1.176,.004,.213,.22,H-.156,'ac533f',WALL)
  k.stop(a*(W*.5-.08),D+.621,.178,1.278)
  k.b(a*1.11,D+.51,H-.488,.034,.031,.332,EDGE,METAL)
 k.bar((-1.844,D+.51,H-.522),(1.844,D+.51,H-.522),.036,'a6afb4',STEEL)
 for i in range(28):
  x=(i-13.5)*.135
  k.b(x,D+1.192,.214,.018,.031,1.01,'455d63',METAL)
 for z in (.284,.944,1.176):
  k.b(0,D+1.2,z,W-.228,.068,.061,'435a5e',METAL)
 k.stop(0,D+1.239,W,.119)
 k.post(-1.668,D+.939,.002,.092,.016,'454947',METAL)
 if seed%3:
  for i in range(2):
   x=-1.38+i*.239
   for s in(-1,1):k.bar((x,D+.545,H-.61),(x+s*.191,D+.545,H-.796),.009,EDGE)
   k.bar((x-.19,D+.545,H-.796),(x+.19,D+.545,H-.796),.008,EDGE)
   k.bar((x,D+.545,H-.626),(x,D+.508,H-.494),.011,EDGE)
   if (i+seed)%3==2:k.b(x,D+.539,H-1.464,.351,.035,.746,('93aaba','d6d4c6','709296')[seed%3],CLOTH,.037)
def studybits(k,x,y,a,seed):
 # Personal shelf items stay within the footprint of the built-in desk.
 r=-a*pi/2;ink=('385565','794a39','545768','366a6c')[seed%4]
 k.b(x+.171*a,y-.69,.807,.219,.306,.023,ink,CLOTH,.028*a)
 k.b(x+.171*a,y-.696,.831,.211,.302,.022,'e2ddcd',CLOTH,.028*a)
 k.b(x+.178*a,y-.682,.849,.204,.292,.012,ink,CLOTH,.028*a)
 k.b(x+.171*a,y-.681,.861,.104,.153,.004,'dbd3b9',PAINT)
 k.bar((x+.09*a,y-.789,.875),(x+.24*a,y-.679,.875),.012,'274351',PAINT)
 k.post(x+.353*a,y+.251,.807,.044,.125,ink,TILE)
 k.post(x+.353*a,y+.251,.93,.038,.004,'2a2420',PAINT)
 for s in(-1,1):k.bar((x+.35*a,y+.284,.868+s*.031),(x+.35*a,y+.318,.868+s*.031),.009,ink)
 k.bar((x+.35*a,y+.318,.836),(x+.35*a,y+.318,.9),.009,ink)
 k.b(x+.446*a,y-.682,1.044,.048,.218,.092,'e4e1d4',PAINT)
 for t in(-1,1):
  for m in(-1,1):k.b(x+.417*a,y-.682+t*.047+m*.014,1.087,.012,.009,.021,'494643',PAINT)
 if seed%4==1:
  k.b(x+.288*a,y-.827,1.336,.089,.144,.206,'d1cbaa',CLOTH)
 if seed%3==1:
  k.b(x-.204*a,y+.113,.012,.189,.387,.436,'283d49',METAL)
  k.b(x-.303*a,y+.114,.047,.016,.263,.322,'192338',PAINT)
  k.b(x-.317*a,y+.237,.36,.018,.027,.034,'8fdef6',LIGHT)
 if seed%4 in(1,2):
  for i in range(3):
   k.b(x+.411*a,y+.111,1.534+.024*i,.169,.247,.024,('997655','d4c7ae','395c79')[i],CLOTH,.062*i)
 k.post(x+.326*a,y-.873,.808,.042,.124,'d4d3c7',TILE)
 for j in range(3):
  k.bar((x+.326*a,y-.873,.863),(x+(.352-.024*j)*a,y-.901+.025*j,1.016+.022*cos(j)),.013,(ink,'2c3538','437690')[j])

