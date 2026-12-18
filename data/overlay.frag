#version 330
in vec2 uv; uniform sampler2D panel; out vec4 fc;
void main(){fc=texture(panel,vec2(uv.x,1.-uv.y));}