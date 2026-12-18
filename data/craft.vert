#version 330
in vec3 hull,axis,params;
uniform mat4 vp;
out vec3 p,localP;
flat out vec3 n,tag;
// @arrival
void main(){
 localP=hull;n=axis;tag=params;
 p=visitor()+hull;gl_Position=vp*vec4(p,1.);
}
