group('停车位 · 铺装、边线与挡轮器')
lots=[]
def parking():
 exclude=unary_union([walls.buffer(1.55),paving.buffer(.03),entryCuts,*areas,rect(-389,528,-315,706),rect(-218,-164,-209,-123),rect(-282,136,-255,190)])
 prepare(exclude)
 # Individual perpendicular bays. Keep every driveway, court and building entry unobstructed.
 for x,y,angle,n in [(-336,518,pi/2,16),(-308,550,3.14159/2,11),(-321,519,pi/2,10),(-432,41,-pi/2,11),(-336,42,-pi/2,10),(-335,-55,-pi/2,14),(-202,-56,-pi/2,8),(264,61,pi,11),(201,6,-pi/2,16),(187,410,pi/2,9),(326,414,pi/2,12),(-210,395,-pi/2,13),(-255,498,-pi/2,8)]:
  # translate along row towards increasing x or y
  for j in range(n):
   X=x+(2.69*j if abs(angle)<2 else 0);Y=y+(2.69*j if abs(angle)>2 else 0)
   if x==201 and abs(X-213.13)<3.4:continue
   C=Point(X,Y);P,B=local(X,Y,angle)
   stall=Polygon([P(u,v)for u,v in [(-2.71,-1.345),(2.71,-1.345),(2.71,1.345),(-2.71,1.345)]])
   if exclude.intersects(stall) or terrain(X,Y)>.02 or not sv.site.contains(stall) or any(stall.intersection(Polygon(q)).area>.01 for q in lots):continue
   if asphalt.distance(stall)>4.8:continue
   lots.append(list(stall.exterior.coords))
   B(-1.02,0,.012,7.45,2.694,.122,'898983',38)
   for d in (-1,1):
    B(0,d*1.334,.135,5.42,.084,.01,'eae5cf')
    B(1.99,d*.69,.135,.144,.53,.122,'454847')
    B(1.99,d*.69,.257,.144,.27,.01,'e5b649')
   B(2.68,0,.138,.086,2.67,.014,'e7e6d7')
   B(-2.67,0,.138,.089,2.67,.014,'eee9dd')
   if (j*7+round(x))%11<5:parked(*P(-.19,0),angle)
parking()
print('bays',len(lots))
treeclear=unary_union([rect(248,11,292,46),*(rect(*q[1:]).buffer(1.4)for q in training),*(Polygon(r).buffer(3.3)for r in lots),rect(286,-20,445,13),rect(153,176,168,214),rect(155,0,265,30),rect(176,20,262,91),rect(-26,138,26,236),rect(-29,237,29,389),rect(30,-65,177,-55),rect(-53,-180,52,-166),rect(224,585,344,654),paving.buffer(.51)])
prepare(treeclear)
trees=[t for t in trees if not contains_xy(treeclear,t[0],t[1]) or 320<t[0]<350 and abs(t[1]+10)<.01]

