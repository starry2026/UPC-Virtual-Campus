uniform vec4 portalA,openingA;
bool sightline(vec3 P){
 vec2 X=vec2(cos(portalA.w),sin(portalA.w)),Y=vec2(-X.y,X.x);
 vec3 ray=eye-portalA.xyz,hit=P-portalA.xyz;
 float front=dot(ray.xy,Y)+.200;float back=dot(hit.xy,Y)+.200;
 if(front>.0001||back<-.008||back-front<.00001)return false;
 vec3 at=mix(ray,hit,-front/(back-front));
 return at.z>.054 && at.z<openingA.y-.098 && abs(dot(at.xy,X))<openingA.x*.49;
}
