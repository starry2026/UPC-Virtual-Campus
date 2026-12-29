"""The bent footprints of halls 1-3, with independently oriented rooms.
The spine runs north-south. Along both returns, door labels and furniture
rotate with their threshold. Branch lengths are tied to the two survey doors.
"""
from campus_spaces import *
from residence_interiors import residence,profile,CN,laundry

def courtyard(api,j):
 b=api.b;bid=b['id'];H=b['h']
 doors=sorted(api.doors,key=lambda e:e['world'][1])
 # Local +X faces north, +Y faces west. The door on each wing determines
 # where its central corridor actually meets the marked west elevation.
 b['base'][0]={27:-114.47,28:-113.01,31:-113.31}[bid]
 b['base'][1]=sum(e['world'][1] for e in doors)/2
 b['base'][3]=pi/2
 (south,leg1),(north,leg2)=[api.orientation(b,e)[:2] for e in doors]
 A=1.382;D=7.128;end=D+A
 L0=south-end;R0=north+A
 deep=max(leg1,leg2)
 core=(L0+R0)*.5+2.23
 na=round((core-2.7-L0)/4.258);nb=round((R0-core-2.7)/4.258)
 # Symmetry of the *room widths* is independent of the asymmetric courtyards.
 # Reserve the turn to the stair at Y=0 on every level.
 w=(R0-L0-5.4)/(na+nb)
 if w<3.93:na-=1;w=(R0-L0-5.4)/(na+nb)
 core=L0+na*w+2.7
 q=Floor(api,j,(north+end+1.67)*2,2*(deep+.49),A,core,-1,D)
 k=q.shell;p=q.p
 p.update(balcony=True,roomDepth=D,frames={},court=True,story=b['name']+' · 围院走廊')
 p['bounds']=[L0-1.31,-end-1.33,north+end+1.32,deep+.51]
 p['outline']=[(L0,-end),(L0,leg1),(south+end,leg1),(south+end,6.18),(north-end,6.18),(north-end,leg2),(north+end,leg2),(north+end,A),(R0,A),(R0,-end)]
 # The three corridor slabs meet exactly and the little courtyard remains open.
 rects=[(L0,-A,R0,A),(south-A,A,south+A,leg1),(north-A,A,north+A,leg2)]
 left=south+end+1.295;right=north-end-1.295;cx=(left+right)*.5
 rects.append((left,A,right,6.16))
 q.slabs(rects,'d6d2c3')
 tint={27:'456c69',28:'366690',31:'8b5743'}[bid]
 def rim(x,y,u,v):
  a=hypot(u-x,v-y);k.stop((x+u)/2,(y+v)/2,abs(u-x)+.144,abs(v-y)+.144)
  k.b((x+u)/2,(y+v)/2,0,abs(u-x)+.127,abs(v-y)+.127,H-.118,'e1ded2',WALL)
  k.b((x+u)/2,(y+v)/2,.043,abs(u-x)+.149,abs(v-y)+.149,.16,tint,STONE)
 def window(x,y,u,v):
  outerwall(k,(x,y),(u,v),H,(),0)
  k.stop((x+u)/2,(y+v)/2,abs(u-x)+.176,abs(v-y)+.176)
 def lamp(x,y,side=False):
  light(k,x,y,H-.176,.314 if side else 1.33,1.33 if side else .314)
  if side:
   for a in (-1,1):k.b(x+a*(A-.121),y,H-.224,.039,3.103,.07,'b3b2ab',STEEL)
 window(L0,-A,L0,A)
 window(R0,A,R0,-A)
 rim(L0,A,south-A,A)
 rim(south+end,A,left,A);rim(right,A,north-end,A)
 rim(left,A,left,6.15);rim(right,A,right,6.15)
 window(left,6.135,right,6.135)
 for x in np.arange(L0+1.68,R0,3.21):lamp(x,0)
 for s in (-1,1):k.b((L0+R0)*.5,s*.973,.001,R0-L0,.054,.005,tint,STONE)
 # Cross-corridor names and room numbers are oriented towards the visitor.
 def bed(x,y,theta,width,slot,side,wash=False):
  i=1+len(p['rooms']);c=cos(theta);s=sin(theta)
  def uv(u,v):return (x+u*c-v*s,y+u*s+v*c)
  if wash:
   name,title='自助洗衣房','洗衣房';kind='laundry'
   ki=q.add(laundry,width,D,H,0,x=x,y=y,r=theta,n=i)
  else:
   props=profile(bid,slot,side,j);kind='dorm';title=CN[props[0]]
   ki=q.add(residence,width,D,H,*props,x=x,y=y,r=theta,n=i)
   name=api.kits[ki].name
  a0,b0=uv(-.5*width,.038);a1,b1=uv(.5*width,D+(1.21 if not wash else 0.))
  q.zone(name,kind,(min(a0,a1),min(b0,b1),max(a0,a1),max(b0,b1)),(*uv(0,.525),-theta,-.083),ki)
  p['frames'][str(i)]=[x,y,theta,width]
  k.serial(*uv(1.05,-.123),1.711,.531,.255,i,theta,tint)
  k.tag(*uv(-1.096,-.128),1.727,.812,.204,title,tint,CHALK,theta)
  k.b(*uv(.807,-.041),2.418,.14,.098,.168,'a97147',WOOD,theta)
  if wash:k.stop(*uv(0,D),.142 if abs(s)>.5 else width,width if abs(s)>.5 else .142)
 for i in range(na):bed(L0+w*(i+.5),-A,pi,w,i,-1)
 for i in range(nb):bed(R0-w*(i+.5),-A,pi,w,i+na,-1)
 for arm,(X,d,e)in enumerate(((south,leg1,doors[0]),(north,leg2,doors[1]))):
  # No blind corridor behind the portal. The end wall closes on upper floors.
  if e['floor']==j:
   q.exit(e,X,d,0,1)
   outerwall(k,(X-A,d),(X+A,d),H,[A],0)
  else:window(X-A,d,X+A,d)
  n=max(3,round((d-A)/4.275))
  w2=(d-A)/n
  if w2<3.921:n-=1;w2=(d-A)/n
  for i in range(n):
   y=A+(i+.5)*w2
   for dir in (-1,1):
    bed(X+A*dir,y,-dir*pi/2,w2,na+nb+arm*11+i,dir,bid==28 and not arm and dir<0 and i==n-1 and not j)
    k.b(X+dir*(A-.414),y,.001,.048,w2,.006,tint,STONE)
  for y in np.arange(A+1.923,d,3.23):lamp(X,y,True)
  way(k,X,A+.247,H,('南翼' if not arm else '北翼')+'   /   '+str(j+1)+'F',tint,0,2.173,2.526)
 # Open study bay overlooking the court and a pass-through reception at ground.
 W=right-left
 for x in (cx-W*.268,cx+W*.268):lamp(x,3.642,True)
 def desk(x,y,w,deep,c='bc8c5d'):
  k.b(x,y,.726,w,deep,.082,c,WOOD);k.stop(x,y,w,deep)
  for tx in (-1,1):k.b(x+tx*(w*.5-.103),y,.006,.069,deep-.098,.72,FRAME,METAL)
 if j:
  desks=max(2,int(W/1.372));unit=(W-.38)/desks
  desk(cx,5.589,W-.38,.866)
  for i in range(desks):
   x=left+.19+(i+.5)*unit
   chair(k,x,4.759,0,tint,.93)
   k.b(x-.185,5.446,.809,.34,.259,.048,'edebd8',CLOTH,.062)
   k.b(x+.339,5.718,.809,.041,.352,.347,'adbfc1',GLAZE)
   if i%2==0:
    k.post(x+.305,5.504,.806,.034,.366,FRAME,METAL)
    k.b(x+.183,5.504,1.171,.341,.149,.089,IVORY,PAINT)
    k.b(x+.183,5.504,1.157,.332,.144,.019,SUN,LIGHT)
  plant(k,left+.53,3.613,.851)
  if W>7:bench(k,right-.468,3.5,2,-pi/2)
  name='内院自习角';kind='quiet'
 else:
  desk(cx+.237,3.992,W*.56,.855)
  k.b(cx+.237,3.609,.022,W*.56,.069,.699,tint,PAINT)
  k.sign(cx+.237,3.564,.412,min(2.33,W*.53),.26,'公寓服务台')
  k.b(cx+.237,3.947,.817,.063,.097,.271,FRAME,STEEL)
  k.b(cx+.237,3.968,1.021,.647,.052,.367,'223137',SCREEN)
  chair(k,cx+.237,4.817,pi,tint,.95)
  if W>6.7:
   plant(k,right-.51,4.621,1.04)
   water(k,left+.24,3.606,pi/2)
  name='围院门厅';kind='desk'
 way(k,cx,2.32,H,name,tint,0,min(3.082,W-.263),2.494)
 q.zone(name,kind,(left+.091,A+.09,right-.091,6.022),(cx,A+.167,0,-.114 if j else -.235))
 return q

