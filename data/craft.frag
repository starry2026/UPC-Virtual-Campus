#version 330
in vec3 p,localP;
flat in vec3 n,tag;
uniform vec3 eye,sun,haze;
uniform float time;
uniform vec2 climate;
out vec4 fc;
float hash(vec2 st){
 vec3 q=fract(vec3(st.xyx)*vec3(.1031,.1030,.0973));
 q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);
}
void main(){
 vec3 toEye=eye-p;
 float dist=length(toEye);
 vec3 V=toEye/dist,N=dot(n,V)<0.?-n:n;
 vec2 q=localP.xy*vec2(1.,1.89036);
 float r=length(q),az=atan(q.y,q.x);
 float fres=pow(1.-clamp(dot(N,V),0.,1.),3.);
 float key=max(0.,dot(N,sun));
 vec3 albedo=tag.x<.5?vec3(.29,.343,.39):tag.x<1.5?vec3(.422,.485,.494):tag.x<2.5?vec3(.435,.389,.316):tag.x<3.5?vec3(.23,.245,.268):vec3(.376,.42,.447);
 vec2 deck=vec2((az/6.2831853+.5)*184.,r/7.6);
 deck.y+=floor(deck.x)*.283;
 float weather=climate.x+climate.y;
 vec2 guard=max(vec2(.0001),fwidth(deck));
 vec2 fillet=abs(fract(deck+.5)-.5);
 vec2 joint=(1.-smoothstep(guard*.24,guard*.78+.009,fillet))*(1.-smoothstep(vec2(.128),vec2(.74),guard));
 float seams=max(joint.x,joint.y);
 float pattern=.847+.229*hash(floor(deck));
 float machining=sin(az*668.)*sin(r*.58)*(1.-smoothstep(0.,.32,guard.x));
 float rim=max(0.,dot(reflect(-V,N),sun));
 float core=exp(-r*.0167)*max(0.,-N.z);
 vec3 color=albedo*tag.y*pattern*(1.+.055*machining-.44*seams);
 color*=vec3(.297,.383,.461)+.42*max(N.z,0.)+vec3(.69,.932,.995)*key;
 color+=vec3(.262,.449,.499)*core;
 color+=vec3(.65,.965,1.)*(fres*(.051+.139*key)+pow(rim,62.)*.442);
 if(tag.x>5.5){
  float pulse=1.+.131*sin(time*.741-r*.061+az*2.);
  color=(tag.x<6.5?vec3(.39,1.123,1.269):vec3(1.28,.719,.296))*tag.y*pulse;
 }
 float fog=(.000265+.00081*climate.x+.00107*climate.y)*dist;
 color=mix(color,haze+vec3(.055,.066,.068)+weather*.051,1.-exp(-fog));
 gl_FragDepth=log2(1.+1./gl_FragCoord.w)/log2(14001.);
 fc=vec4(pow(max(color,vec3(.001)),vec3(2.2)),1.);
}
