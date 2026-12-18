from walk import World
from relief import terrain
import json
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
out=Path('publish')
model=json.loads(Path('footprints.json').read_text('utf8'))
im=Image.new('RGB',(1800,1130),'#f6f6f0');d=ImageDraw.Draw(im)
dark='#153e42';green='#247664';ochre='#905321';sea='#29596b'
def txt(x,y,t,n=28,fill=dark,anchor='lm',bold=True):
 font=ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',n)
 d.text((x,y),t,font=font,fill=fill,anchor=anchor)
def xx(x):return round(95+(x-278)*9.4)
def yy(y):return round(480-y*7.8)
def pt(p):return xx(p[0]),yy(p[1])
def block(a,b,c,e,co):d.rectangle([xx(a),yy(e),xx(c),yy(b)],co)
def dim(x,y,Y,t):
 a,b=pt((x,y));c,e=pt((x,Y));d.line([a,b,c,e],ochre,4)
 for k in (b,e):d.line([a-12,k,a+12,k],ochre,5)
 r=(b+e)//2;d.rounded_rectangle((a-64,r-26,a+64,r+26),9,'#fff7e4')
 txt(a,r,t,23,ochre,'mm')
txt(88,65,'研一、研二楼间的步行空间',49)
txt(1720,72,'唐岛湾校区    /    模型尺寸示意',28,green,'rm')
txt(88,132,'楼栋轮廓依据公开地图和现场反馈调整。坡道的走向、高差及器械排列为估算。',28,dark,'lm',False)
block(278,-38,450,36,'#dfebd9')
block(278,-4.4,450,7.5,'#cec9bb')
block(278,-1.9,450,5.3,'#82959c')
for x in (305,355,414):
 block(x-1.7,-20,x+1.7,-4,'#bcb7ac');block(x-1.7,7,x+1.7,13,'#bcb7ac')
block(358,-14,410,-4.1,'#bc9174')
for x,y,k in model['machines']:
 if y<0:block(x-1.43,y-1.71,x+1.43,y+1.71,green)
for q in model['buildings']:
 if 289<min(a[0]for a in q)<295 and -48<min(a[1]for a in q)<13:d.polygon([(xx(a[0]),max(199,yy(a[1])))for a in q],sea)
d.rectangle([0,155,1799,198],'#f6f6f0');d.rectangle([0,776,1799,1129],'#f6f6f0')
for y,t in [(24,'研二楼'),(-29,'研一楼')]:txt(xx(343),yy(y),t,33,'white','mm')
txt(xx(384),yy(-18.5),'健身区  ·  28 件',23,green,'mm')
dim(315,-21.44,14.75,'36.2 米');dim(425,-11.34,10.73,'22.1 米')
txt(xx(370),yy(1.7),'←  从东侧进入，沿坡向西走',25,'white','mm')
txt(86,824,'沿路中心线的高差',32)
txt(1715,824,'竖向放大    /    东西两端地面为 0 米',24,green,'rm')
p=[(xx(x),round(1002-66*terrain(x,1.7))) for x in range(278,451)]
d.polygon(p+[(xx(450),1004),(xx(278),1004)],'#cee0d2')
d.line(p,green,6)
for x,t in [(289,'西侧'),(319,'平台西端'),(410,'平台东端'),(444,'东侧')]:
 a=xx(x);b=round(1002-66*terrain(x,1.7))
 d.line([a,b,a,1018],green,2);d.ellipse((a-7,b-7,a+7,b+7),green)
 txt(a,1047,t,25,dark,'mm')
txt(xx(364),952,'平台约高 1.55 米',30,green,'mm')
txt(1715,1104,'© OpenStreetMap contributors   /   ODbL     ·     校园模型推定值，仅用于漫游',19,dark,'rm',False)
im.save(out/'唐岛湾·生活区精修版研楼高差.png')
im.thumbnail((900,565));im.save('section.png')


