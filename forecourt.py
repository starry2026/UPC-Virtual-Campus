# Street fixtures and planting. Preserve the surrounding random landscaping.
def forecourt():
 state=random.getstate()
 random.seed(1707)
 group('唐岛湾餐厅 · 西门与南廊')
 # clipped hedge outside the window wall with a low stone edging
 def hedge(x,y,w,h):
  box(x,y,.135,w+.13,h+.13,.185,'aaa293',15)
  box(x,y,.32,w,h,.42,'40512c',4)
  for t in np.arange(-w/2+.2,w/2,.42):
   for u in np.arange(-h/2+.16,h/2,.39):
    ball(x+t,y+u,U(.69,.81),.32,.33,.21,pick(['555f2f','546834','637334','603e31']),4,6,.16)
 hedge(184.56,27.3,1.75,5.83)
 hedge(190.67,22.24,8.26,1.01)
 # glass porch behind deep soffit, limestone steps and stainless rails
 for a in (-1,1):
  x=184.73;y=34.8+a*3.76
  for X in (183.94,185.04,186.02):cyl(X,y,.25,.042,.9+.076*(X-184),'a6a299',27,8)
  tube((183.94,y,1.15),(186.17,y,1.33),.048,'c0bdb7',27,9)
  box(185.56,34.8+a*3.01,3.96,2.34,.16,.31,'686253',27)
 for j in range(8):box(185.47,32.29+j*.717,4.12,2.13,.043,.12,'ab8753',27)
 for j in range(3):box(184.22+.42*j,34.8,.18+.057*j,.062,7.44,.027,'cfc6b3',15)
 # Bicycle racks, clear of the door paths along the south wall.
 for x0 in (203.6,223.2,234.3,247.7):
  for j in range(5):
   x=x0+.735*j;y=22.43+.12*sin(x)
   hue=pick(['627b8a','924836','d9b94b','377166','49535b'])
   def p(u,v,w):return (x+u+.16*v,y+v,.14+w)
   for k in (-1,1):
    for i in range(16):
     def rim(a):return p(0,k*.53+.31*cos(a),.32+.31*sin(a))
     tube(rim(i*pi/8),rim((i+1)*pi/8),.023,'252d31',27,5)
     if i%4==0:tube(rim(i*pi/8),p(0,k*.53,.32),.008,'9b9d97',27,4)
   for v,w,V,W in [(-.53,.32,-.16,.84),(-.53,.32,0,.34),(-.16,.84,0,.34),(0,.34,.31,.77),(-.16,.78,.31,.77),(.53,.32,.28,1.04)]:
    tube(p(0,v,w),p(0,V,W),.025,hue,27,6)
   box(*p(0,-.16,.85),.16,.25,.05,'373638',27)
   tube(p(-.24,.28,1.03),p(.24,.28,1.03),.027,'4b565b',27,6)
 for x in (202,209,222,228,233,239,247,254):
  box(x,23.56,.135,1.36,1.2,.13,'988e7f',15)
  box(x,23.56,.27,1.19,1.06,.04,'635442',4)
  tree(x,23.56,U(4.65,5.81),.27)
 group('玉兰苑餐厅 · 南侧入口与花境')
 for a in (-1,1):
  x=-190+a*12.4
  hedge(x,414,11.8,1.72)
  for j in range(31):
   ball(x-5.76+.38*j,413,U(.48,.7),.41,.41,.27,pick(['a13432','ac4635','82403a','84312f']),4,6,.18)
  for d in (-3.1,3.1):tree(x+d,416,U(4.5,6.1))
 # Two flowering borders on the curved planting beds, leaving the axial stair clear.
 group('创造太阳 · 弧形花坛')
 for a in (-1,1):
  for s in (-1,1):
   for k,c in enumerate(['dda62b','9f2d3b','734080']):
    for j in range(29):
     t=.255+j*.0233;r=10.88+.55*k
     ball(a*r*cos(t),s*(1.24 if s<0 else 1)*r*sin(t),U(1.36,1.43),.26,.31,.176,c,4,6,.18)
 random.setstate(state)
forecourt()
