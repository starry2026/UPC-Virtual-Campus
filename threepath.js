// Door transforms use metres and share the sill and head height with passage.py.
const eyeH=1.637,sill=-.20,abs=Math.abs,cos=Math.cos,sin=Math.sin,len=Math.hypot;
const clamp1=v=>Math.max(0,Math.min(1,v));
function soft(t){t=clamp1(t);return t*t*(3-2*t)}
const turn=v=>Math.atan2(sin(v),cos(v));
const isLift=e=>e&&e.id>=123&&e.id<=125;
const half=e=>Math.max(.315,Math.min(.794,e.opening[0]*.447-.191,e.style===2?.606:.81));
let guide=null,ride=1,riding=0,head=0;
for(const d of data.doors){
 const a=data.buildings[d.b],p=data.plans[a.levels[d.floor]];
 d.jamb=p.exits.find(e=>e[0]===d.id).slice(1);
 d.sill=d.world.slice();if(isLift(d))d.sill[2]=d.out[2]+.034;
}
function local(e,X=x,Y=y){
 const [a,c,n,m]=e.jamb;return [-(X-a)*m+(Y-c)*n,(a-X)*n+(c-Y)*m]
}
function inner(e,u,v){
 const [a,c,n,m]=e.jamb;return [a-m*u-n*v,c+n*u-m*v]
}
function uv(e,X=cam.position.x,Y=cam.position.y){
 const [a,c,,r]=e.sill;return [(X-a)*cos(r)+(Y-c)*sin(r),(Y-c)*cos(r)-(X-a)*sin(r)]
}
function outer(e,u,v){
 const [a,c,,r]=e.sill;return [a+cos(r)*u-sin(r)*v,c+sin(r)*u+cos(r)*v]
}
function frameExit(){
 if(!b||flight!==null)return null;
 let best=1e6,e=null;
 for(const [i,X,Y,n,m]of q.exits){
  const d=data.doors[i],[u,v]=local(d),s=abs(u)*1.77+abs(v);
  if(q.open){if(abs(u)>3.71||v>5.84)continue}
  else if(q.hall){
   if(n&&(abs(y)>q.hall+.07||v>8.92))continue;
   if(m&&(abs(u)>q.W*.5-.055||v>q.D*.5+1.003))continue
  }else if(q.exits.length>1&&(abs(u)>5.89||v>6.38))continue;
  if(v>-.625&&s<best){best=s;e=d}
 }
 return e
}
function origin(e=frameExit()){
 if(!e)return b.base;
 const [a,c,n,m]=e.jamb,[X,Y,H,t]=e.sill,r=t+Math.atan2(-n,-m);
 const lift=isLift(e)?soft((ride-.18)/.64)*(e.world[2]-H+f*b.h)-f*b.h:0;
 return [X-cos(r)*a+sin(r)*c,Y-sin(r)*a-cos(r)*c,H+lift-e.floor*b.h,r]
}
function projection(see){
 const outside=Math.max(49,2*Math.atan(.65/cam.aspect)*180/Math.PI);
 const inside=Math.max(61.5,2*Math.atan(.88/cam.aspect)*180/Math.PI);
 let a=b?1:0;
 if(see){
  const [u,v]=b?local(see):uv(see);
  const k=(1-soft((abs(u)-.82)/.724))*(1-soft((b?v-sill:sill-v)/(b?3.25:2.9)));
  a=b?1-.55*k:.45*k
 }
 const target=outside+(inside-outside)*a,near=see||b?.046:.12;
 if(Math.abs(cam.fov-target)>.0001||cam.near!==near){cam.near=near;cam.fov=target;cam.updateProjectionMatrix()}
}
function barrier(X,Y){
 if(flight!==null)return null;
 for(const [i]of q.exits){
  const e=data.doors[i],[s,t]=local(e,X,Y),u=abs(s);
  if(isLift(e)){
   if(t>-.276&&t<1.883&&u>.75&&u<1.187)return true;
   if(u<1.131&&(t<.123&&ride>0||t>1.421&&t<2.022&&(ride<1||u>.569)))return true
  }
  if(t<-.61||t>=.622)continue;
  if(u<=half(e))return false;
  if(t<=.284&&u<Math.max(1.31,e.opening[0]*.58))return true
 }
 return null
}
function advance(dx,dy){
 const n=Math.max(1,Math.ceil(len(dx,dy)/.056));
 for(let j=0;j<n&&!riding;j++){
  const X=x,Y=y,rot=origin()[3];
  if(q.open&&!blocked(x+dx/n,y+dy/n)){x+=dx/n;y+=dy/n}
  else{
   if(!blocked(x+dx/n,y))x+=dx/n;
   if(!blocked(x,y+dy/n))y+=dy/n
  }
  stepSound(len(x-X,y-Y));stair();
  if(q.open&&flight===null)z=surfaceZ();
  angle+=rot-origin()[3];
  if(flight!==null)continue;
  for(const [i]of q.exits){
   const e=data.doors[i],[u,d]=local(e),prev=local(e,X,Y)[1];
   if(abs(u)>half(e)+.00001)continue;
   if(isLift(e)){
    if(ride===0&&prev<.704&&d>=.704)riding=1;
    if(ride===1&&prev>1.132&&d<=1.132)riding=-1;
    if(riding)break;
   }
   if(d<sill&&prev>=sill-.000001){
    camera();const task=guide;
    dismiss();guide=task;
    if(guide)guide.path=[outer(e,0,-1.462)];
    return
   }
  }
 }
 camera()
}
function moveLocal(side,forward){
 const t=angle+origin()[3];
 advance(side*cos(t)+forward*sin(t),forward*cos(t)-side*sin(t));
}
function height(e,u,v){
 const H=e.sill[2];
 const s=uv(e,...e.approach)[1];
 return H+eyeH+(e.approach[2]-H)*soft((-v-.392)/Math.max(.64,-s-.392))
}
function advanceOutside(dx,dy,dz){
 const P=cam.position;
 const n=Math.max(1,Math.ceil(len(dx,dy)/.094));
 for(let j=0;j<n;j++){
  const e=closeBy(),d0=e?uv(e)[1]:null;
  const tx=P.x+dx/n,ty=P.y+dy/n;
  P.z=Math.min(1530,Math.max(1.45,P.z+dz/n));
  if(e){
   const [u,v]=uv(e,tx,ty),h=height(e,u,v);
   if(!dz&&abs(u)<1.62&&v<.19&&v>-6.2&&abs(P.z-h)<1.42){
    const cap=Math.min(.089,1.1*len(dx/n,dy/n));
    P.z+=Math.min(cap,Math.max(-cap,h-P.z));
   }
   if(v>=sill&&d0<=sill+.000001&&abs(P.z-h)<.52&&!dz){
    if(abs(u)<=half(e)+.0001){
     entry=e;b=data.buildings[e.b];grp=b.group;nearDoor=null;
     setLevel(e.floor);[x,y]=inner(e,u,v);
     ride=isLift(e)?0:1;riding=0;head=P.z-e.sill[2]-eyeH;
     if(guide)guide.path=[inner(e,0,isLift(e)?2.21:e.id===120?.754:1.203)];
     camera();return
    }else if(abs(u)<e.opening[0]*.65+.25)break
   }
  }
  if(!dz&&len(dx,dy)<.44)stepSound(len(tx-P.x,ty-P.y));P.x=tx;P.y=ty;
 }
 P.clamp(V(-1090,-710,1.45),V(1160,1250,1530));changed=true
}
function visible(A,B){
 const n=Math.ceil(len(B[0]-A[0],B[1]-A[1])/.066);
 for(let i=1;i<=n;i++)if(blocked(A[0]+(B[0]-A[0])*i/n,A[1]+(B[1]-A[1])*i/n))return false;
 return true
}
function detour(A,B){
 if(visible(A,B))return [B];
 const id=b.levels[f],step=q.hall?.136:.206;
 let cells=data.plans[id].cache;
 if(!cells){
  cells=new Map();data.plans[id].cache=cells;
  for(const [a,t,c,h]of q.blocks)for(let m=Math.floor(a-.2);m<=Math.floor(c+.2);m++)
   for(let n=Math.floor(t-.2);n<=Math.floor(h+.2);n++){
    const key=m*8192+n;if(!cells.has(key))cells.set(key,[]);
    cells.get(key).push([a-.199,t-.199,c+.199,h+.199]);
   }
 }
 function closed(X,Y){
  if(abs(X)>q.L*.5-.297||abs(Y)>q.D*.5-.297)return true;
  const list=cells.get(Math.floor(X)*8192+Math.floor(Y));
  if(list&&list.some(v=>X>v[0]&&Y>v[1]&&X<v[2]&&Y<v[3]))return true;
  if(q.stair.length&&abs(X-q.stair[0])<q.stair[4]*.5-.038&&Y*q.stair[1]>q.hall+.022)return true;
  return barrier(X,Y)===true
 }
 const todo=[[0,0]],lookup=new Map([[0,null]]);
 for(let it=0;it<todo.length&&it<36000;it++){
  const [u,v]=todo[it],X=A[0]+u*step,Y=A[1]+v*step;
  if(len(X-B[0],Y-B[1])<step*4.7&&visible([X,Y],B)){
   let path=[B],k=todo[it],points=[],from=A;
   while(k){path.push([A[0]+k[0]*step,A[1]+k[1]*step]);k=lookup.get(k[0]*8192+k[1])}
   while(path.length>1){
    let i=0;while(i<path.length-1&&!visible(from,path[i]))i++;
    points.push(path[i]);from=path[i];path=path.slice(0,i)
   }
   if(path.length)points.push(B);return points
  }
  for(const [i,j]of [[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]]){
   const k=(u+i)*8192+v+j;
   if(lookup.has(k)||closed(X+i*step,Y+j*step))continue;
   if(i&&j&&(closed(X+i*step,Y)||closed(X,Y+j*step)))continue;
   lookup.set(k,todo[it]);todo.push([u+i,v+j])
  }
 }
 return []
}
function route(e){
 if(q.open)return hallRoute(e);
 const hall=q.hall,[X,Y,n,m]=e.jamb,[u,d]=local(e);
 let path=[],floor=f;
 if(!hall){
  if(isLift(e)&&d<1.79){
   if(riding===1||(ride===1&&d<=1.14))path.push(inner(e,0,1.369))
  }else if(d>.87||abs(u)>half(e))path=detour([x,y],inner(e,0,isLift(e)?2.17:.676));
  return [...path,inner(e,0,-.46)]
 }
 if(floor===e.floor&&flight===null&&abs(u)<half(e)&&d<=(m?abs(Y)+.01:3.)&&visible([x,y],inner(e,0,.339)))return [inner(e,0,-.46)];
 const [core,s,run,t,width]=q.stair;
 const v=width*.241*s,land=(hall+run+t+.718)*s;
 if(flight!==null){
  const side=(x-core)*s>0?1:-1,target=e.floor>flight?1:-1;
  if(side!==target){
   if(y*s<abs(land)-.26)path.push([core+side*v,land]);
   path.push([core+target*v,land]);
  }else if(y*s>hall+.53)path.push([core+target*v,y]);
  path.push([core+target*v,0]);floor=flight+Number(target>0);
 }else if(abs(y)>hall-.281){
  let cx=(Math.floor((x+q.L*.5)/q.W)+.5)*q.W-q.L*.5;
  cx=Math.max((q.W-q.L)*.5,Math.min((q.L-q.W)*.5,cx));
  if(abs(y)<=hall)cx=x;
  path.push(...detour([x,y],[cx,0]))
 }
 while(floor!==e.floor){
  const dir=floor<e.floor?1:-1;
  path.push([core-dir*v,0],[core-dir*v,land],[core+dir*v,land],[core+dir*v,0]);floor+=dir
 }
 if(m)path.push([X,0]);else if(abs(path.length?path[path.length-1][1]:y)>.11)path.push([X-2.22*n,0]);
 path.push(inner(e,0,-.46));
 return path
}
function leave(i=null){
 if(!b)return;
 let e=i===null?frameExit():data.doors[i],path=null;
 if(!e&&q.open){
  const doors=b.doors.map(idx=>data.doors[idx]),gaps=[...new Set(doors.map(d=>abs(d.floor-f)))].sort((a,c)=>a-c);
  let shortest=Infinity;
  for(const gap of gaps){
   for(const d of doors){
    if(abs(d.floor-f)!==gap)continue;
    const p=route(d);
    if(!p.length)continue;
    let cost=0,u=x,v=y;
    for(const [a,c]of p){cost+=len(a-u,c-v);u=a;v=c}
    if(cost<shortest){shortest=cost;e=d;path=p}
   }
   if(path)break;
  }
 }
 if(!e)e=entry;
 guide={out:true,e,path:path||route(e),speed:0,stop:0};clearMove()
}
function walkIn(e){
 const [s,t]=uv(e),path=[];
 if(abs(s)>.58&&t>-2.32)path.push(outer(e,0,-1.65));
 else if(abs(s)>.189&&t< -2.32)path.push(outer(e,0,-1.25));
 path.push(outer(e,0,.094));
 guide={out:false,e,path,speed:0,stop:0};clearMove()
}
function tickMotion(dt){
 if(keys.size)guide=null;
 if(panelEl.open||$('about').open)return;
 if(riding){
  ride=clamp1(ride+riding*dt/(3.14+1.22*f));
  if(ride===0||ride===1)riding=0;
  camera();return
 }
 if(b&&abs(head)>.0001){head*=Math.exp(-dt*10);camera()}
 if(!guide)return;
 const t=guide,here=!!b,X=b?x:cam.position.x,Y=b?y:cam.position.y;
 while(t.path.length&&len(t.path[0][0]-X,t.path[0][1]-Y)<.007)t.path.shift();
 if(!t.path.length){guide=null;changed=true;return}
 const dx=t.path[0][0]-X,dy=t.path[0][1]-Y,d=len(dx,dy);
 const a=turn(Math.atan2(dx,dy)-angle-(b?origin()[3]:0)),da=dt*Math.min(3.043,10.7*abs(a));
 angle+=Math.min(da,Math.max(-da,a));pitch+=Math.min(dt*1.07,Math.max(-dt*1.07,(-.073-pitch)*dt*5.4));
 let speed=here===t.out?(b?3.41:3.35):2.68;
 if(b&&flight!==null)speed=2.27;
 if(t.path.length===1&&here!==t.out)speed=Math.min(speed,.39+3.1*d);
 t.speed=Math.max(t.speed-dt*16.,Math.min((1-soft((abs(a)-.27)/1.42))*speed,t.speed+dt*8.7));
 const step=Math.min(d,t.speed*dt);changed=true;
 if(step<.000002)return;
 if(b)advance(dx/d*step,dy/d*step);else advanceOutside(dx/d*step,dy/d*step,0);
 if(!!b!==here)return;
 t.stop=len((b?x:cam.position.x)-X,(b?y:cam.position.y)-Y)<step*.098?t.stop+dt:0;
 if(t.stop>.21)guide=null
}
function speedFactor(fast){
 return !b&&closeBy()?(fast?5.2:3.35):0
}
