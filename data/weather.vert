#version 330
uniform mat4 vp;
uniform vec3 eye;
uniform float time;
uniform vec2 climate;
uniform vec2 viewportPx;
uniform vec3 sun,fillLight;
out vec2 corner;
out vec4 fall;
out float snow;
out float phase;
// @shelter
vec4 random4(float s){
 vec4 p=fract(vec4(s,s+.521,s+.22,s+3.14)*vec4(.1031,.11369,.13787,.09987));
 p+=dot(p,p.wzxy+31.421);
 return fract((p.xxyz+p.yzzw)*p.zywx);
}
void main(){
 vec2 shape[6]=vec2[6](vec2(-1,-1),vec2(1,-1),vec2(-1,1),vec2(-1,1),vec2(1,-1),vec2(1,1));
 corner=shape[gl_VertexID%6];
 float id=float(gl_InstanceID);
 vec4 rnd=random4(id+179.);
 vec4 seed=random4(id+76241.);
 snow=step(climate.x,climate.y);
 phase=seed.x*6.283+time*(.564+seed.z);
 float fallSpeed=mix(12.+rnd.w*7.,.78+1.12*rnd.w,snow);
 float spread=seed.w<.33?17.:seed.w<.78?40.:73.;
 vec3 extent=vec3(spread,spread,spread*.87);
 vec3 wind=vec3(1.14+.42*seed.z,.31+.246*seed.y,-fallSpeed);
 wind.xy*=mix(1.38,.43,snow);
 vec3 q=rnd.xyz*extent+wind*time;
 q.xy+=snow*vec2(.35*sin(phase),.26*cos(phase*1.24));
 vec3 delta=mod(q-eye+.5*extent,extent)-.5*extent;
 vec3 pos=eye+delta;
 vec4 clip=vp*vec4(pos,1.);
 vec3 ratio=abs(delta)/extent;
 float fade=(1.-smoothstep(.359,.499,max(max(ratio.x,ratio.y),ratio.z)))*smoothstep(.37,1.86,clip.w);
 if(clip.w<.31||abs(clip.x)>1.08*clip.w||abs(clip.y)>1.08*clip.w)fade=0.;
 if(fade>0.){
  vec3 stop=shelter(pos.xy);
  fade*=smoothstep(-.007,.11,pos.z-stop.x);
  if(pos.z<stop.z)fade*=step(.66,seed.y);
 }
 float depth=max(.1,clip.w);
 float pixel=viewportPx.x/depth;
 float rad=max(.73,(.0046+.0136*seed.z)*pixel*.57);
 vec2 off;
 if(snow>.5){
  vec2 v=vec2(cos(phase),sin(phase));
  off=mat2(v.x,v.y,-v.y,v.x)*(corner*vec2(1.,.71+.24*sin(2.1*phase)))*min(13.,rad*1.26);
  fade*=mix(.42,.96,rnd.w)*(.84+.16*cos(phase));
  fade*=1.-.52*smoothstep(9.,28.,depth);
 }else{
  vec4 ahead=vp*vec4(pos+wind*(.012+seed.z*.014),1.);
  vec2 screen=(ahead.xy/max(.01,ahead.w)-clip.xy/depth)*viewportPx*.25;
  vec2 axis=normalize(screen+.0001);
  float thick=clamp(pixel*.00176,.605,1.63);
  off=corner.x*thick*vec2(-axis.y,axis.x)+corner.y*axis*clamp(length(screen),1.26,51.);
  fade*=(.083+.152*seed.x)*(1.-.51*smoothstep(6.,23.,depth));
 }
 vec3 luma=sqrt(fillLight);
 vec3 tint=mix(vec3(.35,.43,.58)+.63*luma,vec3(.57,.656,.77)+.78*luma,snow);
 tint+=.38*pow(max(0.,dot(normalize(delta),sun)),8.);
 fall=vec4(tint*tint,fade*min(1.,climate.x+climate.y));
 clip.xy+=off*2./viewportPx*clip.w;
 gl_Position=fade<.002?vec4(3.,3.,3.,1.):clip;
}
