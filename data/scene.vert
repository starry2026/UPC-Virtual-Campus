#version 330
in vec4 paneCoord;
in vec4 shadeCode;out vec2 exposureUV;out vec4 windowUV;
in vec3 pos,nor,col;in float mat;in vec4 shift,tint;
out vec3 P,N,C;out vec3 tintC;flat out int M;
uniform mat4 vp; uniform float tick;
void main(){
 exposureUV=(shadeCode.xz+256.*shadeCode.yw)*(255./8.);
 windowUV=paneCoord;float r=tint.a;
 mat3 R=mat3(cos(r),sin(r),0,-sin(r),cos(r),0,0,0,1);
 P=R*pos*shift.w+shift.xyz; N=R*nor; C=col;tintC=tint.rgb; M=int(mat+.1);
 if(shift.w>1.2){
   float seed=tint.w;
   P.xy=shift.xy+(P.xy-shift.xy)*vec2(.99+.112*sin(seed*5.),1.+.103*cos(seed*3.));
 }
 if(M==24){
   float gust=sin(tick*1.45+P.x*.47+P.y*.29)+.41*sin(tick*2.64+P.z*.68);
   P.xy+=vec2(.022,.013)*gust*clamp((1.-fract(C.y*2.))*.93,.0,1.);
 }
  gl_Position=vp*vec4(P,1);
}