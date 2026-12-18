#version 330
in vec3 P,N,C;in vec3 tintC;flat in int M;
uniform vec3 eye,sun;uniform mat4 light;
uniform sampler2DShadow shadow;
uniform sampler2D noiseT,arts,lab,hero,clouds,lib,stoneTex,leaf,gateTex;
uniform float time;
out vec4 fc;
float noise(vec2 x){return texture(noiseT,x/512.).r;}
float fbm(vec2 x){return noise(x)*.5+noise(x*2.1)*.25+noise(x*4.4)*.15+noise(x*9.)*.1;}
// @celestial

in vec2 uv;
uniform mat3 rays;
void main(){vec3 d=normalize(rays*vec3(uv*2.-1.,1.));fc=vec4(pow(max(sky(d),vec3(.001)),vec3(2.2)),1);}