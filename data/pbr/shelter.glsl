uniform sampler2D roofField;
vec3 shelter(vec2 xy){
 vec2 st=(xy+vec2(640.,320.))/vec2(1280.,1160.);
 if(any(greaterThanEqual(abs(st-.5),vec2(.5))))return vec3(-2.,1.,0.);
 vec4 t=texelFetch(roofField,ivec2(st*vec2(textureSize(roofField,0))),0);
 return vec3(dot(t.xy,vec2(255.,.99609375))-4.,t.b,t.a*25.5);
}
