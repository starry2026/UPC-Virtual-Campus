uniform sampler2DArray paintMap,reliefMap;
uniform sampler3D radianceGrid;
uniform sampler2DShadow nearSun;
uniform mat4 localLight;
uniform sampler2D mirrorImage;
uniform vec4 mirrorPlane;
uniform vec2 renderSize;
vec3 planar(vec3 pos,vec3 n,vec3 color,vec3 dir,float rnd){
 float offset=abs(dot(vec4(pos,1.),mirrorPlane));
 float w=smoothstep(.978,.998,abs(dot(n,mirrorPlane.xyz)))*(1.-smoothstep(.32,1.57,offset));
 if(w<=.001)return color;
 vec2 st=gl_FragCoord.xy/renderSize+vec2(.0018,-.0012)*(rnd-.5);
 vec2 ds=vec2(1.1)/renderSize;
 vec4 reflection=texture(mirrorImage,st)*.46;
 reflection+=.135*(texture(mirrorImage,st+ds)+texture(mirrorImage,st-ds)+texture(mirrorImage,st+vec2(ds.x,-ds.y))+texture(mirrorImage,st+vec2(-ds.x,ds.y)));
 vec3 target=reflection.rgb+(1.-reflection.a)*sky(dir);
 return mix(color,target,.86*w);
}
uniform vec3 average[10];
uniform int quality;
// @facade
float localSun(vec3 p,vec3 face,float coarse){
 if(quality==0)return coarse;
 vec3 uvw=(localLight*vec4(p+face*.029,1.)).xyz*.5+.5;
 float edge=max(abs(uvw.x-.5),abs(uvw.y-.5));
 if(edge>.495||abs(uvw.z-.5)>.495)return coarse;
 vec3 plane=(localLight*vec4(face,0.)).xyz*vec3(102.*102.,102.*102.,512.*512.);
 vec2 d=abs(plane.z)>.18*length(plane)?-plane.xy/plane.z:vec2(0.);
 vec2 texel=1./vec2(textureSize(nearSun,0));
 float q=0.;
 for(int i=0;i<9;i++){
  vec2 delta=texel*vec2(i%3-1,i/3-1)*1.09;
  q+=texture(nearSun,uvw+vec3(delta,dot(d,delta)-.000034));
 }
 return mix(q/9.,coarse,smoothstep(.41,.495,edge));
}
vec3 cell(vec3 pos){return (pos+vec3(640.,320.,1.))/vec3(1280.,1160.,100.);}
vec3 reflectedScene(vec3 pos,vec3 N0,vec3 dir,vec3 distant,float dist,float rough){
 if(quality==0||dist>380.)return distant;
 vec3 origin=pos+N0*1.7;
 vec3 rd=dir/vec3(1280.,1160.,100.);
 float t=.86;
 vec4 accum=vec4(0);
 for(int i=0;i<32;i++){
  vec3 v=cell(origin)+rd*t;
  if(any(greaterThan(abs(v-.5),vec3(.4998))))break;
  float lod=clamp(log2(1.+t*(.048+rough*.046))-.56,0.,3.7);
  vec4 tap=textureLod(radianceGrid,v,lod);
  float a=min(1.,tap.a*1.24);
  accum+=vec4(tap.rgb*(a/max(.0001,tap.a)),a)*(1.-accum.a);
  if(accum.a>.96||t>135.)break;
  t+=.89+.102*t;
 }
 return mix(accum.rgb+distant*(1.-accum.a),distant,.12+.88*smoothstep(145.,380.,dist));
}
vec3 bounce(vec3 base,vec3 pos,vec3 n,float dist){
 if(quality==0||dist>260.)return base;
 vec3 uv=cell(pos+2.85*n+vec3(0,0,.36));
 if(any(greaterThan(abs(uv-.5),vec3(.491))))return base;
 vec4 probe=textureLod(radianceGrid,uv,1.35);
 float fade=1.-smoothstep(105.,260.,dist);
 return base*(1.-.31*probe.a*fade)+.105*probe.rgb*fade;
}
vec3 finishSurface(vec3 base,vec3 flatN,vec3 dir,vec3 pos,int kind,float dist,float lit,vec2 planeUV,float pixel){
 bool wall=abs(flatN.z)<.58;
 bool brick=wall && (kind==15||kind==0) && C.r-C.g>.175 && C.r>.49;
 bool lawn=kind==4 && flatN.z>.75 && pos.z<6.;
 int layer=brick?0:kind==38?3:kind==28?4:kind==2?8:lawn?5:kind==14?6:kind==27?9:wall?1:2;
 vec2 uv0=wall?vec2(dot(pos.xy,vec2(flatN.y,-flatN.x)),pos.z):pos.xy;
 float metres=layer==0?1.035:layer==1?1.9:layer==2?2.6:layer==3?3.1:layer==4?2.2:layer==5?2.95:layer==6?4.8:layer==8?2.8:.92;
 vec2 st=uv0/metres;
 vec2 gx=dFdx(st),gy=dFdy(st);
 vec4 tex=textureGrad(paintMap,vec3(st,layer),gx,gy);
 vec2 bump=textureGrad(reliefMap,vec3(st,layer),gx,gy).rg*2.-1.;
 vec3 rel=clamp(tex.rgb/average[layer],.32,1.94);
 float amount=brick?.82:layer==3?.65:layer==9?.074:lawn?.91:layer==1?.174:layer==6?.39:.48;
 if(lawn||kind==38||kind==28){
  vec2 st2=mat2(.73,-.61,.61,.73)*st*.64;
  int alt=lawn?7:layer;
  vec4 tex2=textureGrad(paintMap,vec3(st2,alt),gx*.63,gy*.63);
  if(kind!=28)rel=mix(rel,clamp(tex2.rgb/average[alt],.37,1.7),.34);
  else base=mix(base,base*vec3(.95,.967,1.022),.7);
 }
 float lodFade=1.-smoothstep(.23,1.43,pixel);
 if(brick){
  float nearBrick=1.-smoothstep(.011,.09,pixel);
  vec2 macro=uv0/vec2(.252,.073);
  macro.x+=.5*mod(floor(macro.y),2.);
  float varied=(grain2(macro)-.5)*.144*nearBrick;
  float changes=fbm(uv0*vec2(.404,.31)+vec2(72.,17.))-.5;
  rel=vec3(1.+varied+.206*changes)+(rel-1.)*(.331+.591*nearBrick);
 }
 vec3 albedo=base*mix(vec3(1),rel,amount*lodFade);
 if(brick)albedo=mix(albedo,tex.rgb*vec3(1.42,1.052,.94),.216*lodFade*(1.-smoothstep(.024,.181,pixel)));
 if(lawn)albedo*=vec3(.887,.942,1.01);
 if(kind==38)albedo*=.854;
 vec3 T=wall?vec3(flatN.y,-flatN.x,0):vec3(1.,0.,0.);
 vec3 B=wall?vec3(0,0,1):vec3(0,1,0);
 float scale0=(brick?.82:lawn?.85:kind==38?.69:layer==9?.075:.346)*lodFade;
 vec3 normal=normalize(flatN+scale0*(T*bump.x+B*bump.y));
 float rough=mix(layer==9?.39:layer==3?.815:.694,tex.a,.41);
 if((kind==0||kind==15||kind==27||kind==14)&&(wall||pos.z>.45))
  weatherFinish(albedo,normal,rough,flatN,T,B,pos,kind,uv0,brick,pixel);
 if(lawn||kind==38){
  float turfVariation=fbm(pos.xy*.199+vec2(.53,.49))-.5;
  vec3 grain=lawn?vec3(.35,.265,-.128):vec3(.139,.146,.124);
  albedo*=1.+grain*turfVariation;
 }
 float nl=max(dot(normal,sun),0.);
 float nv=max(dot(normal,-dir),.012);
 vec3 halfway=normalize(sun-dir);
 float nh=max(dot(normal,halfway),0.);
 float vh=max(dot(-dir,halfway),0.);
 float wet=climate.x*(wall?.041:.67);
 rough=mix(rough,.225+.121*tex.a,wet);
 float alpha=clamp(rough*rough,.048,.97);
 vec3 f0=layer==9?mix(vec3(.046),albedo*.56,.46):vec3(.039);
 vec3 spec=F_Schlick(f0,1.,vh)*D_GGX(alpha,nh)*V_GGX_SmithCorrelated(alpha,nl,nv);
 vec3 amb=vec3(.306,.366,.456)*(.895+.147*normal.z);
 if(!lawn&&kind!=27)amb=bounce(amb,pos,flatN,dist);
 amb+=vec3(.074,.06,.044)*(1.-abs(flatN.z))*exp(-max(pos.z,0.)*.12);
 vec3 env=vec3(0.);
 if(orbit!=0){
  vec3 irr=max(vec3(0),shGetIrradianceAt(normal,probeSH))*.31830989;
  amb=amb*fillLight/vec3(.306,.366,.456)+.434*irr;
  vec3 rad=textureLod(dome,directionUV(reflect(dir,normal)),2.1+rough*8.6).rgb;
  env=(pow(rad,vec3(2.2))+.25*irr)*EnvironmentBRDF(normal,-dir,f0,1.,rough);
 }else{
  vec3 rad=textureLod(dome,directionUV(reflect(dir,normal)),3.1+rough*7.8).rgb;
  amb*=1.-.18*climate.x+.03*climate.y;
  env=mix(vec3(.126,.148,.182),pow(rad,vec3(2.2)),.32)*EnvironmentBRDF(normal,-dir,f0,1.,rough);
 }
 vec3 direct=beam*nl*lit;
 vec3 result=pow(max(albedo,vec3(.0)),vec3(2.2))*(amb+direct);
 result+=env;
 result+=direct*min(spec,vec3(.31))*(kind==27?1.15:.52);
 if(kind==27)result+=vec3(.071,.091,.116)*(orbit==0?1.:.32)*(.242+.75*pow(1.-nv,3.));
 return pow(max(result,vec3(0)),vec3(.454545));
}


