#version 330
in vec3 P,N,C;in vec3 tintC;flat in int M;
uniform vec4 cutaway;uniform float cutBase;uniform int interiorOn;
uniform vec3 eye,sun;uniform mat4 light;
uniform sampler2DShadow shadow;
uniform sampler2D noiseT,signboard,arts,lab,hero,clouds,lib,stoneTex,leaf,gateTex;
uniform float time;
// @threshold
out vec4 fc;
float noise(vec2 x){return texture(noiseT,x/512.).r;}
float fbm(vec2 x){return noise(x)*.5+noise(x*2.1)*.25+noise(x*4.4)*.15+noise(x*9.)*.1;}
// @celestial
float sunlit(vec3 p,vec3 normal){
 vec3 q=(light*vec4(p,1)).xyz*.5+.5;
 if(max(abs(q.x-.5),abs(q.y-.5))>.498)return 1.;
 float v=0.;
 vec3 plane=(light*vec4(normal,0.)).xyz*vec3(924.*924.,840.*840.,1500.*1500.);
 vec2 deriv=abs(plane.z)>.22*length(plane) ? -plane.xy/plane.z : vec2(0.);
 for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){
  vec2 off=vec2(x,y)/vec2(textureSize(shadow,0));
  v+=texture(shadow,q+vec3(off,dot(off,deriv)-.000081));
 }
 return v/9.;
}
float grain2(vec2 st){return textureLod(noiseT,(floor(st)+.5)/512.,0.).r;}
float grout(vec2 st,vec2 width){
 vec2 delta=clamp(fwidth(st),vec2(.0001),vec2(.8));
 vec2 phase=abs(fract(st+.5)-.5);
 vec2 seam=(1.-smoothstep(vec2(0.),width+.6*delta,phase))*min(vec2(1.),width/delta);
 return max(seam.x,seam.y);
}
in vec4 windowUV;
uniform vec3 probeSH[9];
// @physical
// @ggx
// @lighting
// @precipitation
void main(){
 if(cutaway.z>cutaway.x && P.z>cutBase && all(greaterThanEqual(P.xy,cutaway.xy)) && all(lessThanEqual(P.xy,cutaway.zw))){
  if(interiorOn!=0){
   if(openingA.x<.1||dot(P.xy-portalA.xy,vec2(-sin(portalA.w),cos(portalA.w)))>-.204)discard;
  }else if(openingA.x>.1&&sightline(P))discard;
 }
 vec4 foliage=vec4(1);
 if(M==24){foliage=texture(leaf,C.xy);if(foliage.a<mix(.29,.095,smoothstep(26.,150.,distance(P,eye))))discard;foliage.rgb/=foliage.a;}
 vec3 D=P-eye;float dist=length(D);D/=dist;
 vec3 n=normalize(N);if(dot(n,D)>0.)n=-n;
 vec3 c=C;vec3 R=reflect(D,n);float nd=max(0.,dot(n,sun));
 float lit=localSun(P,n,sunlit(P+n*.026,n))*(1.-.72*climate.x-.59*climate.y);
 float f=pow(1.-abs(dot(n,D)),4.);
 vec2 uv=vec2(abs(n.x)>abs(n.y)?P.y:P.x,P.z);
 float pixel=max(length(dFdx(P)),length(dFdy(P)));
 float detail=1.-smoothstep(.08,1.10,pixel);
 float fine=1.-smoothstep(.018,.29,pixel);
 if(M==0&&abs(n.z)>.7&&P.z<.08)c*=.92+.086*fbm(P.xy*1.3)+.073*noise(P.xy*53.);if(M==28){
 vec2 tile=vec2(P.x*.98,(P.y+190.)*1.37);tile.x+=.5*mod(floor(tile.y),2.);vec2 F=abs(fract(tile+.5)-.5);
 c*=.912+.095*noise(floor(tile))+.038*noise(P.xy*29.);
 vec2 fw=clamp(fwidth(tile),vec2(.001),vec2(.29));
 vec2 lines=(1.-smoothstep(vec2(.0),.009+fw*.77,F))*min(vec2(1.),vec2(.013)/fw);
 c*=1.-max(lines.x,lines.y)*.243;
 }
 if(M==38){
  vec2 q=P.xy;
  float resol=max(length(dFdx(q)),length(dFdy(q)));
  float gravel=(noise(36.*q)-.5)*(1.-smoothstep(.008,.037,resol));
  c*=.838+.16*fbm(q*.24)+.102*noise(q*4.4)+.27*gravel;
  c*=1.-.035*smoothstep(.66,.82,noise(q*.85));
 }
 if(M==39){
  vec2 matUV=P.xy;
  float grain=noise(matUV*94.);
  c*=.93+.08*noise(matUV*.48)+.16*(grain-.5)*fine;
  vec2 seam=abs(fract(matUV+.5)-.5);
  c*=1.-.17*fine*(1.-smoothstep(.0,.014,min(seam.x,seam.y)));
 }
 if(M==14){
 vec2 a=P.xy;
 c*=.77+.34*fbm(a*.38)+.069*noise(a*8.);
 c*=mix(1.,mix(.89,1.,smoothstep(.012,.04,fract(a.x*.39))),fine);
 }
 if(M==15||(M==0&&P.z>.11)||M==14){
  bool wall=abs(n.z)<.58;
  vec2 q=wall?vec2(dot(P.xy,vec2(n.y,-n.x)),P.z):P.xy;
  float streak=fbm(q*vec2(1.64,.176));
  float stone=.922+.135*fbm(q*.49)+.102*(streak-.5);
  float grain=(noise(q*61.)-.5)*fine+(noise(q*8.1)-.5)*detail;
  c*=stone+.065*grain;
  float weather=(1.-smoothstep(.19,2.8,P.z))*(wall?1.:0.);
  c*=1.-weather*(.14+.18*streak);
  if(wall && C.r-C.g>.182 && C.r>.49){
   vec2 brick=q/vec2(.26,.08);
   brick.x+=.5*mod(floor(brick.y),2.);
   float variation=(grain2(brick)-.5)*(1.-smoothstep(.012,.11,pixel));
   c*=vec3(.958,.928,.89);
   
  }else{
   vec2 tile=q/(wall?vec2(1.24,.816):vec2(2.4,1.18));
   if(!wall)c*=1.+.081*(grain2(tile)-.5)*detail-.145*grout(tile,vec2(.007,.009));
   if(!wall&&P.z>5.)c*=.955+.077*fbm(P.xy*.26);
  }
 }
 if(M==3||M==8){
  vec2 pt=uv/vec2(1.76,3.94);
  c*=.67+.396*grain2(pt);
  if(M==8)c*=mix(.43,1.07,smoothstep(.52,.54,fract(uv.y/3.6)));
 }
 if(M==6)c*=.93+.12*noise(vec2(uv.x*8.,uv.y));if(M==2){
  vec2 v=M==2?P.xy*.72:uv*3.;
  c*=.95+.08*noise(floor(v));
  if(min(fract(v.x),fract(v.y))<.038)c*=mix(.82,1.,smoothstep(20.,85.,dist));
 }
 if(M==36){
  vec2 wood=vec2(uv.x*51.+1.45*noise(uv*3.7),uv.y*6.3);
  float ridges=fbm(wood);
  c*=mix(1.,.59+.73*ridges+.174*noise(wood*2.9),1.-smoothstep(12.,56.,dist));
 }
 if(M==4||M==36)c*=.65+.47*fbm(P.xy*.87)+.16*noise(P.xy*24.);
 if(M==5)c*=.89+.22*noise(uv*24.);
 vec3 ambient=vec3(.555,.617,.681)*(.914+.136*n.z);
 vec3 direct=vec3(.735,.668,.548)*lit*nd;
 if(orbit!=0){ambient=sqrt(fillLight)*(.914+.136*n.z);direct=sqrt(beam)*.65*lit*nd;}
 vec3 color=c*(ambient+direct);
 // Measured bay coordinates survive turns in an irregular footprint.
 if(M>=40 && M<=46){
  vec2 grid=C.xy*vec2(128.,64.);
  vec2 slot=floor(grid);
  vec2 tile=fract(grid);
  float block=floor(C.z*255.+.5);
  float pick=grain2(vec2(block,94.));
  float pane=grain2(slot+vec2(3.*block,173.));
  float side=grain2(vec2(slot.x,block));
  bool commercial=(M==45 || M==46 || M==44 || M==41) && grid.y<1.;
  bool curtainwall=M==41;
  vec3 plaster=mix(vec3(.786,.738,.647),vec3(.798,.823,.811),pick);
  if(M==42||M==46)plaster=mix(vec3(.693,.441,.336),vec3(.896,.838,.717),smoothstep(.06,.8,pick));
  if(M==43)plaster=mix(vec3(.652,.681,.643),vec3(.81,.619,.493),pick);
  if(M==44)plaster=mix(vec3(.458,.57,.624),vec3(.73,.756,.71),pick);
  if(curtainwall)plaster=mix(vec3(.21,.283,.33),vec3(.409,.535,.562),pick);
  if(M==40 && mod(slot.x+block,4.)<1.)plaster*=vec3(.72,.685,.632);
  if(grid.y<1. && !commercial)plaster*=vec3(.732,.746,.757);
  vec2 sizeW=vec2(.28+.049*pick,.286);
  if(M==40)sizeW=vec2(.341,.302);
  if(M==43)sizeW=vec2(.372,.296);
  if(M==44)sizeW=vec2(.402,.18);
  if(curtainwall)sizeW=vec2(.467,.385);
  if(commercial)sizeW=vec2(.445,.362);
  float sill=commercial?.471:(M==44?.605:.532);
  vec2 T=tile-vec2(.5,sill);
  vec2 edges=sizeW-abs(T);
  float margin=min(edges.x,edges.y);
  float aa=clamp(.53*max(fwidth(grid).x,fwidth(grid).y),.001,.23);
  float glass=smoothstep(.007-aa,.007+aa,margin);
  float recess=1.-smoothstep(-.031-aa,.001+aa,margin);
  float line=1.-smoothstep(.009-aa,.01+aa,min(abs(T.x),abs(T.y-sizeW.y*.39)));
  float horizontal=1.-smoothstep(.012-aa,.017+aa,abs(tile.y-.034));
  float border=1.-smoothstep(.01-aa,.037+aa,abs(margin));
  float shade=1.-.197*horizontal-.36*border-.084*recess*step(-.064,margin);
  c=plaster*(.945+.048*side+.024*noise(uv*7.));
  vec3 wall=c*(ambient+direct)*shade;
  vec3 coat=mix(vec3(.083,.164,.203),vec3(.228,.291,.306),pick);
  vec3 beyond=mix(vec3(.117,.185,.193),sky(R)*vec3(.606,.761,.81),smoothstep(-.19,.119,R.z+.047*noise(uv*.15)));
  vec3 inside=coat*(ambient+.46*direct)*(.66+.614*pane);
  float fabric=smoothstep(.674,.874,pane)*step(tile.x,.32+side*.5)*step(.24,T.y+.463);
  inside=mix(inside,vec3(.59,.55,.462)*(ambient+.36*direct),.68*fabric);
  vec3 paneC=mix(inside,beyond*(.755+.376*side),min(.91,(curtainwall?.487:.259)+.55*f));
  float glow=orbit==0?.022+.163*climate.x:(orbit==2?.63:orbit==1?.16:.91);
  float occupancy=smoothstep(commercial?.148:.593,commercial?.31:.729,pane);
  vec3 lightCol=mix(vec3(1.12,.724,.393),vec3(.616,.804,.946),smoothstep(.891,.967,pane));
  paneC+=glow*lightCol*occupancy*(.655+.27*step(.06,T.y))*(1.-.43*fabric);
  paneC*=1.-.214*step(sizeW.y-.073,T.y)*detail;
  paneC=mix(paneC,vec3(.183,.217,.216)*(ambient+.64*direct),max(line*.85,border*.93)*detail);
  float small=smoothstep(.19,.56,aa+pixel*.067);
  color=mix(wall,paneC,mix(glass,4.*sizeW.x*sizeW.y,small));
  color*=.759+.241*smoothstep(.06,2.94,grid.y);
 }
 if(M==15||M==0||M==28||M==14){
  color+=vec3(.064,.051,.036)*c*(1.-abs(n.z))*exp(-max(P.z,0.)*.115);
  color+=lit*vec3(.061,.055,.048)*pow(max(dot(reflect(D,n),sun),0.),16.);
 }
 if(M==10)color=c*(.51+.5*lit*(nd+.51))*(.82+.36*noise(uv*6.));
 if(M==3||M==8){
  float packedCount=round(windowUV.a*255.);
  vec2 repeatPanes=vec2(mod(packedCount,16.),floor(packedCount/16.));
  vec2 paneUV=packedCount>0.?windowUV.xy*repeatPanes:uv/vec2(2.14,3.52);
  float v=packedCount>0.?fract(windowUV.z+.786*floor(paneUV.y)+.287*floor(paneUV.x)):grain2(paneUV+vec2(7.,73.));
  vec2 pane=fract(paneUV);
  float blind=smoothstep(.58,.82,v)*smoothstep(.545+.17*v,.56+.17*v,pane.y);
  float slat=(.94+.06*cos(uv.y*83.))*detail+1.-detail;
  vec3 inside=mix(c*.50+vec3(.021,.032,.042),vec3(.51,.48,.411)*slat,blind*.78);
  vec3 rr=normalize(R+vec3(.009*(v-.5),.009*(grain2(paneUV+8.)-.5),.006*(noise(uv*.31)-.5)));
  if(climate.x>.01&&dist<61.){
   float wetFilm=glassTracks(uv);
   rr=normalize(rr+vec3(n.y,-n.x,.52)*(.043*wetFilm*climate.x));
  }
  float az=atan(rr.x,rr.y);
  float skyline=grain2(vec2(az*7.,9.));
  vec3 above=sky(rr)*vec3(.74,.842,.936);
  vec3 below=mix(vec3(.145,.216,.195),vec3(.349,.378,.359),smoothstep(-.55,-.08,rr.z));
  below*=.89+.19*noise(vec2(az*32.,rr.z*18.));
  vec3 reflection=mix(below,above,smoothstep(-.038,.056,rr.z-.096*skyline+P.z*.00145));
  reflection=reflectedScene(P,n,rr,reflection,dist,.19);
  reflection=planar(P,n,reflection,rr,v)*vec3(.79,.924,.984);
  vec2 gaze=vec2(dot(D,vec3(n.y,-n.x,0.)),D.z)/max(.23,abs(dot(D,n)));
  vec2 backWall=fract(pane+gaze*vec2(.55,.28));
  float opening=smoothstep(.01,.08,backWall.x)*(1.-smoothstep(.89,.99,backWall.x));
  inside+=vec3(.093,.09,.079)*opening*(1.-blind)*detail;
  inside+=vec3(.193,.127,.058)*smoothstep(.88,.92,backWall.y)*step(.8,v)*(1.-blind)*detail;
  float blindAmount=smoothstep(.696,.745,v)*(1.-smoothstep(v-.031,v+.012,pane.y));
  vec3 shadeFabric=mix(vec3(.304,.323,.347),vec3(.736,.691,.586),smoothstep(.79,.97,v));
  inside=mix(inside,shadeFabric*slat,.62*blindAmount*detail);
  float on0=smoothstep(.503,.731,v)*smoothstep(1.3,2.72,P.z);
  float activity=(orbit==0?.076+.211*climate.x:orbit==2?.552:.849)*on0;
  if(M==3&&packedCount>0.&&dist<138.){
   vec3 roomColor=behindGlass(pane,gaze,v,c,blind,detail,activity);
   inside=mix(inside,roomColor,.902*(1.-smoothstep(64.,138.,dist)));
  }
  float fresnel=clamp(.285+.57*f+.131*v-.081*blindAmount+.047*climate.x,.219,.924);
  float transmittance=1.-.078*smoothstep(.56,.998,f);
  vec3 panelLight=ambient+.22*direct+vec3(.17,.182,.209);
  color=mix(inside*mix(panelLight,vec3(.973,.976,.986),activity)*transmittance,reflection,fresnel);
  color*=.825+.175*lit;
  float mullion=grout(paneUV,vec2(.016,.009));
  float bevel=grout(paneUV+vec2(.007,.004),vec2(.005,.002));
  color*=1.-.35*mullion;
  color+=vec3(.097,.108,.117)*bevel*mix(.39,1.,lit);
  color*=1.-.19*detail*(1.-smoothstep(.0,.089,1.-pane.y));
  if(M==3&&packedCount>0.)color=glassRim(color,pane,pixel,lit,noise(uv*vec2(14.,.38)),climate.x);
  if(orbit!=0||climate.x+climate.y>.01){
   float night=orbit==0?.43*climate.x+.294*climate.y:orbit==2?.56:orbit==3?.98:1.19;
   vec3 windowLight=mix(vec3(.95,.662,.38),vec3(.61,.789,.957),smoothstep(.825,.987,v));
   vec2 deep=pane+gaze*vec2(.33,.266);
   float inner=step(0.,deep.x)*step(deep.x,1.)*step(0.,deep.y)*step(deep.y,1.);
   float curtains=(1.-smoothstep(.12,.154,pane.x))+.7*smoothstep(.847,.887,pane.x);
   float lintel=1.-.61*smoothstep(.86,.98,pane.y);
   float lum=smoothstep(.61,.76,v)*step(1.66,P.z)*smoothstep(.0,.12,1.-abs(n.z));
   if(M==8)lum*=.46*(1.-smoothstep(.10,.76,pixel));
   else lum*=mix(1.,.51,smoothstep(.14,.82,pixel));
   float edge=1.-grout(paneUV,vec2(.012,.015));
   float screen=step(.91,fract(v*17.4))*smoothstep(.28,.31,deep.x)*(1.-smoothstep(.54,.57,deep.x))*smoothstep(.22,.241,deep.y)*(1.-smoothstep(.36,.382,deep.y));
   color+=vec3(.129,.221,.276)*screen*detail*lum*inner;
   float led=(1.-smoothstep(.015,.05,abs(deep.y-.835)))*step(abs(deep.x-.5),.28)*inner;
   vec3 room=windowLight*night*lum*edge*lintel*(.28+.31*inner+.41*led)*(1.-.51*curtains);
   color+=room*(M==3&&packedCount>0.?.465:1.)*(1.-.59*f)*(.76+.13*sin(P.z*.7))*(1.-.33*blind);
  }
  if(M==8){
   vec3 skylineWall=vec3(.75,.763,.727)*(.72+.28*lit);
   if(orbit!=0)skylineWall*=sqrt(fillLight)*1.16;
   color=mix(color,skylineWall,.6*smoothstep(.59,.68,fract(uv.x*.19)));
  }
 }
 if(M==20||M==21||M==22){
 vec3 albedo=M==20?texture(hero,C.xy).rgb:(M==21?texture(stoneTex,C.xy).rgb:texture(lib,C.xy).rgb);
 color=albedo*(M==20?vec3(.81,.88,.955)+.17*lit*nd:(M==21?vec3(.865,.875,.912)+.19*lit*nd:vec3(.94,.97,1.)+.14*lit*nd));
  if(M==20||M==22){
   float glass=1.-smoothstep(.351,.671,dot(albedo,vec3(.236,.702,.062)));
   vec2 q=vec2(dot(P.xy,vec2(n.y,-n.x)),P.z);
   vec4 granite=texture(paintMap,vec3(q*.799,17.));
   float thermal=fbm(q*vec2(1.35,.204));
   vec3 rm=reflectedScene(P,n,R,sky(R)*vec3(.716,.843,.921),dist,.19);
   float stronger=glass*clamp(.263+f*.318,.0,.602);
   color=mix(color,rm,stronger);
   color*=1.+(1.-glass)*((granite.r-.5)*.414*fine+.097*(thermal-.5)-grout(q/vec2(1.21,.783),vec2(.006,.008))*.175*detail);
   color+=.038*f*sky(R);
  }
  if(M==20&&P.x>182.&&P.x<254.&&P.y< -110.&&P.y> -175.){
   // E block uses repeated 2.154 m bays and 3.98 m storeys.
   vec2 bay=vec2((P.x-193.4)/2.15386,(P.z-.214)/3.98);
   float rand0=grain2(bay+vec2(6.,113.));
   vec2 gls=fract(bay);gls.x=clamp(gls.x*1.587,0.,1.);
   float vision=smoothstep(.143,.192,gls.y)*(1.-smoothstep(.901,.963,gls.y));
   float crossbar=1.-smoothstep(.006,.015+pixel*.129,abs(gls.y-.755));
   vec2 gaze=vec2(dot(D,vec3(n.y,-n.x,0.)),D.z)/max(.23,abs(dot(D,n)));
   vec3 back=behindGlass(gls,gaze,rand0,vec3(.166,.305,.362),.2,detail,(orbit==0?.073:.761)*smoothstep(.56,.716,rand0));
   vec3 rr=reflectedScene(P,n,R,sky(R)*vec3(.486,.672,.791),dist,.202);
   rr=planar(P,n,rr,R,rand0);
   vec3 atrium=mix(back*(ambient+.165),rr*vec3(.688,.828,.95),clamp(.357+.519*f+.077*rand0,.0,.94));
   color=mix(color,atrium,vision*(.824-.071*rand0));
   color*=.814+.186*vision;
   color=mix(color,vec3(.235,.302,.352)*(.72+.42*lit),crossbar*detail*.847);
  }
 if(M==21&&C.y<.69&&abs(n.y)<.42)color=mix(color,vec3(.58,.36,.221)*(.84+.3*nd*lit),.55);
 }
 if(M==24){
 float canopy=.46+.23*nd+.207*(1.-abs(dot(n,D)))+.19*clamp(C.z,0.,1.);
 color=foliage.rgb*tintC*C.z*(vec3(.556,.642,.712)+lit*vec3(.826,.71,.507)*canopy);
 color+=lit*pow(max(0.,dot(sun,D)),3.7)*foliage.rgb*vec3(.269,.276,.097);
 color+=lit*.049*vec3(.99,.94,.341);
 }

 if(M==23){
 vec3 h=texture(gateTex,C.xy).rgb;
 float ink=smoothstep(-.082,-.012,h.r-h.g);
 if(C.y>.649&&C.y<.688&&C.x>.30&&C.x<.74)ink=max(ink,smoothstep(.55,.702,h.r));
 
 color=mix(h*vec3(.51,.95,1.104),h*vec3(1.138,1.11,1.1),ink)*(.834+.198*nd);
 color+=vec3(.03,.03,.03)*max(n.z,0.);
 color+=.17*ink*vec3(.92,1.,1.);
 if(C.y>.646&&C.y<.688&&C.x>.296&&C.x<.741)color+=vec3(.54,.41,.34)*smoothstep(.471,.629,h.r)*smoothstep(-.15,-.06,h.r-h.g);
 color+=.06*pow(max(0.,dot(R,sun)),9.);
 
 }
 if(M==31 || M==32){
   vec4 crest=texture(lab,C.xy);
   vec3 face=M==31?texture(arts,C.xy).rgb:mix(vec3(.164,.285,.383),crest.rgb,crest.a);
   color=face*(M==31?vec3(1.16,1.13,1.08):vec3(1.02,1.02,1.04))*(.85+.17*lit);
 }
 if(M==37)color=texture(signboard,C.xy).rgb*(.86+.15*nd*lit);
 if(M==25){
 float grain=noise(uv*71.);
 vec3 refl=R.z>0.?sky(R):vec3(.19,.255,.263);
 color=c*(.64+grain*.477)+.053*refl+.081*f;
 }
 if(M==26)color=mix(vec3(.089,.308,.36),reflectedScene(P,n,R,sky(R),dist,.09)*vec3(.71,.89,.98),.63+.29*f);
 if(M==27){
 color=C*(vec3(.379,.431,.485)+.668*nd*lit)+.149*sky(R)+.48*pow(max(dot(sun,R),0.),21.)*detail;
 }
 if(M==29)color=vec3(.274,.593,.614)*(.96+.069*noise(uv*16.));
 if(M==30){
 color=vec3(.095,.193,.218)+sky(R)*vec3(.217,.293,.286)*(.68+f);
 if(R.z<.03)color*=.79+.2*noise(R.xy*13.);
 }
 if(M==7)color=vec3(.99,.60,.08);if(M==1){if(length(P-vec3(-2.7,0,13.59))<1.14)R=reflect(D,normalize(P-vec3(-2.7,0,13.59)));
  color=R.z<0.?mix(vec3(.082,.156,.117),vec3(.55,.526,.47),smoothstep(.15,.48,-R.z+.22*noise(R.xy*20.))):sky(R);
 color*=vec3(.949,.931,.9)*(.78+.22*smoothstep(.04,.24,abs(R.z)));
 color+=.18*pow(1.-abs(dot(n,D)),7.);
  color*=.66+.32*lit;color+=.11*noise(R.xy*11.)*smoothstep(-1.,-.1,R.z);
  color+=vec3(1,.87,.69)*pow(max(0.,dot(R,sun)),52.);
  vec3 sph=(P-vec3(-2.7,0,13.59))/1.109;
  if(length(sph)<1.05){
   vec2 coord=vec2(419.,147.)+vec2(sph.x,-sph.z)*34.;
   color=mix(color,texture(stoneTex,coord/vec2(1024.,682.)).rgb,.72*clamp(-D.y*-1.,0.,1.));
  }
 }
 if(M==9){
  vec2 v=P.xy*vec2(.37,1.18);
  float a=fbm(v*.19+time*.24);
  float b=noise(v+time*.58);
  vec3 w=normalize(vec3(.13*(a-.5),.19*(b-.5)+.11*(noise(v*.52-time*.6)-.5),1));
  R=reflect(D,w);
  color=mix(vec3(.012,.364,.55),vec3(.169,.599,.712),a);
  float sheen=pow(max(.0,1.-abs(dot(D,w))),4.);
  color=mix(color,vec3(.88,.938,.966),sheen*.58);
  color+=vec3(1.,.86,.55)*(pow(max(0.,dot(R,sun)),155.)*1.75+.125*pow(max(0.,dot(R,sun)),12.));
  color+=.103*b+.11*a-.114;
 vec2 U=vec2(.54+.21*abs(fract(P.x*.00042)*2.-1.),.396+.036*noise(P.xy*.003)+.031*b);
 color=mix(color,sky(R)*vec3(.60,.96,1.),.17);
 }
 if(P.x>187.1 && P.x<257.4 && P.y>27.35 && P.y<85.45 && P.z>5.55 && P.z<10.67){
  vec2 lamp=vec2(mod(P.x-214.5,9.)-4.5,mod(P.y-25.,12.)-6.);
  float glow=exp(-.092*dot(lamp,lamp));
  color*=vec3(1.29,1.23,1.12)+.16*glow;
  if(P.z>10.15&&M==0)color=vec3(1.,.97,.84);
 }
 if(M==0||M==2||M==14||M==15||M==28||M==38||(M==27&&P.z>.315)||(M==4&&abs(n.z)>.74&&P.z<6.)){
  color=finishSurface(c,n,D,P,M,dist,lit,uv,pixel);
 }
 if(orbit!=0){
  if(M==9){
   color=mix(haze*.19,sky(R)*vec3(.78,.829,.92),.38+.57*pow(1.-abs(R.z),3.))+.042*(noise(P.xy*6.+time)-.5);
   color+=beam*pow(max(0.,dot(R,sun)),155.)*1.73;
  }
  if(M==24||M==36||M==4&&P.z>5.9||M==20||M==22||M==31||M==23||M==34||M==35||M==21||M==10){
   color*=mix(sqrt(fillLight/vec3(.306,.366,.456)),sqrt(beam),.73*nd*lit);
  }
  if(M==37)color*=vec3(.988,.926,.835)*(orbit<9?1.:.76);
  if(orbit>=9&&M==23){
   vec3 panel=texture(gateTex,C.xy).rgb;
   float letters=smoothstep(.408,.685,dot(panel,vec3(.38,.45,.17)))*smoothstep(-.108,-.032,panel.r-panel.g);
   float band=exp(-.58*(P.z-.527));
   float fan=.89+.11*cos(4.18879*P.x)*band;
   color+=vec3(.325,.235,.151)*band*fan;
   color+=vec3(.953,.784,.546)*letters*(.43+.37*band);
  }
  if(orbit>=9&&M==30&&abs(P.x)<27.&&P.y< -185.&&P.y> -195.){
   float interior=.53+.47*sin(P.x*1.218)*sin(P.y*.82);
   color+=vec3(.349,.245,.153)*interior*smoothstep(.82,1.57,P.z);
  }
  if(M==27){
   bool lamp=(distance(C,vec3(235,233,222)/255.)<.006&&P.z>8.3&&P.z<8.55)
       ||distance(C,vec3(248,240,209)/255.)<.004||distance(C,vec3(236,234,220)/255.)<.004
       ||distance(C,vec3(255,241,199)/255.)<.004;
   if(lamp)color=vec3(1.84,1.47,1.06)*(orbit==2?.674:1.);
  }
  if(P.z<5.5&&P.x>-620.&&P.x<625.&&P.y>-302.&&P.y<804.&&M!=9&&M!=24){
   vec4 pools=textureLod(paintMap,vec3(cell(P).xy,10.),0.);
   float spill=pools.r;
   if(orbit>=9){
    float uplight=.39+.61*max(0.,n.z);
    float fall=1.-smoothstep(.61,5.5,P.z);
    float direct=pools.g*.89+1.19*pools.b+.477*pools.a;
    float wet=climate.x*(.47+.67*pow(max(.0,1.-abs(D.z)),3.));
    color+=(.21+.82*c)*uplight*fall*direct*vec3(.821,.596,.347)*(1.+wet);
    spill*=.43;
   }
   float strength=(1.-smoothstep(.0,5.5,P.z))*spill*(orbit==2?.51:1.);
   color+=(.24+.76*max(0.,n.z))*(.29+.68*c)*strength*vec3(.493,.324,.154);
  }
 }
 if(orbit>=9&&M!=9&&M!=23&&M!=24&&M!=37){
  if(abs(P.x)<42.&&abs(P.y+190.)<11.4&&P.z<11.){
   vec2 nearDoor=vec2(abs(P.x)-21.6,P.y+190.);
   vec2 shine=vec2(abs(P.x)-14.6,P.y+190.);
   float glass=exp(-dot(shine,shine)*.012)*smoothstep(.17,5.4,P.z);
   color+=vec3(.315,.233,.161)*exp(-dot(nearDoor,nearDoor)*.023)*(.242+.743*max(.0,-n.z));
   color+=vec3(.268,.221,.155)*(.84+.16*sin(abs(P.x)*.794))*glass;
  }
  if(P.z<17.&&P.z>2.4&&P.x>-620.&&P.x<625.&&P.y>-302.&&P.y<804.){
   vec4 pools=textureLod(paintMap,vec3(cell(P).xy,10.),0.);
   float uplight=pools.b*exp(-.249*abs(P.z-3.1))+.297*pools.g*exp(-.187*abs(P.z-5.));
   float gain=smoothstep(2.4,3.51,P.z)*(1.-smoothstep(12.,17.,P.z));
   float shine=.411+.338*max(0.,-n.z)+.182*abs(n.x+n.y);
   color+=vec3(.819,.573,.342)*uplight*shine*gain*(.281+.703*c)*(M==3?.32:1.);
  }
 }
 if(orbit==10&&P.y>563.){
  vec2 under=(P.xy-vec2(-62.,839.))/vec2(148.,186.);
  color+=vec3(.086,.273,.333)*exp(-dot(under,under))*(.37+.63*max(n.z,0.))*(.5+.47*c);
 }
 if(exposureUV.x>1.){
  vec2 e=enclosure();
  float ao=1.-e.x,shade=1.-e.y;
  float weight=(M==3?.66:M==27?.75:1.)*(1.-.52*lit*nd);
  float bowl=clamp((.583*ao+.224*shade)*weight,0.,.522);
  color*=1.-bowl*(1.-.31*smoothstep(144.,564.,dist));
  color+=vec3(.042,.027,.013)*ao*max(.0,1.-n.z)*(.42+.58*lit);
 }
 if(openingA.x>.1&&dist<21.5&&M!=24&&M!=3&&M!=8)color+=doorwaySpill(P,n,D,c);
 color=weatherSurface(color,n,D,dist,pixel,lit,uv,foliage);
 if(M==10)color*=vec3(.885,.912,.91);float mist=1.-exp(-dist*.000295); mist*=1.-.41*smoothstep(190.,1240.,eye.z);
 if(M==4||M==24||M==36)color=mix(color,vec3(dot(color,vec3(.27,.62,.11))),.139)*vec3(.965,.961,.991);
 if(M==9)mist*=.71;
 if(orbit!=0)mist*=orbit==2?1.57:orbit==1?.54:.735;
 float weatherFog=(.00159*climate.x+.00217*climate.y)*(1.-.65*smoothstep(110.,750.,eye.z));
 mist=1.-(1.-mist)*exp(-dist*weatherFog);
 color=mix(color,fogTint()+.086*pow(max(dot(D,sun),0.),6.)*(1.-.8*(climate.x+climate.y)),min(1.,mist));
 gl_FragDepth=log2(1.+1./gl_FragCoord.w)/log2(14001.);
 fc=vec4(pow(max(color,vec3(.001)),vec3(2.2)),M==26?.465:1.);
}
