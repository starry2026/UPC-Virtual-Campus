uniform int orbit;
uniform sampler2D dome,storm;
uniform vec3 beam,fillLight,haze;
uniform vec2 climate;
vec2 directionUV(vec3 d){return vec2(atan(d.x,d.y)*.159154943+.5,.5-asin(clamp(d.z,-1.,1.))*.318309886);}
vec3 fogTint(){
 if(orbit==0)return mix(mix(haze,vec3(.473,.537,.597),climate.x),vec3(.803,.85,.9),climate.y);
 return mix(mix(haze,.61*haze+vec3(.059,.078,.118),climate.x),haze*.46+vec3(.224,.26,.31),climate.y);
}
vec3 sky(vec3 d){
 vec2 uvD=directionUV(d);
 vec3 hdr=textureLod(dome,uvD,orbit==0?.14:.36).rgb;
 float a=max(dot(d,sun),0.);
 if(orbit<8)hdr+=pow(a,orbit==0?37000.:46000.)*(orbit==0?vec3(1.13,1.,.89):vec3(.723,.692,.61));
 float w=climate.x+climate.y;
 if(w<.001)return hdr;
 vec3 mask=textureLod(storm,uvD+vec2(time*.00072,0.),.187).rgb;
 vec3 hazeColor=fogTint();
 float x=climate.y/w;
 if(orbit==0){
  vec3 rainSky=(.76*mask.x+.065)*vec3(.74,.858,.972);
  vec3 snowSky=(.52*mask.x+.493)*vec3(.91,.948,1.);
  vec3 overcast=mix(rainSky,snowSky,x)+.124*pow(a,4.)*(1.-mask.z);
  return mix(hdr,mix(hazeColor,overcast,smoothstep(.01,.185,d.z)),w);
 }
 // Patchy clouds leave the alien sky legible above the foreground weather.
 float edge=exp(-max(.0,d.z)*7.4);
 vec3 vapor=hazeColor*(.32+.77*mask.x)+vec3(.026+.04*x);
 float film=clamp(.11+.28*mask.y+.09*x+.54*edge,0.,1.);
 return mix(hdr,mix(hdr*(.9-.17*mask.z)+.023*mask.x,vapor,film),w);
}
