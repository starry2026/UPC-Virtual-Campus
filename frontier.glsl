// Rendered on the sphere, all directions including the backward hemisphere.
// A very soft radial window eliminates the boundary of the Webb plate.
vec3 starField(vec3 d){
 vec3 g=d*basis(sight(float(mode)*61.4,mode==8?14.:26.));
 vec3 gal=textureLod(galaxy,sphere(g),.12).rgb;
 vec3 sp=textureLod(points,sphere(d),.14).rgb;
 vec3 neb=pow(gal,vec3(1.04))*vec3(.53,.525,.69);
 return vec3(.009,.012,.03)+neb+pow(max(vec3(0.),sp-.005),vec3(.81));
}
vec3 distantDust(vec3 d,vec3 dir,float angle){
 vec3 p=d*basis(dir);
 vec2 st=mat2(cos(angle),sin(angle),-sin(angle),cos(angle))*p.xy/(1.+max(0.,p.z));
 vec2 q=vec2(.5)+st*vec2(.76,-1.27);
 float att=1.-smoothstep(.09,.49,length((q-.5)*vec2(.999,1.)));
 float cap=att*smoothstep(.12,.66,p.z);
 if(cap<=0.)return vec3(0);
 vec3 c=textureLod(cloud,q,.2).rgb;
 float t=dot(c,vec3(.25,.59,.16));
 // Fade through the gas filaments instead of projecting an opaque photograph.
 return pow(max(c-.047,0.),vec3(1.39))*vec3(1.,.87,1.16)*cap*(.51+.49*t);
}
float crags(vec3 p){
 return clouds(p.xy+p.z*vec2(.73,-.86))*.55+clouds(p.yz+p.x*vec2(.27,.74))*.45;
}
float vein(float d,float w){return exp2(-abs(d)*w);}
vec3 planetDisk(vec3 bg,vec3 d,vec3 center,float radius,int kind,float tilt){
 mat3 b=basis(center);vec3 q=d*b;
 if(q.z<.23)return bg;
 float R=sin(radians(radius));
 float s=length(q.xy)/R;
 if(s>3.75)return bg;
 vec3 light=star*b;
 vec3 pole=normalize(vec3(-sin(tilt),cos(tilt),kind==7?.435:-.12));
 vec3 axis=vec3(0,0,1.);
 float t=q.z-sqrt(max(0.,R*R-dot(q.xy,q.xy)));
 vec3 n=normalize((q*t-axis)/R);
 float lightAngle=dot(n,light);
 float edge=smoothstep(1.-.0005/R,1.+.0005/R,s);
 vec3 limb=kind==5?vec3(.145,.72,1.):kind==6?vec3(1.,.264,.083):vec3(.527,.427,.97);
 float border=pow(1.-clamp(dot(n,-q),0.,1.),3.);
 float beam=pow(max(.0,lightAngle+.035),.62);
 float thin=.12+.88*smoothstep(-.42,.77,lightAngle);
 float outer=max(0.,s-1.);
 bg+=limb*(kind==6?thin+.36:thin)*(.238*exp(-outer*66.)+.079*exp(-outer*9.));
 if(s<1.008){
  vec3 u=normalize(cross(pole,axis));
  vec3 world=n*mat3(u,normalize(cross(pole,u)),pole);
  vec2 st=sphere(world);
  vec3 rockColor=textureLod(rock,st+vec2(.232,.0),1.46).rgb;
  vec3 ball;
  if(kind==7){
   vec3 strip=textureLod(gas,st+vec2(.083,0),.25).rgb;
   float col=dot(strip,vec3(.26,.62,.12));
   float stripe=strip.r-strip.b;
   vec3 pale=mix(vec3(.37,.283,.644),vec3(.19,.77,.821),smoothstep(.21,.79,col));
   pale=mix(pale,vec3(.946,.587,.647),smoothstep(.065,.233,stripe)*.84);
   float swirl=crags(world*7.);
   ball=pale*(.158+col*1.136)*(.16+1.18*beam)*(.936+.136*swirl);
   float dt=-dot(n,pole)/dot(light,pole);
   float sh=length(n+light*dt);
   if(dt>0.)ball*=1.-.55*smoothstep(1.29,1.36,sh)*(1.-smoothstep(1.89,2.21,sh));
  }else{
   vec3 w=world*3.9;
   float terrain=crags(w+.8);
   vec3 bend=vec3(terrain,crags(w+7.),crags(w+51.));
   float f1=crags(world*5.7+bend*.97);
   float f2=crags(world*13.3+bend*1.15);
   float fine=crags(world*49.+bend*3.7);
   float fissure=vein(f1-.506,141.)*smoothstep(.34,.58,terrain)+.547*vein(f2-.49,176.)*smoothstep(.47,.65,terrain);
   float belt=vein(f1-.506,26.)*smoothstep(.42,.65,terrain);
   vec3 earth=rockColor*(.48+terrain*.663+fine*.452);
   if(kind==5){
    vec3 slate=mix(vec3(.148,.314,.47),vec3(.74,.94,1.06),smoothstep(.39,.61,terrain));
    ball=(slate*earth*1.72+vec3(.023,.057,.106))*(.159+beam*1.18);
    ball+=(fissure*.87+.22*belt)*vec3(.203,.918,1.)*(1.07-.41*beam);
    ball+=smoothstep(.69,.94,abs(world.z)+.22*(fine-.5))*vec3(.69,.98,.96)*(.079+.59*beam);
   }else{
    vec3 basalt=mix(vec3(.12,.133,.177),vec3(.91,.472,.286),smoothstep(.4,.63,f1));
    ball=basalt*earth*(.32+1.67*beam);
    float hot=vein(f2-.453,57.)*smoothstep(.489,.61,f1)*smoothstep(.32,.55,fine);
    float burn=(fissure*1.66+hot*.69+.31*belt)*(.19+.87*smoothstep(.37,.62,fine))*(.36+.64*smoothstep(.0,.86,dot(n,-q)));
    burn*=.52+.48*smoothstep(.26,.53,f1);
    ball+=vec3(1.19,.237,.023)*burn+vec3(.729,.561,.16)*burn*burn;
    ball+=vec3(.184,.032,.013)*smoothstep(.43,.69,terrain)*(.4+.6*fine);
   }
  }
  ball+=limb*(.022+.52*border)*thin;
  bg=mix(ball,bg,edge);
 }
 if(kind==7){
  float den=dot(q,pole);
  float t0=pole.z/max(.0001,den);
  vec3 u=(q*t0-axis)/R;
  float w=length(u);
  if(w>1.26&&w<2.46&&(s>1.||t0<t)&&den>0.){
   float mass=smoothstep(1.26,1.49,w)*(1.-smoothstep(1.73,1.81,w));
   mass+=.75*smoothstep(1.856,1.883,w)*(1.-smoothstep(2.06,2.29,w));
   mass+=.44*(1.-smoothstep(.005,.026,abs(w-2.39)));
   float rib=.48+.28*noise(vec2(w*40.,2))+.18*noise(vec2(w*172.,0))+.08*noise(vec2(w*427.,4));
   rib*=.27+.73*smoothstep(.002,.007,abs(w-2.087));
   vec3 color=mix(vec3(.239,.658,.949),vec3(1.,.682,.841),smoothstep(1.4,2.28,w));
   float shadow=length(u+max(0.,dot(-u,light))*light);
   bg=mix(bg,(.16+.84*smoothstep(.946,1.03,shadow))*rib*color*1.25,.92*mass);
  }
 }
 return bg;
}
vec3 polarWind(vec3 d,float seed){
 if(d.z<.001)return vec3(0.);
 vec2 q=normalize(d.xy+.00001);
 vec2 p=mat2(.83,-.557,.557,.83)*q;
 float a=2.4*p.x+1.2*p.y+seed;
 float ridge=.259+.098*sin(a*3.1+.2)+.072*sin(a*1.7+.5)+.206*(clouds(p*4.+seed)-.5);
 p+=vec2(.139,-.021)*d.z+vec2(.008,.006)*sin(d.z*5.);
 float stream=noise(p*158.+seed)*.38+noise(p*46.+seed)*.33+noise(p*18.)*.29;
 float height=d.z-ridge;
 float shape=smoothstep(-.051,.034,height)*exp(-max(0.,height)*7.9);
 float tail=smoothstep(.05,.25,height)*exp(-max(.0,height-.216)*6.);
 float curtain=smoothstep(.025,.207,d.z)*(1.-smoothstep(.57,.9,d.z));
 float edge=(.68+.32*cos(a*2.))*(.3+1.46*stream)*(.16+1.09*clouds(q*5.+seed));
 return (shape*vec3(.079,.96,.632)+tail*vec3(.475,.118,.62))*curtain*edge;
}
// Artistic lensing model, with lensed arcs and a projected accretion disk.
vec3 accretion(vec3 d){
 vec3 axis=sight(7.,20.);vec3 r=d*basis(axis);
 vec2 a=mat2(.977,-.213,.213,.977)*r.xy;
 float R=sin(radians(6.85));
 vec2 p=a/R;float rad=length(p);
 if(r.z<.16||rad>7.)return starField(d);
 vec3 back=starField(normalize(d-axis*(.8/(rad*rad+.045))));
 back=mix(back,starField(d),smoothstep(4.5,7.,rad));
 float phi=atan(p.y,p.x);
 float bend=.199*sin(2.*phi);
 float arc=rad-(1.12+.37*max(.0,sin(phi))+.037*p.x);
 float arcWidth=.259+.035*sin(phi);
 float beam=clamp(.827-.273*p.x,.19,1.53);
 float line=1.-smoothstep(.0,.228,abs(arc));
 float dust=.435+.86*clouds(vec2(arc*29.,cos(phi)*7.+bend));
 float edge=exp(-abs(arc)*5.)*(.54+.46*line)*dust;
 float bendRow=.052+.158/(.69+p.x*p.x);
 float plane=p.y+bendRow;
 float spread=max(.079,.096+.034*abs(p.x));
 float orbit=length(vec2(p.x,plane/.19));
 float layers=clouds(vec2(orbit*12.+.3*phi,p.y*3.8))+.31*noise(vec2(orbit*120.,5.));
 float envelope=exp(-.157*orbit*orbit)*(.31+.99*layers);
 float disk=exp(-abs(plane)/spread)*envelope*2.37;
 disk*=.18+.82*smoothstep(.29,.98,abs(p.x));
 disk+=.575*exp(-abs(rad-1.071)*24.)*smoothstep(-.29,.42,-sin(phi));
 float backedge=exp(-abs(rad-1.024)*72.);
 float hole=smoothstep(.991,1.019,rad);
 float hot=beam*(edge*hole*1.36+disk+backedge*1.02);
 vec3 flare=vec3(1.,.446,.157)*hot+vec3(.94,.91,.68)*.284*hot*hot;
 flare+=vec3(1.,.309,.123)*exp(-abs(rad-1.09)*2.07)*.304*beam*hole;
 flare+=vec3(.37,.073,.095)*exp(-abs(plane)*1.54)*envelope*.85;
 return back*hole+flare;
}
vec3 frontier(vec3 d){
 vec3 bg=starField(d);
 vec3 mist;
 vec3 tint=vec3(1.);
 float inc=acos(clamp(dot(d,star),-1.,1.));
 if(mode==4){
  bg*=vec3(.88,.924,1.07);
  bg+=distantDust(d,sight(19.,37.),.36)*.42;
  bg+=distantDust(d,sight(-147.,66.),-.89)*.137;
  bg=planet(bg,d,sight(-18.,21.),8.27,4,-.135);
  bg=planet(bg,d,sight(161.,17.),12.4,4,.29);
  mist=vec3(.19,.247,.363);tint=vec3(.656,.864,1.);
 }else if(mode==5){
  bg*=vec3(.77,1.14,1.26);
  bg=planet(bg,d,sight(-20.,24.),2.8,2,.19);
  bg=planetDisk(bg,d,sight(12.,20.8),12.35,5,.21);
  bg=planet(bg,d,sight(-119.,25.),6.74,4,.63);
  bg+=(polarWind(d,1.13)*.72+polarWind(d,3.21)*.27)*(.78+.22*smoothstep(.91,.98,dot(d,sight(12.,20.8))));
  mist=vec3(.132,.311,.358);tint=vec3(.54,.924,1.);
 }else if(mode==6){
  bg=bg*vec3(1.16,.82,.95)+vec3(.234,.049,.071)*exp(-3.*max(0.,d.z));
  bg+=distantDust(d,sight(-69.,27.),-.64)*.27;
  bg=planetDisk(bg,d,sight(-9.,19.3),13.01,6,.44);
  bg=planet(bg,d,sight(16.,23.),3.17,2,-.68);
  bg=planet(bg,d,sight(126.,27.),6.,2,.52);
  mist=vec3(.523,.202,.141);tint=vec3(1.,.456,.173);
 }else if(mode==7){
  bg*=vec3(.944,.813,1.23);
  bg+=vec3(.18,.058,.34)*exp(-3.9*max(0.,d.z))*clouds(d.xy*2.9+1.);
  bg=planetDisk(bg,d,sight(6.,20.),11.12,7,-.676);
  bg=planet(bg,d,sight(-23.,17.),3.9,2,.4);
  bg=planetDisk(bg,d,sight(-143.,21.),8.8,5,.76);
  mist=vec3(.364,.218,.461);tint=vec3(1.,.719,.998);
 }else{
  bg=accretion(d)*vec3(1.,.986,1.1);
  bg+=vec3(.042,.031,.098)*exp(-2.*max(d.z,0.));
  bg=planet(bg,d,sight(-21.,24.),4.52,2,.52);
  bg=planetDisk(bg,d,sight(143.,26.),10.06,6,.23);
  mist=vec3(.232,.216,.311);tint=vec3(1.,.751,.515);
 }
 if(mode!=8)bg+=tint*(.76*exp(-inc*74.)+.32*exp(-inc*8.7)+1.-smoothstep(.003,.004,inc));
 float vapor=.73+.47*clouds(d.xy*4.5+d.z*vec2(2.,12.));
 float h=1.-exp(-max(0.,d.z+.011)*8.45/vapor);
 bg=mix(mist*vapor,bg,h);
 bg*=1.-.55*smoothstep(.0,.53,-d.z);
 // A shoulder in display space keeps the edge of the stars in gamut.
 vec3 t=max(bg-.76,vec3(0.));
 return min(bg,.76)+.24*(1.-exp(-t/.24));
}
