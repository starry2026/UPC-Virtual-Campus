// Architectural exposure. The RG map is baked against actual windows, canopies,
// balconies, stairs and nearby structures. Coordinates are stable under camera motion.
in vec2 exposureUV;
uniform sampler2D facadeMap;
vec2 enclosure(){
 return textureLod(facadeMap,exposureUV/vec2(textureSize(facadeMap,0)),0.).rg;
}
float boxMask(vec2 p,vec2 centre,vec2 size,float edge){
 vec2 f=smoothstep(size-vec2(edge),size+vec2(edge),abs(p-centre));
 return 1.-max(f.x,f.y);
}
float border(vec2 uv){
 vec2 m=min(uv,1.-uv);return min(m.x,m.y);
}
// Interior mapping behind the existing framed panes. Resolve the first hit
// inside a shallow room instead of scrolling a flat texture with the camera.
vec3 behindGlass(vec2 st,vec2 gaze,float seed,vec3 tint,float blind,float detail,float lightOn){
 vec3 p=vec3((st-.5)*vec2(.69,.642)+vec2(.5,.525),0.);
 vec3 v=vec3(gaze*vec2(.892,1.116),1.);
 vec3 distances=(step(vec3(0.),v)-p)/(v+vec3(1.e-7));
 float d=min(min(distances.x,distances.y),1.);
 vec3 hit=p+v*d;
 bool side=distances.x<min(distances.y,1.);
 bool horizontal=distances.y<min(distances.x,1.);
 vec3 cream=mix(vec3(.656,.619,.542),vec3(.675,.722,.716),fract(seed*11.19));
 vec3 warm=mix(vec3(1.,.794,.528),vec3(.8,.915,1.),smoothstep(.64,.98,fract(seed*6.74)));
 vec3 back=cream;
 vec2 roomUV=vec2(side?hit.z:hit.x,hit.y);
 float footprint=.009+.014*(1.-detail);
 float shadow=1.;
 if(horizontal){
  if(hit.y<.5){
   back*=vec3(.578,.528,.478);
   back*=.99+.056*grain2(hit.xz*vec2(3.,5.));
  }else{
   back=mix(back,vec3(.857,.832,.775),.58);
   float tube=boxMask(hit.xz,vec2(.5,.526),vec2(.194,.044),footprint);
   tube+=boxMask(hit.xz,vec2(.5,.891),vec2(.194,.042),footprint);
   back+=warm*tube*(.065+lightOn*1.13);
  }
  shadow=.71+.28*smoothstep(0.,.216,border(hit.xz));
 }else{
  shadow=.627+.373*smoothstep(.0,.208,border(roomUV));
  if(side)shadow*=.796+.138*hit.z;
  float frame=boxMask(roomUV,vec2(.693,.386),vec2(.141,.386),.017);
  vec3 timber=mix(vec3(.413,.262,.167),vec3(.361,.412,.438),step(.49,seed));
  back=mix(back,timber,frame*.82);
  if(!side){
   float cupboard=boxMask(roomUV,vec2(.196,.39),vec2(.151,.39),.014);
   float shelf=1.-smoothstep(.012,.024,abs(fract(hit.y*6.)-.5));
   back=mix(back,mix(vec3(.228,.262,.253),timber,shelf+.17),cupboard*.76);
   back*=1.-.117*boxMask(roomUV,vec2(.53,.79),vec2(.478,.012),.009);
  }
 }
 back*=shadow*(.88+.12*seed);
 float curtainW=.034+.196*smoothstep(.23,.88,fract(seed*16.513));
 float curtain=1.-smoothstep(curtainW-.028,curtainW+.022,min(st.x,1.-st.x));
 vec3 fabric=mix(vec3(.438,.56,.583),vec3(.89,.847,.738),fract(8.779*seed));
 float fold=sin(st.x*110.+seed*19.+.54*sin(5.*st.y));
 back=mix(back,fabric*(.89+.12*fold*detail)*(.79+.18*st.y),curtain*.788);
 float stiles=smoothstep(.675,.806,seed)*smoothstep(.57*seed,.57*seed+.009,st.y);
 back=mix(back,cream*(.953+.047*detail*cos(201.*st.y)),max(blind*.7,stiles*.73));
 float recess=1.-smoothstep(.008,.058,border(st));
 vec3 shadowed=(.124+.14*fract(9.74*seed))*back+.54*tint;
 vec3 occupied=back*warm*(.598+.163*fract(seed*45.))+vec3(.018,.03,.034);
 return mix(shadowed,occupied,lightOn)*(1.-.46*recess);
}
vec3 glassRim(vec3 color,vec2 st,float footprint,float sunlit,float g,float wet){
 float d=border(st);
 float f=max(.001,footprint*.39);
 float gasket=1.-smoothstep(.0068-f,.013+f,d);
 float rim=1.-smoothstep(.001,.004+f,abs(d-.013));
 float close=1.-smoothstep(.009,.10,footprint);
 float streak=(1.-smoothstep(.0,.082,st.y))*(.024+.071*g+.07*wet);
 color=mix(color,vec3(.074,.099,.112),gasket*.77*close);
 color+=vec3(.19,.2,.198)*rim*close*(.31+.57*sunlit);
 return color*(1.-streak);
}
// Separate rough plaster, cut stone, kiln-fired brick, and coated steel.
// Red/brown brickwork keeps running bond even across coplanar mesh patches.
void weatherFinish(inout vec3 albedo,inout vec3 normal,inout float rough,vec3 N,
                  vec3 T,vec3 B,vec3 pos,int kind,vec2 uv0,bool brick,float px){
 bool wall=abs(N.z)<.58;
 bool alloy=kind==27;
 bool polished=wall&&!brick&&!alloy&&((C.b-C.r)>.05||C.g>.748||kind==15);
 float fine=1.-smoothstep(.041,.4,px);
 float med=1.-smoothstep(.15,.99,px);
 float close=1.-smoothstep(.008,.067,px);
 float sharp=1.-smoothstep(.0021,.031,px);
 float low=fbm(uv0*vec2(.446,.367)+vec2(.416,.714))-.5;
 if(brick){
  float patina=fbm(uv0*vec2(1.97,.41)+vec2(low,.062));
  float mortar=clamp((albedo.g-albedo.r*.597)*2.36+.048,.0,.537);
  albedo*=mix(vec3(.911,.939,.945),vec3(1.119,1.081,1.023),patina+.77*low);
  albedo=mix(albedo,albedo*.72+vec3(.17,.148,.111),mortar*med);
  rough=clamp(rough+.066+.158*low,.536,.96);
 }else{
  float layer=alloy?15.:polished?17.:14.;
  vec2 st=uv0*(alloy?vec2(.704,.984):polished?vec2(.809,.741):vec2(.73,.73));
  vec4 scan=textureGrad(paintMap,vec3(st,layer),dFdx(st),dFdy(st));
  vec2 b=(scan.ba-vec2(.495)) * (alloy?.224:polished?.514:.693);
  normal=normalize(normal+(T*b.x+B*b.y)*fine);
  albedo*=1.+(scan.r-.5)*fine*(alloy?.273:polished?.422:.537)+low*(alloy?.047:.091);
  rough=clamp(mix(rough,alloy?.207+.29*scan.g:polished?.32+.34*scan.g:.612+.268*scan.g,.64),.28,.925);
  if(alloy){
   float h=noise(uv0*vec2(6.4,302.))-.5;
   albedo*=1.+h*.12*sharp;
   rough=clamp(rough+.081*h*sharp,.211,.89);
  }else if(wall){
   // Cut panels with a slight lipped joint. The joint narrows with distance.
   vec2 size=polished?vec2(1.21,.783):vec2(1.643,1.027);
   vec2 tile=uv0/size;
   vec2 off=(fract(tile+.5)-.5)*size;
   float cut=polished?.004:.0027;
   vec2 seg=abs(off);float edge=min(seg.x,seg.y);
   float groove=1.-smoothstep(cut,cut+max(.0016,px*.69),edge);
   float fade=min(1.,.013/max(px,.0001))*fine;
   float joints=polished?.77:.383;
   albedo*=1.-groove*fade*(.155+.208*close)*joints;
   float diff=grain2(tile)-.5;
   albedo*=1.+(polished?.098:.028)*diff*med;
   rough+=.097*diff*med;
   vec2 flank=sign(off)*smoothstep(vec2(.001),vec2(.005),seg)*(1.-smoothstep(vec2(.006),vec2(.016+px*.36),seg));
   normal=normalize(normal+(T*flank.x+B*flank.y)*(.246*close*joints));
  }
 }
 if(wall){
  vec2 exposure=enclosure();
  float shadow=1.-exposure.y;
  float runoff=fbm(uv0*vec2(4.78,.175)+vec2(.265*low,0.));
  float dust=fbm(uv0*vec2(1.71,.41));
  float base=1.-smoothstep(.16,1.23+low*.39,pos.z);
  float tide=base*(.057+.159*runoff)+shadow*max(.0,runoff-.384)*.182;
  albedo*=vec3(1.)-vec3(1.106,1.02,.91)*tide;
  albedo+=vec3(.012,.011,.009)*dust*(1.-exposure.x);
  float wet=climate.x*(.087+.59*exposure.y)*(.7+.55*runoff);
  rough=mix(rough,.174+.074*runoff,wet);
  albedo*=1.-wet*(brick?.168:.067);
 }
}
// A recessed warm downlight at the physical door, with a broad, dim spill.
vec3 doorwaySpill(vec3 p,vec3 N,vec3 D,vec3 c){
 if(openingA.x<.01)return vec3(0.);
 vec2 dir=vec2(-sin(portalA.w),cos(portalA.w));
 vec3 rel=p-portalA.xyz;
 vec3 toLamp=vec3(-.65*dir,openingA.y-.11)-rel;
 float dz=dot(rel.xy,dir);
 float d2=dot(toLamp,toLamp);
 float fade=(1.-smoothstep(9.,26.,d2))*(1.-smoothstep(-.32,.086,dz))*(1.-smoothstep(7.27,12.38,distance(eye.xy,portalA.xy)));
 if(fade<=0.)return vec3(0.);
 vec3 L=toLamp*inversesqrt(max(.001,d2));
 float cos0=max(0.,dot(N,L));
 float spec=pow(max(0.,dot(reflect(D,N),L)),mix(13.,36.,climate.x));
 float strength=(orbit==0?.83:1.78)+.46*climate.x;
 vec3 tint=vec3(1.,.757,.473);
 return tint*fade*strength*max(.08,L.z)*(.257+.62*c)*(cos0+.43*spec*climate.x)/(2.69+d2);
}

