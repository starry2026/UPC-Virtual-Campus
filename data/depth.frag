#version 330
in vec3 C;flat in int M;uniform sampler2D leaf;
void main(){if(M==26)discard;if(M==24 && texture(leaf,C.xy).a<.31)discard;}