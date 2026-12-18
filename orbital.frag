#version 330
uniform int mode;
uniform vec3 star;
uniform vec2 res;
uniform sampler2D points,galaxy,cloud,rock,gas,frost,grit;
out vec4 color;
const float PI=3.14159265;
float noise(vec2 p){return textureLod(grit,p/512.,0.).r;}
float clouds(vec2 p){
 float w=.51,f=0.;
 for(int j=0;j<7;j++){
  f+=w*noise(p);p=mat2(1.51,-1.33,1.33,1.51)*p+vec2(12.,-38.);w*=.49;
 }
 return f;
}
vec3 sight(float a,float e){
 float x=radians(a),z=radians(e);return vec3(sin(x)*cos(z),cos(x)*cos(z),sin(z));
}
mat3 basis(vec3 p){
 vec3 u=normalize(cross(p,vec3(0,0,1)));return mat3(u,cross(u,p),p);
}
vec2 sphere(vec3 d){return vec2(atan(d.x,d.y)/6.283185+.5,.5-asin(clamp(d.z,-1.,1.))/PI);}
vec3 planet(vec3 bg,vec3 d,vec3 axis,float radius,int body,float tilt){
 mat3 frame=basis(axis);
 vec3 r=d*frame;
 if(r.z<.38)return bg;
 float R=sin(radians(radius));
 vec3 pole=normalize(vec3(-sin(tilt),cos(tilt),-.235));
 vec3 li=star*frame;
 vec3 c=vec3(0,0,1);
 float s=length(r.xy)/R;
 float b=dot(r,c);
 float t=b-sqrt(max(0.,R*R+b*b-1.));
 vec3 n=normalize((r*t-c)/R);
 mat3 coord=mat3(normalize(cross(pole,vec3(0,0,1))),normalize(cross(pole,cross(pole,vec3(0,0,1)))),pole);
 vec3 q=n*coord;
 vec2 uv=sphere(q);
 float inc=dot(n,li);
 float edge=1.-smoothstep(.998,1.002,s);
 vec3 surface;
 vec3 glow=vec3(.55,.75,1.);
 if(body==1){
  // New Horizons camera projection on the visible hemisphere of Charon.
  vec2 disk=vec2(.495,.489)+vec2(n.x,-n.y)*.398;
  vec3 albedo=textureLod(frost,disk,0.).rgb;
  surface=albedo*vec3(.87,1.01,1.14)*(.24+.95*sqrt(max(0.,inc)));
 }else if(body==2){
  vec3 stone=textureLod(rock,uv+vec2(.24,0.),1.).rgb;
  float craters=clouds(n.xy*22.+n.z*7.);
  surface=stone*vec3(1.12,.875,.66)*(.8+.35*craters)*(.23+.94*sqrt(max(0.,inc)));
  glow=vec3(.98,.59,.38);
 }else{
  vec3 band=textureLod(gas,uv+vec2(.197,0.),0.).rgb;
  if(body==4){
   band=pow(band.bgr,vec3(1.28))*vec3(.53,.91,1.28);
   glow=vec3(.26,.84,1.);
  }else{
   band=mix(band,textureLod(rock,uv,1.).ggg,.13)*vec3(1.15,1.,.904);
   glow=vec3(1.,.808,.556);
  }
  surface=band*(.087+.995*pow(max(.001,inc),.496));
  if(body==3){
   float k=-dot(n,pole)/dot(li,pole);
   float ring=length(n+k*li);
   if(k>0.&&ring>1.24&&ring<2.25)surface*=mix(.62,1.,smoothstep(1.23,1.48,abs(ring-1.77)*30.));
  }
 }
 float fres=pow(1.-max(0.,dot(n,-r)),3.);
 surface+=glow*(body==1?.04:.156)*fres*(.5+.5*inc);
 bg+=glow*exp(-max(.0,s-1.)*31.)*(.32+.68*max(inc,0.))*(body==1?.04:.118);
 bg=mix(bg,surface,edge);
 if(body==3){
  float dist=dot(c,pole)/dot(r,pole);
  vec3 v=(dist*r-c)/R;
  float w=length(v);
  if(dist>0.&&w>1.21&&w<2.28&&(s>1.||dist<t)){
   float a=smoothstep(1.21,1.58,w)*(1.-smoothstep(2.22,2.28,w));
   float rays=.54+.22*noise(vec2(w*90.,1))+.18*noise(vec2(w*285.,3))+.12*noise(vec2(w*510.,4));
   a*=1.-.89*(1.-smoothstep(.031,.038,abs(w-1.92)));
   a*=1.-.66*(1.-smoothstep(.006,.012,abs(w-2.158)));
   vec3 tint=mix(vec3(.78,.727,.669),vec3(.99,.862,.665),noise(vec2(w*17.,1)));
   float umbra=length(v-max(0.,dot(-v,li))*(-li));
   bg=mix(bg,tint*mix(.136,1.,smoothstep(.967,1.03,umbra))*rays,a*.94);
  }
 }
 return bg;
}
// @frontier
void main(){
 vec2 uv=gl_FragCoord.xy/res;
 float a=(uv.x-.5)*360.,e=(.5-uv.y)*180.;
 vec3 d=sight(a,e);
 if(mode>=4){color=vec4(frontier(d),1.);return;}
 vec3 g=d*basis(sight(mode==1?80.:mode==2?154.:mode==3?-40.:115.,mode==4?56.:37.));
 vec3 gal=textureLod(galaxy,sphere(g),0.).rgb;
 vec3 sp=textureLod(points,sphere(d),0.).rgb;
 vec3 bg=vec3(.008,.013,.029)+gal*vec3(.46,.49,.58)+pow(max(sp-.006,0.),vec3(.79))*.98;
 float horizon=exp(-max(0.,d.z)*7.);
 float sunangle=acos(clamp(dot(d,star),-1.,1.));
 if(mode==1){
  bg=bg*vec3(.79,.93,1.09)+vec3(.062,.14,.241)*horizon;
  bg=planet(bg,d,sight(12.,17.),9.7,1,-.05);
 }else if(mode==2){
  float dust=clouds(d.xy*4.+d.z*vec2(6.,15.));
  vec3 sunset=mix(vec3(.25,.111,.099),vec3(.92,.512,.305),exp(-max(.0,d.z)*3.42));
  bg=bg*.52+sunset*(1.012-.63*max(0.,d.z))*(.81+.37*dust);
  bg=planet(bg,d,sight(18.,18.5),3.62,2,.22);
  bg=planet(bg,d,sight(-7.,27.),1.26,2,.76);
  bg+=vec3(.065,.187,.318)*exp(-sunangle*3.96);
 }else if(mode==3){
  bg+=vec3(.153,.105,.111)*horizon;
  bg=planet(bg,d,sight(10.,18.),11.7,3,.326);
  bg=planet(bg,d,sight(-23.,26.),2.3,2,.6);
 }
 vec3 ray=mode==2?vec3(.93,.872,.68):mode==3?vec3(1.,.856,.615):vec3(.749,.892,1.);
 float disc=mode==1?.0017:mode==2?.006:mode==3?.004:.0038;
 bg+=ray*(.62*exp(-sunangle*65.)+.32*exp(-sunangle*10.)+1.-smoothstep(disc,disc+.00086,sunangle));
 vec3 mist=mode==1?vec3(.235,.37,.54):mode==2?vec3(.91,.598,.411):mode==3?vec3(.465,.35,.328):vec3(.209,.282,.363);
 bg=mix(mist,bg,smoothstep(-.067,.064,d.z));
 bg*=1.-.58*smoothstep(.0,.55,-d.z);
 color=vec4(bg,1.);
}
