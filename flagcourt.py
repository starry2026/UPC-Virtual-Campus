group('国旗广场 · 旗座与旗杆')
def flagplaza():
 for i in range(3):
  box(0,272,.139+i*.105,5.7-i*.54,3.6-i*.48,.106,'b5ab99' if i!=2 else 'cbbfa9',15)
 box(0,272,.47,2.16,1.54,.34,'726e68',15)
 tube((0,272,.79),(0,272,22.36),.143,'a8b0b1',27,14,.065)
 ball(0,272,22.39,.128,.128,.144,'c9b467',27,10)
 tube((.136,272,.89),(.087,272,22.28),.012,'75766a',27,5)
 solid(rect(-1.08,271.21,1.08,272.79))
 group('国旗广场 · 旗面')
 def wave(u,v,o=0):
  return (.07+u*.132,272+sin(u*.265+v*.019)*.15*(u/20+.18)+o,22.14-v*.132-.22*(u/30)**1.61+.056*sin(u*.42))
 for i in range(60):
  for j in range(10):
   face([wave(i/2,2*j+2),wave(i/2+.5,2*j+2),wave(i/2+.5,2*j),wave(i/2,2*j)],'de1c22')
 for u,v,R in [(5,5,3),(10,2,1),(12,4,1),(12,7,1),(10,9,1)]:
  a=-pi/2 if R==3 else atan2(5-v,5-u)
  for s in (-.027,.027):
   for k in range(10):
    def q(i):
     t=a+i*pi/5;rad=R*(.382 if i%2 else 1)
     return wave(u+cos(t)*rad,v+sin(t)*rad,s)
    face([wave(u,v,s),q(k),q(k+1)],'ffe13b')
flagplaza()
