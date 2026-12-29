#version 330
in vec3 P,N,C,tintC;
flat in int M;
uniform vec4 plane;
uniform sampler2D leaf,signboard,arts,lab,hero,lib,gateTex;
uniform sampler2DShadow shadow;
uniform vec3 sun,eye;
uniform mat4 light;
uniform vec2 climate;uniform int orbit;
uniform vec3 fillLight,beam,haze;out vec4 fc;
void main(){
 if(dot(plane,vec4(P,1.))<.24||M==26)discard;
 vec3 n=normalize(N);
 vec3 c=C;
 if(M>=40&&M<=46){
  vec2 q=abs(fract(C.xy*vec2(128.,64.))-.5);
  c=mix(vec3(.761,.714,.646),vec3(.274,.411,.478),step(max(q.x,q.y),M==41?.435:.312));
 }
 if(M==24){
  vec4 f=texture(leaf,C.xy);if(f.a<.36)discard;
  c=f.rgb*tintC*C.z/max(.31,f.a);
 }else if(M==3||M==8)c=c*.48+vec3(.10,.156,.19);
 else if(M==20)c=texture(hero,C.xy).rgb;
 else if(M==22)c=texture(lib,C.xy).rgb;
 else if(M==21)c=vec3(.64,.61,.55);
 else if(M==23)c=texture(gateTex,C.xy).rgb;
 else if(M==31)c=texture(arts,C.xy).rgb;
 else if(M==32){vec4 sign=texture(lab,C.xy);c=mix(vec3(.164,.285,.383),sign.rgb,sign.a);}
 else if(M==37)c=texture(signboard,C.xy).rgb;
 else if(M==9)c=vec3(.16,.44,.52);
 vec3 q=(light*vec4(P+.024*n,1)).xyz*.5+.5;
 float l=texture(shadow,q-vec3(0.,0.,.00018));
 vec3 x=c*(sqrt(fillLight)+.668*sqrt(beam)*l*max(0.,dot(n,sun)));
 if(orbit!=0&&M==3){
  float rand0=fract(72.381*fract(dot(floor(vec2(dot(P.xy,vec2(n.y,-n.x))*.361,P.z*.294)),vec2(.556,.349))));
  x+=vec3(.45,.31,.164)*step(.66,rand0)*step(1.65,P.z);
 }
 x*=1.-.16*climate.x;
 x=mix(x,vec3(.66,.73,.79),climate.y*max(n.z,0.)*.8);
 fc=vec4(mix(x,haze,smoothstep(12.,450.,length(P-eye))*.49),1);
}
