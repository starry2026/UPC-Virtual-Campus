// @shelter
uniform sampler2D floorImage;
uniform vec2 viewportPx;
uniform float floorAmount;
float stableRand(vec2 coord){return fract(52.982*fract(dot(coord,vec2(.06711056,.00583715))));}
vec2 rainRings(vec2 coord,float speed){
 vec2 id=floor(coord);
 float r=stableRand(id);
 vec2 centre=vec2(.23,.22)+vec2(fract(56.7*r),fract(9.37*r))*.55;
 vec2 delta=fract(coord)-centre;
 float dist=length(delta);
 float age=fract(speed*(1.12+.89*fract(r*14.))+r*8.);
 float d=dist-age*.297;
 float ripple=sin(d*141.)*exp(-42.*abs(d))*smoothstep(.002,.064,age)*(1.-smoothstep(.2,.87,age));
 return delta/max(.001,dist)*ripple;
}
float glassTracks(vec2 uv0){
 vec2 v=uv0*vec2(12.,.91);
 float lane=floor(v.x);
 float hash=stableRand(vec2(lane,131));
 v.y+=time*(.115+.41*hash)+hash*3.;
 float x=fract(v.x)-.5+.073*sin(uv0.y*13.+lane)+.031*sin(v.y*28.);
 float y=fract(v.y);
 float bead=(1.-smoothstep(.02,.14,abs(x)))*(1.-smoothstep(.004,.016,abs(y-.14)));
 float stream=(1.-smoothstep(.002,.047,abs(x)))*(1.-smoothstep(.12,.8,y))*smoothstep(.124,.16,y);
 return (.45*stream+bead)*smoothstep(.26,.68,hash);
}
vec3 weatherSurface(vec3 color,vec3 n,vec3 dir,float distance0,float pixel,float lit,vec2 uv0,vec4 foliage){
 float rain=climate.x, snow=climate.y;
 bool glassPane=M==3||M==8||M==26||M==30;
 float up=clamp(n.z,0.,1.);
 float closeUp=1.-smoothstep(18.,73.,distance0);
 vec3 field=shelter(P.xy);
 float openSky=smoothstep(-.39,.01,P.z-field.x+.019);
 if(P.z<field.z-.39)openSky*=.79;
 if(P.z<1.9&&P.z<field.z-.14)openSky=max(.78,openSky);
 if(M==24)openSky=1.;
 // Height-derived occlusion around foundations, kerbstones and paving.
 if(M!=9&&M!=24&&M!=31&&M!=32&&M!=37){
  float shadow=(1.-field.y)*(.111+.112*up);
  color*=1.-shadow*smoothstep(-.164,.03,P.z-field.x+.03)*(1.-smoothstep(118.,324.,distance0));
 }
 if(rain+snow<.001)return color;
 float contrast=.69*rain+.56*snow;
 float beamFade=(1.-.22*max(0.,dot(n,sun))*lit*contrast);
 if(M!=7&&M!=32&&M!=37&&M!=31&&M!=23){
  color*=beamFade;
  color*=mix(vec3(1.),vec3(.874,.947,1.013),rain);
  color=mix(color,color*vec3(.952,.989,1.079)+vec3(.041,.044,.056),snow*.81);
 }
 if(glassPane&&rain>.001){
  if(closeUp>.01&&M!=26){
   float bead=glassTracks(uv0);
   float trail=noise(uv0*vec2(19.,1.25)+vec2(0,time*.32));
   color+=rain*closeUp*(.035*(trail-.55)+bead*vec3(.133,.166,.203))*(1.-smoothstep(.03,.088,pixel));
  }
  return color;
 }
 if(M==31||M==32||M==23||M==37||M==1||M==7||M==10||M==20||M==22)return color;
 bool road=M==38||M==39;
 bool hard=road||M==28||M==2||M==14||M==0||M==15||M==27;
 bool lawn=M==4&&P.z<6.;
 float wet=up*openSky;
 if(rain>.001){
  float pooling=fbm(P.xy*.48+vec2(3.14,.62))+.24*noise(P.xy*2.5);
  if(M==24||M==36||lawn){
   color*=mix(vec3(1.),vec3(.774,.841,.753),rain);
   color+=rain*vec3(.045,.077,.063)*pow(1.-abs(dot(n,dir)),3.);
  }else if(hard&&up>.68&&openSky>.02||M==9){
   float puddle=smoothstep(.554,.761,pooling);
   float film=rain*wet*mix(.31,.92,puddle);
   if(M==9)film=rain;
   vec2 rip=vec2(0.);
   if(distance0<53.){
    rip=rainRings(P.xy*2.3,time*1.21)+rainRings(P.xy*3.13+.69,time*1.43);
    rip*=closeUp*(1.-smoothstep(.018,.064,pixel));
   }
   vec2 rough=vec2(noise(P.xy*6.8),noise(P.xy*6.1+7.))-.5;
   rough=rough*.029*(1.3-puddle)+rip*.143;
   vec3 waterN=normalize(n+vec3(rough,0.));
   vec3 R0=reflect(dir,waterN);
   vec3 env=sky(R0);
   float fres=pow(1.-max(.0,-dot(dir,waterN)),3.4);
   float planarGain=floorAmount*(1.-smoothstep(.12,.67,abs(P.z-.136)))*(1.-smoothstep(80.,198.,distance0));
   if(planarGain>.01&&M!=9){
    vec2 coord=gl_FragCoord.xy/viewportPx;
    vec2 delta=rough*vec2(.076,.123);
    vec2 s=coord+delta;
    float valid=smoothstep(.0,.021,min(min(s.x,s.y),min(1.-s.x,1.-s.y)));
    vec2 w=(vec2(.65,1.)*(1.234+1.42*(1.-puddle)))/viewportPx;
    vec4 m=.52*texture(floorImage,s)+.24*(texture(floorImage,s-w)+texture(floorImage,s+w));
    vec3 reflection=m.rgb+(1.-m.a)*env;
    env=mix(env,reflection,valid*planarGain);
   }
   float spec=pow(max(0.,dot(sun,R0)),84.)*lit;
   vec3 reflected=env*(.83+.14*fres)+.12*spec*beam;
   if(M!=9)color*=1.-rain*wet*(.158+.112*puddle);
   color=mix(color,reflected,film*(.169+.68*fres));
   color+=film*(dot(rip,rip)*.186+spec*.035)*vec3(.78,.86,1.);
  }else if(abs(n.z)<.36){
   float run=fbm(uv0*vec2(2.8,.277));
   color*=1.-rain*(.089+.092*run+.083*exp(-max(.0,P.z)*1.3));
   color+=rain*vec3(.021,.03,.036)*pow(1.-abs(dot(n,dir)),4.);
  }
 }
 if(snow>.001&&M!=9&&M!=26&&M!=30){
  bool leaf=M==24;
  float cover=0.;
  float drifts=fbm(P.xy*.725)+.165*noise(P.xy*7.87);
  if(leaf){
   float leafTone=dot(foliage.rgb,vec3(.29,.59,.12));
   float clump=fbm(P.xy*3.42+P.z*4.73);
   float sprig=1.-fract(C.y*2.);
   float accumulated=smoothstep(.18,.85,.33*clump+.51*leafTone+.22*sprig+.18*max(.0,C.z-.6));
   cover=clamp(accumulated*(.28+.72*clamp(2.13*leafTone-.20,0.,1.)),.0,.81);
  }else if(!glassPane){
   float grade=smoothstep(.215,.888,up+.1*(drifts-.53));
   cover=grade*openSky;
   if(road){
    float sweep=fbm(P.xy*vec2(.49,.117)+21.9);
    cover*=.12+.563*smoothstep(.491,.798,.54*drifts+.51*sweep);
   }
   else if((M==28||M==2)&&P.z<2.37)cover*=.43+.49*smoothstep(.299,.695,drifts);
   else if(lawn)cover*=.79+.21*smoothstep(.293,.57,drifts);
   else if(P.z<.6&&M==27)cover*=.33;
   if(abs(n.z)<.36&&P.z<.34&&M!=36)cover=max(cover,.48*(1.-smoothstep(.11,.25,P.z))*drifts);
  }
  if(glassPane&&M==3){
   float lip=fract(windowUV.y*max(1.,floor(windowUV.a*255./16.)));
   cover=.36*(1.-smoothstep(.017,.046,lip))*step(.2,windowUV.a*255.)*drifts;
  }
  if(cover>.001){
   vec3 ambientSnow=orbit==0?vec3(.814,.869,.946):sqrt(fillLight)*.881+vec3(.134,.161,.201);
   float sugar=noise(P.xy*99.+P.z*.57)-.5;
   vec3 powder=ambientSnow*(.864+.121*drifts+.076*sugar*closeUp);
   powder+=sqrt(beam)*(.116+.081*up)*lit*max(.0,dot(n,sun));
   powder*=.784+.216*field.y;
   if(leaf){
    float value=clamp(dot(foliage.rgb,vec3(.34,.59,.07)),0.,1.);
    powder*=clamp(.245+1.68*value,.54,1.);
   }
   if(P.z<4.2)powder+=textureLod(paintMap,vec3(cell(P).xy,10.),0.).r*vec3(.25,.15,.076)*float(orbit!=0);
   color=mix(color,powder,min(.974,cover*snow));
  }
 }
 return color;
}
