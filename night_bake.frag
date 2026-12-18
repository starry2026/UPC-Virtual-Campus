#version 430
uniform sampler2D stars,regolith,elevation,randT;
uniform vec2 resolution;
uniform vec3 key;
uniform int mode;
out vec4 result;
const float pi=3.14159265;
const float tau=6.28318531;
float hash0(vec2 p){return textureLod(randT,p/512.,0.).r;}
float fbm(vec2 p){
 float weight=.509,sum=0.;
 for(int k=0;k<8;k++){
  sum+=weight*hash0(p);
  p=mat2(1.63,-1.256,1.256,1.63)*p+vec2(2.514,7.552);
  weight*=.491;
 }
 return sum;
}
float turbulence(vec3 p){
 return (fbm(p.xy+vec2(314.,78.))+fbm(p.zy+vec2(177.,111.))+fbm(p.xz+vec2(254.,281.)))/3.;
}
vec2 polar(vec3 d){return vec2(atan(d.x,d.y)/tau+.5,.5-asin(clamp(d.z,-1.,1.))/pi);}
vec3 direction(vec2 uv){
 float h=pi*(.5-uv.y),a=tau*(uv.x-.5);
 return vec3(cos(h)*sin(a),cos(h)*cos(a),sin(h));
}
vec3 moon(vec3 d,vec3 sky){
 vec3 E=normalize(cross(key,vec3(0.,0.,1.))),U=cross(E,key);
 vec2 xy=vec2(dot(d,E),dot(d,U))/sin(radians(4.92));
 xy=mat2(.9888,-.149,.149,.9888)*xy;
 float r=length(xy);
 if(dot(d,key)<.1||r>8.)return sky;
 float halo=.24*exp(-2.58*abs(r-1.))+.132*exp(-.31*r*r)+.43*exp(-18.*abs(r-1.));
 sky+=vec3(.573,.698,.886)*halo;
 if(r>1.014)return sky;
 vec3 n=normalize(vec3(xy,sqrt(max(.001,1.-dot(xy,xy)))));
 vec2 uv=polar(vec3(n.x,n.z,n.y));
 vec3 alb=textureLod(regolith,uv,1.125).rgb;
 vec2 px=1./vec2(textureSize(elevation,0));
 vec2 slope=vec2(textureLod(elevation,uv+vec2(px.x,0.),0.).r-textureLod(elevation,uv-vec2(px.x,0.),0.).r,
                 textureLod(elevation,uv-vec2(0.,px.y),0.).r-textureLod(elevation,uv+vec2(0.,px.y),0.).r);
 vec3 L=normalize(vec3(-.421,.254,.857));
 float lit=dot(n,L);
 float surface=clamp(lit-.12*dot(slope,L.xy),0.,1.);
 float disk=.27+.72*pow(max(.001,surface),.26);
 vec3 color=pow(max(vec3(.0),alb-.341),vec3(1.24))*vec3(2.24,2.183,2.112)+vec3(.183,.21,.229);
 color*=disk;
 color=mix(vec3(.112,.169,.261),color,smoothstep(-.05,.05,lit));
 color+=vec3(.059,.073,.109)*(1.-smoothstep(.0,.077,1.-r));
 return mix(color,sky,smoothstep(.993,1.008,r));
}
vec3 eclipse(vec3 d,vec3 bg){
 vec3 E=normalize(cross(key,vec3(0.,0.,1.))),U=cross(E,key);
 vec2 uv=vec2(dot(d,E),dot(d,U))/sin(radians(13.6));
 float radius=length(uv);
 if(dot(d,key)<0.)return bg;
 float arc=atan(uv.y,uv.x);
 vec2 axis=vec2(cos(arc),sin(arc));
 float distortion=fbm(axis*14.65+4.71*fbm(axis*6.13));
 float plume=fbm(axis*101.3+vec2(.045*radius,distortion));
 float backlight=clamp(.493+.606*dot(axis,vec2(-.732,.696)),.04,1.);
 vec3 corona=mix(vec3(.127,.488,.573),vec3(1.,.512,.19),smoothstep(.33,1.,backlight));
 float dist=abs(radius-1.);
 float penumbra=exp(-dist*(3.7+3.5*plume));
 float ray=exp(-dist*(12.2+18.*distortion));
 vec3 flare=corona*(.29+.71*backlight)*(penumbra*(.19+.238*distortion)+ray*(.164+.405*plume)+exp(-dist*185.)*.813);
 if(radius<1.003){
  vec3 sphere=normalize(vec3(uv,sqrt(max(.0,1.-dot(uv,uv)))));
  vec3 u=normalize(vec3(.27,.93,.237));
  float arc0=dot(sphere,u);
  float cracks=turbulence(sphere*26.9+vec3(3.16*fbm(sphere.xy*8.)));
  float shelf=fbm(vec2(arc0*97.7+7.16*cracks,arc0*4.1));
  vec3 veil=mix(vec3(.012,.025,.041),vec3(.086,.122,.152),clamp((.53*cracks+.64*shelf)*(.286+.811*pow(radius,2.)),0.,1.));
  veil+=vec3(.089,.188,.203)*smoothstep(.656,.87,cracks)*shelf;
  float sliver=pow(max(0.,dot(sphere,normalize(vec3(-.76,.75,-.384)))),13.);
  veil+=sliver*vec3(.638,.296,.157)*(cracks+shelf*.512);
  bg=mix(veil,bg,smoothstep(.998,1.002,radius));
  flare*=.48+.52*smoothstep(.992,1.,radius);
 }
 return bg+flare;
}
void main(){
 vec2 uv=gl_FragCoord.xy/resolution;
 vec3 d=direction(uv);
 bool arrival=mode==10;
 vec3 starsV=textureLod(stars,uv,0.).rgb;
 starsV=pow(clamp(starsV-.002,vec3(.0),vec3(1.)),vec3(.689));
 float zenith=clamp(d.z,.0,1.);
 float horizon=exp(-5.66*zenith);
 float haze=exp(-17.5*zenith);
 vec3 nocturne=arrival?vec3(.012,.024,.043):vec3(.019,.039,.099);
 vec3 glow=arrival?vec3(.148,.334,.372):vec3(.206,.307,.431);
 vec3 warm=arrival?vec3(.343,.263,.207):vec3(.412,.281,.218);
 vec3 sky=nocturne+glow*horizon+warm*haze*.54;
 float airglow=exp(-abs(d.z-.061)*13.7);
 sky+=vec3(.083,.093,.133)*airglow*(.35+.66*fbm(d.xy*3.6));
 sky+=starsV*(arrival?.84:.381)*(.19+.81*smoothstep(.056,.427,zenith));
 sky=arrival?eclipse(d,sky):moon(d,sky);
 // Wispy low cloud layers blur into the coastal horizon. Evaluate on the
 // hemisphere instead of longitude itself so there is no panorama seam.
 vec2 st=d.xy/(.128+zenith);
 st=mat2(.901,.43,-.43,.901)*st;
 float front=fbm(st*vec2(2.57,5.162));
 float body=fbm(st*vec2(4.731,11.73)+vec2(6.427,5.315)*front);
 float density=smoothstep(.36,.79,body*.63+.37*front);
 float forward=pow(max(dot(d,key),.0),9.3);
 vec3 low=mix(nocturne*.7,glow,.312+.387*horizon);
 low+=vec3(.22,.201,.172)*haze+(.041+.16*forward)*vec3(.551,.729,.95)*(1.-body);
 float m=(arrival?.88:.55)*density*exp(-zenith*(arrival?2.2:2.9));
 sky=mix(sky,low,m);
 if(arrival)sky+=vec3(.112,.275,.309)*forward*exp(-6.*zenith)*(.31+.62*body);
 float veil=smoothstep(-.095,.04,d.z);
 sky=mix(mix(vec3(.014,.026,.046),glow*.831,exp(min(.0,d.z)*3.81)),sky,veil);
 float jitter=hash0(gl_FragCoord.xy)-.5;
 result=vec4(clamp(sky+vec3(.0043*jitter),0.,1.),1.);
}
