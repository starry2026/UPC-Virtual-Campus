#version 330
in vec3 worldP,faceN,uvw;
in vec2 lm;
flat in vec3 albedo,extent,axisN;
flat in int matId,word,lit;
uniform vec3 eye,sun,fillLight,beam;
uniform sampler2D letters,grainMap,irradiance;
uniform vec2 tagGrid,climate;
uniform float phase;
uniform int floorNum;
flat in int preview;
// @threshold
// @roomlight
out vec4 fc;
float grain(vec2 p){return texture(grainMap,p/512.).r;}
float gnoise(vec2 p){return .57*grain(p)+.281*grain(p*2.07)+.149*grain(p*4.32);}
float lines(vec2 p,vec2 scale,float width){
 vec2 d=abs(fract(p/scale+.5)-.5)*scale;
 vec2 fw=max(fwidth(p),vec2(.00025));
 vec2 edge=1.-smoothstep(vec2(width),width+fw,d);
 edge*=1.-smoothstep(vec2(width*1.6),vec2(width*10.),fw);
 return max(edge.x,edge.y);
}
float ink(vec2 st){
 float idx=float(word);
 if(matId!=7){
  idx=0.;
  int currentFloor=preview!=0?int(openingA.z+.1):floorNum;
  int num=matId==12?currentFloor*100+word:currentFloor;
  int n=matId==12?(num>999?4:3):(num>=10?2:1);
  float x=clamp(st.x,0.,.9999)*float(n);
  int e=(n-1)-int(x);
  int digit=(num/(e==3?1000:(e==2?100:(e==1?10:1))))%10;
  st.x=(float(digit)+fract(x))*.1;
 }
 vec2 cell=vec2(mod(idx,tagGrid.x),floor(idx/tagGrid.x));
 return texture(letters,(cell+st)/tagGrid).r;
}
void main(){
 if(preview!=0&&!sightline(worldP))discard;
 if(word>=4096 && word==int(openingA.w+.1)+4095)discard;
 vec3 V=normalize(eye-worldP),N=normalize(faceN);
 float d=length(eye-worldP);
 gl_FragDepth=log2(1.+1./gl_FragCoord.w)/log2(14001.);
 if(matId==7||matId==12||matId==13){
  if(axisN.y>-.88)discard;
  float t=ink(vec2(uvw.x,1.-uvw.z));
  if(t<.34)discard;
  fc=vec4(pow(albedo,vec3(1.94))*(.49+smoothstep(.24,.66,t)*.394),1.);
  return;
 }
 if(matId==6){
  float border0=min(min(uvw.x,1.-uvw.x),min(uvw.y,1.-uvw.y));
  float trim=.811+.189*smoothstep(.0,.071,border0);
  vec3 led=pow(albedo,vec3(2.14))*(1.85*trim+.123*climate.x);
  fc=vec4(led,1.);return;
 }
 vec3 ref=reflect(-V,N);
 float ndv=clamp(dot(N,V),0.,1.);
 float fres=pow(1.-ndv,4.);
 vec3 base=pow(max(albedo,vec3(.0)),vec3(2.16));
 vec3 p=(uvw-.5)*extent;
 vec3 n=abs(axisN);
 vec2 st=n.z>.65?p.xy:n.y>.65?p.xz:p.yz;
 // Keep the curved library's swept floor strips in one texture frame.
 if(word==812&&n.z>.65)st=worldP.xy;
 vec2 q=st;
 float g=gnoise(st*51.)-.5;
 float speck=grain(q*324.)-.5;
 float gloss=.18;
 float grainVis=1.-smoothstep(3.,19.,d);
 float worn=gnoise(q*2.62)-.5;
 vec3 result;
 bool inside=lightLink.w>1.5||((floorNum>0||preview!=0)&&lightLink.w<.5);
 if(matId==14){
  if(dot(N,V)<.001)discard;
  float pane=pow(max(.0,ref.z),2.);
  vec3 glass=base*.494+fillLight*(.44+pane*.75)+vec3(.036);
  float wet=climate.x;
  vec2 p0=q*vec2(4.6,.61);vec2 c=floor(p0);
  p0.y+=phase*(.23+grain(c)*.61);
  float streak=pow(max(0.,grain(floor(p0))-.25)*1.331,3.)*(1.-smoothstep(0.,.082,abs(fract(p0.x)-.5)));
  glass+=vec3(.142,.173,.187)*wet*streak;
  fc=vec4(glass,.124+.375*fres+wet*.051);return;
 }
 if(matId==1||matId==17){
  vec2 uv=st;
  if(n.z>.65&&extent.y>extent.x || n.z<.65&&extent.z>max(extent.x,extent.y))uv=st.yx;
  if(matId==17){
   uv=q;float strip=floor(uv.y/.137);uv.x+=grain(vec2(strip,.19))*6.;
   base*=1.-.212*lines(uv,vec2(1.23,.137),.00102)+.065*(grain(vec2(strip,3.))-.5);
  }
  vec2 seed=uv*vec2(3.5,34.);
  float bend=gnoise(seed*.32)+.107*sin(uv.x*3.92);
  float pores=gnoise(vec2(uv.x*7.,uv.y*136.+3.2*bend));
  float ribbon=sin(uv.y*422.+bend*17.);
  base*=1.+.227*(pores-.5)+.085*(bend-.5)+(.037*ribbon+.041*speck)*grainVis;
  gloss=.387;
 }else if(matId==3||matId==8){
  float grout=lines(q,vec2(matId==3?.602:.824),.00289);
  float cell=grain(floor(q/(matId==3?.602:.824)));
  float vein=gnoise(vec2(q.x*6.,q.y*4.)+3.*worn);
  base*=1.-.347*grout+.051*g+.035*(cell-.5)+.073*(vein-.5)+.04*speck;
  gloss=.473-.269*grout;
 }else if(matId==4||matId==9){
  float weave=sin(st.x*1514.)*sin(st.y*1477.)*.069;
  float warp=gnoise(st*vec2(17.,3.4))-.5;
  base*=1.+.16*g+.13*speck+weave*(1.-smoothstep(.68,2.57,d))+.11*warp;
  if(word>=91&&word<=98){
   float fold=sin(st.x*29.+st.y*5.+warp*5.8)*.046;
   float piping=lines(st,vec2(.431,.514),.0021);
   base*=1.+fold-.078*piping+.06*sin(float(word+floorNum*3));
  }
  gloss=.067;
 }else if(matId==2||matId==15){
  gloss=matId==15?.912:.677;base*=1.+.046*g+.097*(grain(st*vec2(7.,481.))-.5);
 }else if(matId==10){base*=1.+.175*g+.315*worn;gloss=.103;}
 else if(matId==5||matId==19){gloss=.854;base+=vec3(.023,.028,.032);}
 else if(matId==0||matId==16){base*=1.+.048*g+.038*speck+.031*worn;gloss=.078;}
 else{base*=1.+.04*speck;gloss=.266;}
 if(word>=740&&word<758&&n.y>.91){
  float w=float(word-740),f=3.+mod(w,3.);
  vec2 id=vec2(floor(uvw.x*f),w+33.);
  float u=fract(uvw.x*f),v=uvw.z;
  float b=grain(id*vec2(31.,17.));
  vec3 ink=mix(vec3(.051,.128,.162),vec3(.739,.583,.319),b);
  vec3 spine=mix(base,ink,.481*b);
  float slit=1.-smoothstep(.018,.059,min(u,1.-u));
  float card=(1.-smoothstep(.054,.068,abs(v-.19)))*smoothstep(.22,.27,min(u,1.-u)+.13);
  float title=step(.319,grain(vec2(id.y+id.x*7.,floor(v*25.))))*step(.39,v)*step(v,.867)*step(.226,abs(fract(v*25.)-.5))*step(abs(u-.5),.165);
  spine=mix(spine,vec3(.794,.774,.64),.832*card+.619*title);
  spine*=.96+.163*sin(u*3.142)-.57*slit;
  base=mix(base,spine,1.-smoothstep(3.,12.,d));
 }
 if(matId!=5&&matId!=19&&matId!=10)materialDetail(base,gloss,N,st,d,n);
 ref=reflect(-V,N);ndv=clamp(dot(N,V),.0,1.);fres=pow(1.-ndv,4.);
 vec3 lightmap=lit!=0?texture(irradiance,lm/vec2(textureSize(irradiance,0))).rgb:vec3(.788,.232,.065);
 float ao=lightmap.r;
 float direct=lightmap.g;
 float day=lightmap.b;
 vec3 shade=vec3(0.);
 float strip=max(0.,sin((ref.x+ref.y)*12.55+.5));
 float reflection=pow(max(0.,ref.z),4.)*(.26+.74*strip);
 if(inside){
  vec3 gi=lit!=0?texture(bounced,lm/vec2(textureSize(bounced,0))).rgb:vec3(.452,.446,.421);
  gi*=gi;
  vec3 sky=vec3(.049,.056,.073)+fillLight*1.633+beam*.087;
  float cloudy=climate.x*.81+climate.y*.62;
  vec3 glow=mix(vec3(1.,.927,.812),vec3(1.,.951,.876),.44*ao);
  vec3 diffuse=vec3(.093,.092,.09)+glow*(.207*ao+.756*direct);
  diffuse+=gi*vec3(.864,.836,.807)*(.76+.33*ao);
  diffuse+=sky*day*(1.14-.274*cloudy);
  float directSun=windowSun(directions(sun),day)*max(0.,dot(sun,N))*(1.-cloudy);
  diffuse+=beam*directSun*.842;
  diffuse*=.925+.109*N.z;
  if(openingA.x>.1){
   vec3 delta=worldP-portalA.xyz;
   vec3 toEye=portalA.xyz+vec3(0.,0.,1.71)-worldP;
   float d2=dot(toEye,toEye);
   float facing=clamp(dot(toEye*inversesqrt(.0001+d2),N),0.,1.);
   float fade=1.-smoothstep(3.7,9.,distance(eye.xy,portalA.xy));
   diffuse+=sky*fade*(.47+facing*1.26)*2.37/(2.76+d2);
  }
  shade=base*diffuse*.931;
  float rough=.926-.644*gloss;
  vec3 lobe=luminaires(directions(ref),rough,fres,ao,direct,d);
  shade+=lobe*(.239+gloss*1.27);
  shade+=glow*(.039*reflection+.061*fres)*gloss*(.291+direct+.368*ao);
  shade+=sky*day*gloss*(.049+.184*fres);
  if(matId==4||matId==9)shade+=glow*(.021*ao+.033*direct)*pow(1.-ndv,2.);
  if(matId==5||matId==15||matId==19)shade+=mix(vec3(.037,.045,.052),sky,.27*reflection)*(.28+.56*ao)+.075*fres;
  if(matId==19)shade+=base*.172;
 }else{
  float sunlit=max(.0,dot(N,sun))*(1.-.53*climate.x-.22*climate.y);
  vec3 diffuse=vec3(.066,.068,.061)+fillLight*(.69+.29*N.z)+beam*sunlit*.663;
  shade=base*diffuse;
  shade+=gloss*(.043*reflection+.061*fres+beam*pow(max(dot(ref,sun),0.),39.)*.37);
  if(matId==5)shade+=fillLight*(.085+.314*reflection);
  if(fillLight.z<.15){
   vec2 q=(worldP.xy+vec2(640.,320.))/vec2(1280.,1160.);
   vec4 lights=textureLod(finishMap,vec3(q,10.),0.);
   float rho=exp(-.412*abs(worldP.z-2.111));
   float wash=lights.b*.593+lights.g*.258+lights.a*.193;
   shade+=vec3(1.,.701,.44)*wash*rho*(.147+base*.537)*(.74+.26*N.z);
   shade+=vec3(.016,.021,.023)*max(.0,N.z);
  }
  if(matId==3||matId==8)shade+=climate.y*vec3(.432,.51,.573)*smoothstep(.78,.95,N.z);
  float gate=openingA.x>.1?1.-smoothstep(1.1,4.48,distance(worldP,portalA.xyz+vec3(.0,.0,1.96))):0.;
  shade+=base*(vec3(.063,.059,.057)+gate*vec3(.255,.159,.073));
  if(matId==2||matId==15)shade+=fillLight*(.105+.211*fres);
 }
 // Fine edge highlights use the actual face distance, not a screen-space outline.
 vec3 reach=(.5-abs(uvw-.5))*extent+step(vec3(.7),n)*88.;
 float edge=min(min(reach.x,reach.y),reach.z);
 float bevel=1.-smoothstep(.0001,.0067,edge);
 if(matId!=0&&matId!=16&&matId!=3)shade+=vec3(.047,.043,.038)*bevel*grainVis*(.32+gloss);
 fc=vec4(max(vec3(0.),shade),1.);
}
