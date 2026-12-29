"""Main gym. The venue sheet gives 56.6 × 36.6 m and 5,600 seats.
Tier distribution and portal aisles are designed for the walkthrough.
"""
from roomtypes import *

def arena(k,p,L,D,H):
 Y=D/2
 def stand(a,front,dy,banks,qty,step,tag,colour):
  sec=Kit();wid=qty*.49;gap=.966;inner=1.968
  edge=inner+banks*wid+(banks-1)*gap
  for s in (-1,1):
   for j in range(20):
    z=.318*(j+1);v=front+(j+.5)*step
    centre=s*(edge+inner)/2
    sec.b(centre,v,.029,edge-inner,step+.002,z-.187,'a9abad',STONE)
    sec.b(centre,v+step*.247,z-.18,edge-inner,step*.502,.18,'989c99',STONE)
    for i in range(banks):
     u=s*(inner+wid*.5+i*(wid+gap));scol='e3d6b4' if (j%9==0 and i>0 or (j>12 and i in(0,4))) else colour[(j//5+i)%2]
     for m in range(qty):
      x=u+(m-qty/2+.5)*.49
      sec.b(x,v,z+.302,.469,.371,.112,scol,PAINT)
      sec.b(x,v+.171,z+.355,.451,.059,.379,scol,PAINT)
     sec.b(u,v,z+.041,wid-.055,.155,.289,'44525a',METAL)
     sec.inc('seats',qty)
   for i in range(banks):
    u=s*(inner+wid*.5+i*(wid+gap))
    sec.stop(u,front+10*step,wid,20*step)
    if i:
     ri=inner+wid*i+gap*(i-1)
     for j in range(40):
      h=(j+1)*.159;v=front+(j+.5)*step*.5
      u=s*(ri+gap*.5)
      sec.b(u,v,.027,gap,step*.5+.002,h-.026,'95918d',STONE)
      sec.b(u,v-step*.205,h,.881,.057,.012,'ecd9a5',PAINT)
      if j%4==0:sec.b(u,v-.168,h-.103,.17,.028,.043,'ffd778',LIGHT)
      x=u*cos(a)-v*sin(a);y=u*sin(a)+v*cos(a)
      w,b=(gap,step*.5)if abs(cos(a))>.5 else(step*.5,gap)
      p['risers'].append([x-w/2,y-b/2,x+w/2,y+b/2,h])
   for x in (s*inner,s*edge):
    sec.bar((x,front,1.),(x,front+20*step,7.364),.071,FRAME)
    for j in range(21):sec.post(x,front+step*j,.318*j,.019,1.02,FRAME)
   sec.b(s*(edge+inner)/2,front+step*20,.011,edge-inner+.12,.251,7.25,'697b85',METAL)
   sec.stop(s*(edge+inner)/2,front+step*20,edge-inner+.196,.241)
   sec.tag(s*9.347,front+step*20-.163,6.961,3.341,.611,tag,'315477')
   sec.b(s*(edge+inner)/2,front+step*20-.149,7.301,edge-inner,.259,.118,'64a1ab',METAL)
  k.add(sec,0,Y,0,a)
 p['risers']=[]
 for i in range(4):
  stand(i*pi/2,18.3 if not i%2 else 28.3,0.,5,9 if not i%2 else 5,.879 if not i%2 else .686,['北看台','西看台','南看台','东看台'][i],('29678e','3a85a3')if i!=1 else ('964533','c76547'))
 assert k.count['seats']==5600
 for i in range(4):
  t=Kit();t.b(0,-2.003,8.197,4.341,.173,2.787,'1f2b32',METAL)
  t.b(0,-2.109,8.415,4.122,.092,2.292,'192f40',SCREEN)
  t.sign(0,-2.165,10.285,2.827,.219,'中国石油大学（华东）',CHALK)
  t.sign(0,-2.166,9.694,1.436,.333,'10 : 00','f6bf70')
  t.sign(0,-2.161,8.991,3.716,.784,'00     00',CHALK)
  k.add(t,0,Y,0,i*pi/2)
  a=.25*pi+i*.5*pi
  k.bar((2.86*cos(a),Y+2.86*sin(a),10.754),(6.323*cos(a),Y+6.323*sin(a),H-.381),.048,FRAME)
 for j in range(-5,6):
  x=7.009*j
  for z in (H-.994,H-2.649):k.b(x,Y,z,.196,D-.334,.165,'d9e0e0',STEEL)
  for n in range(22):
   y=.214+n*(D-.428)/22
   k.bar((x,y,H-.903),(x,y+(D-.428)/44,H-2.566),.143,'ccd3d6',METAL)
   k.bar((x,y+(D-.428)/44,H-2.566),(x,y+(D-.428)/22,H-.903),.143,'ccd3d6',METAL)
   if n%3==2:k.post(x,y,H-2.767,.267,.133,'ffe5b1',LIGHT)
 for s in (-1,1):
  for j in range(28):
   ang=-1.247+(j+.5)*2.494/28
   k.b(s*(12.426-6.746*cos(ang)),Y+6.746*sin(ang),.045,.609,.073,.006,'eee6d5',PAINT,pi/2-s*ang)
  k.b(s*13.68,Y+6.39,.044,1.31,.072,.008,CHALK,PAINT)
  for j in range(38):
   a=2*pi*j/38
   k.b(s*8.219+1.781*cos(a),Y+1.781*sin(a),.047,.31,.058,.011,CHALK,PAINT,a+pi/2)
 k.name='gym'

