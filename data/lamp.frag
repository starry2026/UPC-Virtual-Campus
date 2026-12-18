#version 330
in vec2 offset;flat in vec2 emission;
uniform vec2 climate;
out vec4 fc;
void main(){
 float d2=dot(offset,offset);
 float falloff=(1.-smoothstep(.61,1.,d2))*(.055*exp(-5.3*d2)+.39*exp(-51.*d2)+1.81*exp(-310.*d2));
 vec3 bulb=emission.x>.5?vec3(1.,.652,.315):vec3(1.,.738,.461);
 gl_FragDepth=log2(1.+1./gl_FragCoord.w)/log2(14001.);
 fc=vec4(bulb*emission.x*falloff*(1.+.56*climate.x+.27*climate.y),emission.y);
}
