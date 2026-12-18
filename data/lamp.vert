#version 330
in vec4 anchor;
uniform mat4 vp;
uniform vec3 eye;
uniform vec2 climate;
out vec2 offset;flat out vec2 emission;
void main(){
 int k=gl_VertexID%6;
 offset=vec2(k==1||k==2||k==4?1.:-1.,k==2||k==4||k==5?1.:-1.);
 vec3 delta=eye-anchor.xyz;
 float d=max(.01,length(delta)),scale=anchor.w;
 vec4 q=vp*vec4(anchor.xyz+(delta/d)*min(.59*scale,d*.36),1.);
 float extent=scale*(1.46+.56*climate.x+.91*climate.y)+d*.0024;
 vec2 mag=vec2(length(vec3(vp[0].x,vp[1].x,vp[2].x)),length(vec3(vp[0].y,vp[1].y,vp[2].y)));
 q.xy+=offset*extent*mag;
 emission=vec2(scale,(1.-smoothstep(113.,382.,d))*smoothstep(.34,2.5,d));
 gl_Position=emission.y<.001?vec4(2.,2.,2.,1.):q;
}
