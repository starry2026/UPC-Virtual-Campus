# Geographic outlines for context. Individual towers are visual estimates within their plots.
plots={};outside=[]
for e in sv.d['geometry']['elements']:
 t=e.get('tags',{});n=t.get('name')
 if not n:continue
 q=sv.pt(sv.xy(e))
 if t.get('landuse') and n!='求索园':plots[n]=Polygon(q).buffer(0)
 if n=='岔河':stream=q
 if n in ('江山南路','珠江路','长江西路','金沙江路','太行山路'):outside.append((n,q))
group('岔河 · 河堤')
river=Polygon(stream).buffer(0).intersection(rect(-1170,-211,900,1380))
if river.geom_type!='Polygon':river=max(river.geoms,key=lambda p:p.area)
for dr,col0,h0 in [(6.1,'869b5e',.028),(2.9,'b4ac90',.047),(0,'427e83',.062)]:
 b0=river.buffer(dr)
 if b0.geom_type=='Polygon':roofpoly(b0,h0,col0,14)
cityplan=[];obstacles=[river]
def block(name,x,y,w,d,fl,r=0,style=0):
 h=fl*(3.12 if style!=2 else 3.94);pt0,B=local(x,y,r)
 footprint=affinity.rotate(rect(x-w*.5,y-d*.5,x+w*.5,y+d*.5),degrees(r))
 if footprint.intersection(sv.site).area>1:raise ValueError((name,x,y))
 cityplan.append([name,list(footprint.exterior.coords),round(h,1)])
 obstacles.append(footprint.buffer(1.56))
 cream=['ded2b4','c6c8be','c5d0cf','dbc5ae'][style];window=['526476','586372','31627d','625e5c'][style]
 B(0,0,-.3,w,d,h+.3,window,3)
 for side in [-1,1]:
  B(side*(w/2-.98),0,0,2.51,d+.54,h+1.67,cream,15)
  for off in [-.36,0,.36]:
   B(side*(w*.5+.32),d*off,.7,.19,1.68,h-1,window,3)
  for i in range(fl):
   B(0,side*(d*.5+.13),i*h/fl,w,.46,.51 if style==2 else 1.01,cream,15)
  if style==2:
   for u in np.arange(-w*.5+1.84,w*.5,3.28):B(u,side*(d*.5+.25),.17,.24,.86,h+1,'ccd7da',27)
  else:
   for u in np.linspace(-w*.5+5,w*.5-5,max(3,int(w/6.4))):
    B(u,side*(d*.5+.34),0,1.64,1.08,h+.97,cream,15)
   for u in [-w*.254,w*.254]:
    B(u,side*(d*.5+.65),0,5.72,1.7,h+1.2,'516576',3)
    for k in range(fl):B(u,side*(d*.5+1.62),h*k/fl,5.94,.4,.63,cream,15)
 B(0,0,h,w+1.22,d+1.58,1.14,cream)
 B(0,0,h+1.14,w-1.2,d-.7,.23,'78878c')
 B(-w*.18,.2,h+1.22,w*.28,d*.61,3.18,cream)
 if style==2:B(0,-d*.5,h+1.15,w*.91,.56,2.42,'456172',3)
def neighborhood(name,arr,style):
 group('校外 · '+name)
 b=plots.get(name)
 if b is not None:
  roofpoly(b,.019,'9ba780',4)
  for off in (3,):
   inner=b.buffer(-off)
   if inner.geom_type=='Polygon':
    for x,y in zip(inner.exterior.coords,list(inner.exterior.coords)[1:]):rib(x,y,.039,3.72,.035,'c1baa7')
 for t0 in arr:block(name,*t0,style=style)
neighborhood('龙城御苑',[(550,-124,47,18,20,.02),(630,-123,53,17,22,.02),(551,-69,44,16,24,.02),(630,-67,48,18,23,.02),(584,-23,52,16,18,-.02)],0)
neighborhood('华裕唐城',[(529,39,46,16,19,.01),(598,43,49,17,25,.01),(669,41,42,15,29,.02),(738,28,48,19,26,.04),(802,26,42,16,25,.02),(756,93,45,18,21,.02)],1)
neighborhood('名嘉城',[(565+86*i,756+92*j+12*i,49,17,18+(i+3*j)%6,.06)for j in range(2)for i in range(3)],3)
neighborhood('康大凤凰国际',[(-146,939,42,15,23,-.18),(-72,923,45,16,24,-.18),(14,909,48,16,25,-.18),(-122,990,39,16,24,-.23),(47,961,43,15,23,-.24),(-95,1044,37,16,25,-.27),(-24,1027,46,17,24,-.26),(57,1008,48,14,22,-.24)],1)
neighborhood('江山瑞城',[(-89+77*i,1155+69*j,43,17,21+(j+2*i)%6,-.12)for j in range(2)for i in range(3)],0)
neighborhood('中电光谷青岛海洋科技园',[(-890,181,42,31,19,.16),(-950,201,41,36,12,.16),(-1008,221,38,26,8,.16),(-1059,254,39,22,9,.16),(-962,238,42,24,6,.16),(-1062,299,44,25,7,.16),(-1057,343,43,25,9,.16)],2)
neighborhood('唐岛金湾',[(-913,-98,34,31,31,.14),(-963,-104,35,31,30,.14),(-870,-39,39,27,12,.13),(-947,-27,51,23,11,.14),(-1022,-57,42,19,23,.15),(-1094,-86,49,20,25,.14),(-1170,-108,42,19,22,.18)],2)
neighborhood('西侧住宅背景',[(-702+66*i,320+64*j,41,16,18+j%4,-.08)for i in range(2)for j in range(6)],1)
neighborhood('长江西路沿线',[(xx,864+67*j-(i*8),49,19,17+(i*2+j)%10,-.09)for i,xx in enumerate([-477,-295,-225])for j in range(2)],0)
neighborhood('北侧城市背景',[(183+i*81,1085+62*j-19*i,47,19,21+(i*3+j)%7,-.09)for j in range(3)for i in range(5)],1)
group('海上嘉年华 · 摩天轮')
# Outline of a regional landmark in the western coastal panorama.
parkState=random.getstate()
exec(compile(Path('seafront.py').read_text('utf-8-sig'),'seafront.py','exec'))
random.setstate(parkState)
def ringpt(a,r,off=0):return (wx+cos(a)*r*.46+off*.888,wy+cos(a)*r*.888-off*.46,36.5+sin(a)*r)
for k in range(72):
 a=k*tau/72;b=(k+1)*tau/72
 for s0 in [-1,1]:
  for rr in (28.8,30.55):tube(ringpt(a,rr,s0),ringpt(b,rr,s0),.158,'f8f4eb',27,6)
  tube(ringpt(a,28.8,s0),ringpt(b,30.55,s0),.115,ivory,27,5)
  if k%2==0:tube(ringpt(a,2,s0*2),ringpt(a+.09*s0,29.4,s0),.083,stone,27,5)
 if k%2==0:
  u,v,h0=ringpt(a,31)
  cyl(u,v,h0-1.71,1.13,1.88,'3f6578',3,8);cyl(u,v,h0+.12,1.16,.35,'de694d',0,8)
for a in (0,pi):
 for s0 in [-1,1]:tube((*ringpt(a,15,s0*7)[:2],0),ringpt(0,0,s0*2),.76,stone,27,10)
tube(ringpt(0,0,-4),ringpt(0,0,4),2.22,stone,27,16)
citymask=unary_union(obstacles);prepare(citymask)


