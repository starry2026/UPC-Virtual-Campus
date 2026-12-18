#version 330
in vec2 corner;
in vec4 fall;
in float snow;
in float phase;
out vec4 fc;
void main(){
 float a;
 if(snow>.5){
  float t=atan(corner.y,corner.x);
  float d=length(corner)*(.962+.083*cos(6.*t+phase));
  a=(1.-smoothstep(.22,1.,d))*(.87+.13*cos(6.*t));
 }else{
  a=(1.-smoothstep(.06,1.,abs(corner.x)))*(1.-smoothstep(.26,1.,abs(corner.y)))*(.92+.32*corner.y);
 }
 if(a*fall.a<.005)discard;
 fc=vec4(fall.rgb,a*fall.a);
 gl_FragDepth=log2(1.+1./gl_FragCoord.w)/log2(14001.);
}
