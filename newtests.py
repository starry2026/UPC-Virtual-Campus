from pathlib import Path
from walk import *
import json
src=Path('stepscheck.py').read_text('utf-8-sig')
exec(src[src.index('w=World()'):src.index('for speed in')].replace('range(800)','range(1300)'))
start(264.03,22.6)
route=[(264.04,37.9),(260.02,37.9),(260.02,29.32),(253,29.32),(253,33.16),(220,33.16),(196,33.16)]
for xy in route:go(*xy)
assert p.z>5.57
for xy in route[-2::-1]+[(264.03,22.6)]:go(*xy)
assert p.z<.2
print('Roundtrip OK')
for n,(x,y),(a,b) in json.load(open('entrypoints.json',encoding='utf8')):
 d=hypot(x-a,y-b)
 hits=[round(i/10,1) for i in range(21,int(10*d)) if w.surface(x+(a-x)*i/(10*d),y+(b-y)*i/(10*d))>5]
 assert not hits,(n,hits)
 p=Player(w);start(a,b);print(n);go(x+(a-x)*2.12/d,y+(b-y)*2.12/d)
print('Door approaches OK')

