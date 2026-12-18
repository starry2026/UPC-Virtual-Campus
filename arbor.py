# Procedural twig atlas and branching mesh. Independent of campus layout RNG.
def grow():
 from PIL import ImageDraw
 r=random.Random(320623)
 U=r.uniform
 # Four different botanical sprays. RGB is premultiplied on a transparent black background.
 S=768
 atlasLeaf=Image.new('RGBA',(2*S,2*S))
 for c0 in range(4):
  a0=Image.new('RGBA',(S,S));pen=ImageDraw.Draw(a0)
  pine=c0==3
  def line(x,y,a,l,wd):
   p=x+l*cos(a),y+l*sin(a)
   pen.line((x,y,*p),(69,64,39,255) if wd>3 else (87,100,42,255),width=wd)
   return p
  def leaf(x,y,a,size,q):
   d=cos(a),sin(a)
   w=size*(U(.14,.23) if pine else U(.33,.51))
   def uv(t,b):return (x+t*size*d[0]-b*w*d[1],y+t*size*d[1]+b*w*d[0])
   tone=[(87,129,48),(104,141,57),(69,115,56),(54,98,69)][c0]
   def col(v):return tuple(int(min(247,max(0,m*q*v))) for m in tone)+(255,)
   for j in (-1,1):
    pen.polygon([uv(t,j*b) for t,b in [(0,0),(.22,.62),(.47,.83),(.72,.68),(1,0)]],fill=col(1.08 if j==1 else .86))
   pen.line((uv(.03,0),uv(.92,0)),fill=col(1.28),width=1)
  for h in range(9 if not pine else 13):
   a=-pi*.5+U(-1.17,1.17)
   x=384;y=550 if not pine else 617
   R=U(241,346) if not pine else U(270,367)
   if h==0:a=-pi/2;R=415
   for k in range(6):
    a+=U(-.17,.17);x,y=line(x,y,a,R/6,max(1,7-k))
    for side in [-1,1]:
     b=a+side*U(.48,1.31);d=U(56,126)*(1-k*.055)
     xx,yy=x,y
     for t in range(4):
      xx,yy=line(xx,yy,b,d/4,2)
      for u in (-1,1):
       ang=b+u*U(.37,1.32)
       leaf(xx,yy,ang,U(27,54) if not pine else U(23,49),U(.63,1.22)*(.88+.18*k/5))
     leaf(xx,yy,b,42,U(.84,1.26))
  atlasLeaf.paste(a0,(c0%2*S,c0//2*S))
 atlasLeaf.save('data/tree.png')
 def twig(x,y,z,H,R,theta,tilt,tone,kind):
  # Unit axes of a leaf cluster in the local branch frame
  u=V([-sin(theta),cos(theta),0])*R
  v=V([cos(theta)*sin(tilt),sin(theta)*sin(tilt),cos(tilt)])*H
  p=V([x,y,z])+.38*v
  q=kind%2*.5;w=kind//2*.5
  photo([p-u+v,p+u+v,p+u-v,p-u-v],[(q+.002,w+.002),(q+.498,w+.002),(q+.498,w+.498),(q+.002,w+.498)],24)
  for j in range(-6,0):verts[j]=(*verts[j][:8],tone,24)
 # Bark, root buttresses, tapering leader, secondary and terminal branches.
 bark='5c4938'
 tube((0,0,-.021),(.003,-.002,.287),.021,bark,36,11,.0145)
 tube((.003,-.002,.287),(-.012,.005,.548),.015,'64503e',36,8,.0087)
 tube((-.012,.005,.548),(.009,.009,.877),.009,'6b5544',36,7,.002)
 for j in range(6):
  a=j*2.4
  tube((.001,0,.078),(.045*cos(a),.045*sin(a),-.005),.011,bark,36,5,.0041)
 for j in range(18):
  a=j*2.39996+U(-.24,.24)
  height=.265+j*.03
  reach=(.208-.079*(j/17)**2)*U(.78,1.16)
  start=V([-.008,.002,height])
  end=V([reach*cos(a),reach*sin(a),height+U(.114,.196)*(1.-j*.017)])
  joint=start*.51+end*.49+V([.012*sin(a),-.012*cos(a),-.024])
  tube(start,joint,.008*(1-j*.028),bark,36,6,.004)
  tube(joint,end,.0043,'715b47',36,5,.0012)
  for side in (-1,0,1):
   b=a+side*U(.64,1.37)
   tip=(joint*.34+end*.66 if side else end)+V([.063*cos(b),.063*sin(b),U(.018,.074)])
   tube(joint if side else end,tip,.0026,'69563f',36,4,.0006)
   for k in range(3):
    tilt=U(.13,2.02);h=U(.11,.17)*(1.-.23*j/18)
    twig(*tip,h,h*U(.82,1.15),b+(k-1)*1.51+U(-.42,.42),tilt,U(.78,1.02)*(.85+.21*j/17),r.randrange(3))
   twig(*(joint*.55+tip*.45),.164,.145,b+1,U(.28,1.47),.71+U(0,.17),r.randrange(3))
grow()

