#version 330
in vec2 uv;uniform sampler2D src,dep;uniform vec2 res;out vec4 fc;
float depth(vec2 p){return exp2(texture(dep,p).r*log2(14001.))-1.;}
uniform int orbit;
uniform vec3 eye;uniform mat3 rays;
// @arrival
vec3 scattering(float z){
 vec3 v=rays*vec3(uv*2.-1.,1.);
 vec3 lamp=visitor()-vec3(0.,0.,71.);
 float along=max(.00001,dot(v.xy,v.xy));
 float t=clamp(dot(lamp.xy-eye.xy,v.xy)/along,0.,z);
 vec3 delta=eye+t*v-lamp;
 float d=length(delta.xy),h=-delta.z;
 float r=14.+.164*max(h,0.);
 float dim=smoothstep(-9.,13.,h)*(1.-smoothstep(37.,194.,h));
 float cone=exp(-d*d/(r*r))+.21*exp(-.136*d*d/(r*r))+.47*exp(-d*d*.044);
 float radial=length(delta);
 float corona=.128*exp(-radial*.041)+.038*exp(-radial*.014);
 return vec3(.16,.842,.958)*(.85+.143*cos(arrival*1.113))*(.103*dim*cone+corona);
}
// @neutral
// @aces
void main(){
 float z=depth(uv);float occ=0.;
 vec3 c=texture(src,uv).rgb;
 if(z<245.){
  float radius=clamp(415./max(z,1.),4.,27.);
  float spin=6.283185*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))*52.982);
  for(int i=0;i<8;i++){
   float t=float(i)*2.39996+spin;
   vec2 delta=vec2(cos(t),sin(t))*(.11+float(i)*.114)*radius/res;
   float v=z-depth(uv+delta),w=z-depth(uv-delta);
   float ao=smoothstep(.0004,.011,(v+w)/max(z,.3));
   float range=1.-smoothstep(.15,2.5,max(abs(v),abs(w)));
   occ+=range*ao;
  }
  c*=1.-min(occ*.047,.32)*(1.-smoothstep(125.,245.,z));
 }
 if(orbit!=0&&z<360.){
  vec3 bloom=vec3(0.);
  for(int j=0;j<8;j++){
   float a=2.39996323*float(j);
   vec2 st=vec2(cos(a),sin(a))*(1.93+.89*float(j))/res;
   bloom+=max(texture(src,uv+st).rgb-vec3(.924),vec3(0.));
  }
  c+=.018*bloom;
 }
 if(orbit==10)c+=scattering(z);
 vec3 signal=max(c,vec3(0.));
 vec3 mapped=NeutralToneMapping(signal*1.07);
 if(orbit!=0){
  float skyPixel=step(13000.,z);
  vec3 film=ACESFilmicToneMapping(signal*.877);
  mapped=mix(mix(mapped,film,.62),signal,skyPixel*.966);
 }
 c=pow(max(vec3(0.),mix(signal,mapped,.64)),vec3(.454545));
 c=(c-.5)*1.023+.507;
 c*=1.-.109*dot(uv-.5,uv-.5);
 fc=vec4(c,1.);
}
