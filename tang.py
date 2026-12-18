# SW corner from CIE campus services photograph. Two dining levels.
group('10 · 唐岛湾餐厅 · 两层')
def dining():
 sand='e8d9b9';white='f0e5d0';dark='38444a';edge='a49a83'
 def slab(x,y,z,w,d,h,c=sand,m=15):box(x,y,z,w,d,h,c,m)
 def wing(x,y,X,Y,z,h):
  b=rect(x,y,X,Y);solid(b);cover(b,z,5.22,sand,15)
  cover(b.buffer(.13,join_style='mitre'),z+h,.15,white)
  roofpoly(b.buffer(-.34,join_style='mitre'),z+h+.163,'888986')
  for a,b0 in zip(b.exterior.coords,list(b.exterior.coords)[1:]):rib(a,b0,z+h+.14,.24,.32,white,15)
 wing(187,23.4,201.8,85.7,0,12.05)
 wing(201.8,27.3,257.5,85.7,0,10.99)
 # A colonnade set forward from the glazing line. 
 def grid(cx,cy,angle,n,w,z,h):
  p,B=local(cx,cy,angle)
  B(0,0,z,n*w,.16,h,'335164',3)
  for j in range(n+1):
   B((j-n/2)*w,-.12,z,.082,.13,h,'849498',27)
  for a in (.06,.71,1):B(0,-.12,z+a*h-.055,n*w,.13,.085,'9fa6a2',27)
  for j in range(0,n,3):
   B((j-n/2+.54)*w,-.16,z+.9,.041,.075,.55,white,27)
 grid(186.93,54,-pi/2,29,1.67,.19,4.96)
 grid(187,80.3,-pi/2,6,1.56,.81,3.7)
 for y in (30.1,39.4,46.5,53.6,60.7,67.8,75.2):
  slab(186.12,y,0,1.86,.93,5.61)
  slab(186.12,y,.12,1.97,1.04,.43,edge)
 slab(186.12,48.75,5.56,1.84,51.5,6.55)
 slab(185.13,49,5.25,4.52,51,.37,dark,27)
 slab(184.94,49,5.58,4.23,51.17,.092,edge,27)
 for t in range(72):slab(185.14,24+t*.704,5.159,4.4,.071,.1,'625c4e',27)
 for j in range(11):
  y=42+j*3.02
  slab(185.123,y,6.2,.19,1.57,4.81,dark,27)
  grid(184.98,y,-pi/2,1,1.26,6.4,4.38)
  for d in (-1,1):slab(184.99,y+d*.806,6,.5,.23,5.35,white)
  slab(184.965,y,6.13,.56,1.65,.16,edge)
 slab(185.94,26.36,0,2.1,5.96,12.12)
 grid(184.8,26.91,-pi/2,1,1.08,1.04,10.21)
 for j in range(6):slab(184.64,26.91,1.34+j*1.54,.09,1.12,.07,dark,27)
 slab(193.38,23.17,.03,16.93,.58,12.07)
 for y in (29.47,74.13):slab(186,y,5.59,1.98,.6,6.51)
 for k in range(7):
  x=205.81+7.32*k
  grid(x,27.23,0,4,1.68,.62,4.48)
  slab(x,27.14,5.68,7.33,.58,5.13)
  grid(x,26.78,0,1,1.37,6.08,4.07)
  slab(x-3.42,26.81,.13,.8,.96,10.76,white)
 slab(229.63,25.82,5.28,55.5,3.22,.41,dark,27)
 slab(229.63,25.82,5.69,55.8,3.36,.12,white)
 for j in range(8):slab(202.18+7.32*j,24.65,0,.46,.46,5.28,edge)
 for z in (1,6.34):
  for j in range(9):grid(191.2+j*7.31,85.77,pi,4,1.43,z,3.66)
  for j in range(1 if z>4 else 0,8):grid(257.54,31.5+j*7.03,pi/2,4,1.46,z,3.69)
 for x in (215,232,247):
  slab(x,76,11.14,6.2,3.71,1.04,'b6b8b2',27)
  for j in (-1.9,0,1.9):cyl(x+j,76,12.17,.8,.12,dark,27,16)
 # bilingual, raised lettering
 for p,d,z,sz in [((185.18,34.98),(0,-1),7.27,1.24),((193.37,22.85),(1,0),8.45,1.86)]:
  chars('唐岛湾餐厅',p,d,z,sz,'173c74','0b2445',.102)
  cutletter('english',p,d,z-sz*.41,sz*5.59,sz*.264,.069,'244778','20324c',False)

 for x,y,w,d in [(185.1,54.5,4.13,65),(220,23.59,76,7.3),(260,55,5,63)]:pad(x,y,w,d,'c7bba6',.132,28)
 for j in range(3):slab(185.32+j*.21,34.8,.133,2.38-.42*j,7.66,.06*(j+1),'aea591')
 for x in (185,189,193,197):
  if x in (205,210,215,235,240,245):continue
  ball(x,21.32,.435,.361,.361,.36,'aca494',15,10,.01)
 for y in [43,61,72]:
  slab(184.05,y,.135,1.28,3.56,.38,edge)
  for i in (-1,0,1):ball(184,y+i,.84,.68,.84,.65,'516838',4,8,.13)
dining()


exec(compile(Path('upper.py').read_text('utf-8-sig'),'upper.py','exec'))
