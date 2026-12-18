uniform sampler2D bounced,fixtures;
uniform sampler2DArray finishMap;
in vec3 inRoom;
flat in vec2 roomBasis;
flat in vec3 alongU,alongV;
flat in vec4 lightLink;
vec4 fixture(int offset){return texelFetch(fixtures,ivec2(offset%1024,offset/1024),0);}
vec3 directions(vec3 v){
 return vec3(v.x*roomBasis.x+v.y*roomBasis.y,v.y*roomBasis.x-v.x*roomBasis.y,v.z);
}
// Project a reflected view vector onto actual rectangular lamps. The lobe
// expands with surface roughness and distance from the light source.
vec3 luminaires(vec3 ref,float rgh,float facing,float ao,float direct,float distance0){
 if(ref.z<=.012||distance0>42.)return vec3(0.);
 int base=int(lightLink.x+.5),n=min(36,int(lightLink.y+.2));
 vec3 total=vec3(0.);
 for(int i=0;i<n;i++){
  vec4 l=fixture(base+i*2);
  vec3 to=l.xyz-inRoom;
  if(to.z<.034||dot(to,to)>112.)continue;
  float ray=to.z/ref.z;
  if(ray>11.7)continue;
  vec4 d=fixture(base+i*2+1);
  vec2 h=ray*ref.xy-to.xy;
  vec2 uv=abs(vec2(h.x*d.w+h.y*d.z,h.y*d.w-h.x*d.z));
  vec2 sz=vec2(l.w,d.x);
  float width=.017+ray*(rgh*rgh*.319+.021);
  vec2 q=max(vec2(0.),uv-sz);
  float bleed=1./(1.+dot(q,q)/(width*width));
  float solid=clamp(sz.x/(.65*width+sz.x),.0,1.)*clamp(sz.y/(.65*width+sz.y),.0,1.);
  vec3 color=mix(vec3(1.,.944,.828),vec3(1.,.702,.387),d.y);
  total+=color*bleed*bleed*solid/(1.+.035*ray*ray);
 }
 return total*(.069+facing*.36)*(.16+ao*.54+direct*.61)*(1.-smoothstep(24.,42.,distance0));
}
float windowSun(vec3 dir,float day){
 if(dir.y<.025||day<.002||lightLink.z<.9)return 0.;
 float visibility=0.;
 int row=int(lightLink.x+.5)+2*int(lightLink.y+.5);
 for(int i=0;i<min(6,int(lightLink.z+.2));i++){
  vec4 win=fixture(row+i*2);
  float z=(win.y-inRoom.y)/dir.y;
  if(z<.11||z>16.)continue;
  vec2 uv=inRoom.xz+dir.xz*z-win.xz;
  vec2 span=vec2(win.w,fixture(row+i*2+1).x);
  float feather=.012+z*.012;
  vec2 tr=1.-smoothstep(span-feather,span+feather,abs(uv));
  float sx=abs(abs(uv.x)-span.x*.332);
  float sx0=smoothstep(.026-feather,.026+feather,sx);
  float sz0=smoothstep(.027-feather,.027+feather,abs(uv.y-.426*span.y));
  visibility=max(visibility,tr.x*tr.y*(.17+.83*sx0*sz0));
 }
 return visibility*smoothstep(.007,.134,day);
}
void materialDetail(inout vec3 base,inout float gloss,inout vec3 N,vec2 uv,float d,vec3 n){
 int layer=matId==1?0:matId==17?7:matId==4?1:matId==9?5:matId==3?2:matId==8?6:(matId==2||matId==15)?4:3;
 bool wood=layer==0||layer==7;
 bool steel=layer==4;
 bool cotton=layer==1||layer==5;
 bool mineral=layer==2||layer==6;
 vec2 size=wood?vec2(1.439,1.007):cotton?vec2(.432):steel?vec2(.826):mineral?vec2(1.204):vec2(1.734);
 bool swapAxes=wood&&((n.z>.65&&extent.y>extent.x)||(n.z<.65&&extent.z>max(extent.x,extent.y)));
 if(swapAxes)uv=uv.yx;
 uv=uv/size+vec2(.138,.197)*float(word%31);
 vec4 tex=texture(finishMap,vec3(uv,11.+float(layer)));
 float fade=1.-smoothstep(14.,38.,d);
 float amount=wood?.946:cotton?.72:steel?.362:mineral?.466:.318;
 base*=1.+amount*(tex.r-.5)*fade;
 vec2 bump=(tex.ba-vec2(.495))*fade;
 if(swapAxes)bump=bump.yx;
 N=normalize(N+(alongU*bump.x+alongV*bump.y)*(wood?.416:steel?.241:cotton?.646:mineral?.257:.413));
 float g=wood?.353:cotton?.087:steel?.754:mineral?.381:.084;
 gloss=clamp(gloss*.54+g*.46+.214*(.62-tex.g)*fade,.021,.953);
}

