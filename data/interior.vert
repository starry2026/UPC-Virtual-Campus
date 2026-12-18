#version 330
in vec3 pos,nor;
in vec4 boxA,boxB,boxC;
uniform mat4 vp;
uniform vec4 portalA,openingA;
uniform vec3 eye;
uniform float elevator;
flat out int preview;
uniform sampler2D atlasRect,fixtures;
flat out vec2 roomBasis;
flat out vec4 lightLink;
flat out vec3 alongU,alongV;
out vec3 inRoom;
out vec3 worldP,faceN;
out vec3 uvw;
out vec2 lm;
flat out vec3 albedo,extent;
flat out vec3 axisN;
flat out int matId,word,lit;
void main(){
 float a=boxB.z,b=boxB.w;
 mat3 R=mat3(cos(a),sin(a),0.,-sin(a),cos(a),0.,0.,0.,1.)*mat3(1.,0.,0.,0.,cos(b),sin(b),0.,-sin(b),cos(b));
 extent=vec3(boxA.w,boxB.xy);
 worldP=boxA.xyz+R*(pos*extent);
 faceN=R*nor;
 uvw=pos+.5;axisN=nor;
 int col=int(boxC.x+.25);
 albedo=vec3((col>>16)&255,(col>>8)&255,col&255)/255.;
 matId=int(boxC.y+.1);word=int(boxC.z+.1);
 preview=boxC.w<-.5?1:0;
 int box=int((preview!=0?-boxC.w-2.:boxC.w)+.01)/2;
 if(word>=2048&&word<4096&&((word-2048)/2+1)==int(openingA.w+.1)){
  vec2 X=vec2(cos(portalA.w),sin(portalA.w));
  float slide=1.-smoothstep(.93,3.23,length(eye.xy-portalA.xy));
  if(openingA.w>123.5&&openingA.w<126.5)slide*=1.-smoothstep(0.,.18,elevator);
  worldP.xy+=X*((word%2)==1?1.:-1.)*openingA.x*.378*slide;
 }
 if(word==6110||word==6111){
  vec2 X=vec2(cos(portalA.w),sin(portalA.w));
  worldP.xy+=X*((word%2)==1?1.:-1.)*.786*(1.-smoothstep(0.,.18,elevator));
 }
 if(word==6100||word==6101){
  vec2 X=vec2(cos(portalA.w),sin(portalA.w));
  worldP.xy+=X*((word%2)==1?1.:-1.)*.786*smoothstep(.82,1.,elevator);
 }
 if(word==6240){
  float fade=1.-smoothstep(29.,35.,length(eye-boxA.xyz));
  if(fade<.002)worldP=eye+vec3(0.,0.,-.00001);
  else worldP.xy+=vec2(-sin(a),cos(a))*.198*(1.-fade);
 }
 int ax=abs(nor.x)>.75?0:(abs(nor.y)>.75?1:2);
 int id=box*2;
 vec4 src=texelFetch(fixtures,ivec2(id%1024,id/1024),0);
 lightLink=texelFetch(fixtures,ivec2((id+1)%1024,(id+1)/1024),0);
 float angle=a-src.w;
 roomBasis=vec2(cos(angle),sin(angle));
 vec3 delta=R*(pos*extent);
 inRoom=src.xyz+vec3(delta.x*roomBasis.x+delta.y*roomBasis.y,delta.y*roomBasis.x-delta.x*roomBasis.y,delta.z);
 alongU=ax==0?R[1]:R[0];alongV=ax==2?R[1]:R[2];
 int f=box*6+ax*2+(nor[ax]>0.?1:0);
 vec4 r=texelFetch(atlasRect,ivec2(f%1024,f/1024),0);
 lit=int(r.z>0.&&r.w>0.);
 lm=r.xy+vec2(.5)+r.zw*vec2(uvw[(ax+1)%3],uvw[(ax+2)%3]);
 gl_Position=vp*vec4(worldP,1.);
}
