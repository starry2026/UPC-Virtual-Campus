// Open halls, rotated lecture theatres and aisles in physical metres.
function sector(){
 if(q.sectors) for(const [id,[cx,cy,c,s,L,D,steps]] of Object.entries(q.sectors)){
  const u=(x-cx)*c+(y-cy)*s,v=(y-cy)*c-(x-cx)*s;
  if(abs(u)<=L&&abs(v)<=D)return [q.rooms[Number(id)-1],u,steps];
 }
 return [null,0,[]]
}
function onAtrium(){
 if(!q?.featureStair)return false;
 const [cx,bot,top,w]=q.featureStair;
 return abs(x-cx)<w*.5&&y>=top-.33&&y<=bot+.33
}
function surfaceZ(){
 if(onAtrium()){
  const [,bot,top]=q.featureStair;
  const k=clamp1((bot-y)/(bot-top));
  f=Number(y<(bot+top)/2);q=data.plans[b.levels[f]];
  return k*b.h
 }
 if(q.sectors){
  const [,u,steps]=sector();
  for(const [l,r,h]of steps)if(l<=u&&u<=r)return f*b.h+h;
 }
 if(q.rotSteps){
  const [X,Y,C,S,tiers]=q.rotSteps,u=(x-X)*C+(y-Y)*S,v=(y-Y)*C-(x-X)*S;
  for(const [l,d,r,t,h]of tiers)if(l<=u&&u<=r&&d<=v&&v<=t)return f*b.h+h
 }
 if(q.risers)for(const [l,d,r,t,h]of q.risers)if(l<=x&&x<=r&&d<=y&&y<=t)return f*b.h+h;
 return f*b.h
}
function roomTitle(v){
 return q.titles?.[String(v[0])]||data.labels[v[4]]||''
}
function activeLocation(){
 if(onAtrium())return '中庭大楼梯';
 if(flight!==null)return '楼梯间';
 const v=current();
 if(v){
  let outside=q.balcony&&abs(y)>q.hall+(q.roomDepth||7.32);
  if(q.court){
   const frame=q.frames[String(v[0])];
   outside=q.balcony&&v[4]==='dorm'&&frame&&(y-frame[1])*cos(frame[2])-(x-frame[0])*sin(frame[2])>q.roomDepth
  }
  return (q.open&&!q.court?'':(100*showFloor()+v[0])+' ')+(outside?'阳台':roomTitle(v));
 }
 return q.story||(q.hall?(abs(y)<q.hall?'走廊':'门厅'):data.labels[b.kind]||'服务厅')
}
function cellMap(p){
 if(p.blockGrid)return p.blockGrid;
 const g=new Map();
 for(const [a,d,c,h] of p.blocks){
  const rect=[a-.199,d-.199,c+.199,h+.199];
  for(let u=Math.floor((a-.29)/2);u<=Math.floor((c+.29)/2);u++)
   for(let v=Math.floor((d-.29)/2);v<=Math.floor((h+.29)/2);v++){
    const id=u*8192+v;
    if(!g.has(id))g.set(id,[]);
    g.get(id).push(rect)
   }
 }
 p.blockGrid=g;return g
}
function solidAt(p,X,Y){
 const list=cellMap(p).get(Math.floor(X*.5)*8192+Math.floor(Y*.5));
 if(list)for(const [l,d,r,t]of list)if(l<X&&r>X&&d<Y&&t>Y)return true;
 return false
}
function crossing(level,A,B){
 const plan=data.plans[b.levels[level]],cells=cellMap(plan);
 const [cx,s,,,w,depth]=plan.stair,X=plan.L*.5-.297,Y=plan.D*.5-.297;
 function free(u,v){
  if(abs(u)>X||abs(v)>Y)return false;
  if(abs(u-cx)<w*.5-.017&&v*s>plan.hall+.018&&v*s<plan.hall+depth)return false;
  const near=cells.get(Math.floor(u*.5)*8192+Math.floor(v*.5));
  if(near)for(const [l,d,r,t]of near){
   if(l-.059<u&&u<r+.059&&d-.059<v&&v<t+.059){
    if((l<u&&u<r&&d<v&&v<t)||abs(A[0]-u)+abs(A[1]-v)>.55)return false;
   }
  }
  return true
 }
 function line([u,v],end){
  const dx=end[0]-u,dy=end[1]-v,n=Math.ceil(len(dx,dy)/.054);
  for(let i=1;i<=n;i++)if(!free(u+dx*i/n,v+dy*i/n))return false;
  return true
 }
 if(line(A,B))return [B];
 for(const via of [[A[0],B[1]],[B[0],A[1]],[A[0],0],[B[0],0]])if(line(A,via)&&line(via,B))return [via,B];
 if(!free(...B))return [];
 for(const step of [.331,.166]){
  const queue=[],score=new Map(),prev=new Map(),clear=new Map();
  const code=(u,v)=>u*8192+v;
  function push(z){
   let i=queue.length;
   while(i>0){const p=(i-1)>>1;if(queue[p][0]<=z[0])break;queue[i]=queue[p];i=p}
   queue[i]=z
  }
  function pop(){
   const head=queue[0],last=queue.pop();
   let i=0;
   while(2*i+1<queue.length){
    let j=i*2+1;
    if(j+1<queue.length&&queue[j+1][0]<queue[j][0])j++;
    if(last[0]<=queue[j][0])break;
    queue[i]=queue[j];i=j;
   }
   if(queue.length)queue[i]=last;return head
  }
  const coords=(i,j)=>[A[0]+i*step,A[1]+j*step];
  function allowed(i,j){
   const k=code(i,j);
   if(!clear.has(k))clear.set(k,free(A[0]+i*step,A[1]+j*step));
   return clear.get(k)
  }
  push([0,0,0,0]);score.set(0,0);
  const directions=[[1,0],[-1,0],[0,1],[0,-1],[1,-1],[-1,1],[1,1],[-1,-1]];
  while(queue.length&&score.size<510000){
   const [,cost,i,j]=pop(),key=code(i,j);
   if(score.get(key)!==cost)continue;
   const u=A[0]+i*step,v=A[1]+j*step;
   if(len(B[0]-u,B[1]-v)<step*3.8&&line([u,v],B)){
    const chain=[B],out=[];
    let k=key,p=A;
    while(prev.has(k)){
     const a=Math.round(k/8192);
     chain.push(coords(a,k-a*8192));k=prev.get(k)
    }
    let ix=chain.length-1;
    while(ix>=0){
     while(ix>0&&line(p,chain[ix-1]))ix--;
     p=chain[ix--];out.push(p)
    }
    return out
   }
   for(const [dx,dy]of directions){
    const h=i+dx,k=j+dy,id=code(h,k),g=cost+(dx&&dy?1.41421356:1);
    if((score.get(id)??1e8)<=g||!allowed(h,k))continue;
    if(dx&&dy&&(!allowed(h,j)||!allowed(i,k)))continue;
    prev.set(id,key);score.set(id,g);
    push([g+1.18*len(B[0]-A[0]-h*step,B[1]-A[1]-k*step)/step,g,h,k])
   }
  }
 }
 return []
}
function hallRoute(e){
 let level=f,here=[x,y],path=[];
 if(onAtrium()){
  const [sx,bot,top]=q.featureStair;
  level=e.floor===0?0:1;here=[sx,level===0?bot+.773:top-.773];path.push([sx,y],here)
 }
 function stairs(j){
  const p=data.plans[b.levels[j]],[cx,s,run,t,w]=p.stair;
  return [cx,w*.241*s,(p.hall+run+t+.718)*s]
 }
 if(flight!==null){
  const [cx,v,land]=stairs(flight);
  const side=(x-cx)*v>0?1:-1,dir=e.floor>flight?1:-1;
  if(side!==dir){
   if(abs(y)<abs(land)-.26)path.push([cx+side*v,land]);
   path.push([cx+dir*v,land])
  }else path.push([cx+dir*v,y]);
  here=[cx+dir*v,0];path.push(here);level=flight+Number(dir>0)
 }
 while(level!==e.floor){
  const [cx,v,land]=stairs(level),dir=level<e.floor?1:-1;
  const from=[cx-dir*v,0],to=[cx+dir*v,0],leg=crossing(level,here,from);
  if(!leg.length)return [];
  path.push(...leg,[from[0],land],[to[0],land],to);
  level+=dir;here=to
 }
 const leg=crossing(level,here,inner(e,0,1.203));
 return leg.length?[...path,...leg,inner(e,0,-.46)]:[]
}
function visitSpot(id,level,n){
 const a=data.buildings[id],p=a?data.plans[a.levels[level]]:null;
 if(!p||n<0||n>p.rooms.length)return;
 close();enter(a.doors[0]);setLevel(level);
 if(n)toRoom(p.rooms[n-1]);
 else if(level!==entry.floor){x=q.stair[0]||0;y=0;angle=Math.PI/2-origin()[3];camera()}
}
function flySpot(item){
 close();dismiss();clearMove();
 const [X,Y,Z,A,H]=item.fly;
 cam.position.set(X,Y,Z);angle=A*Math.PI/180;pitch=H*Math.PI/180;
 mark('views',-1);changed=true
}
function showSpots(filter='all'){
 $('roomHeading').textContent='精选空间';$('roomHelp').textContent='按分类选择地点。室内布局和街景为模拟还原。';
 list.replaceChildren();tabs.replaceChildren();
 const topics=[['all','全部'],['class','教室'],['dining','食堂'],['library','图书馆'],['dorm','公寓'],['lab','实验楼'],['gym','场馆'],['street','校外']];
 for(const [key,title] of topics)button(tabs,title,()=>showSpots(key)).setAttribute('aria-pressed',String(key===filter));
 button(tabs,'楼宇目录',()=>directory(0));
 for(const item of [...data.highlights,...(data.districtViews||[])]){
  let type=item.fly?'street':data.buildings[item.b].kind;
  if(type==='pool')type='gym';
  if(filter!=='all'&&filter!==type)continue;
  const row=document.createElement('section'),txt=document.createElement('div'),title=document.createElement('strong'),small=document.createElement('small');
  title.textContent=item.name;
  small.textContent=item.fly?'校外   ·   '+item.caption:data.buildings[item.b].name+'   '+(data.buildings[item.b].floorNames?.[item.f]||((item.f+1)+'F'))+'  ·  '+item.caption;
  txt.append(title,small);row.append(txt);
  button(row,'直达',()=>item.fly?flySpot(item):visitSpot(item.b,item.f,item.n),'chosen');list.append(row)
 }
}
function metricPlan(){
 const wrap=document.createElement('div'),map=document.createElement('div'),nav=document.createElement('div');
 wrap.className='metric'+(q.court?' courtyard':'');map.className='mapCanvas';nav.className='mapRooms';
 list.append(wrap);wrap.append(map,nav);
 const canvas=document.createElement('canvas');map.append(canvas);
 canvas.width=1360;canvas.height=808;
 const g=canvas.getContext('2d');g.scale(2,2);
 const [L,B,H,T]=q.bounds||[-q.L/2,-q.D/2,q.L/2,q.D/2];
 const m=Math.min(612/(H-L),338/(T-B)),at=(u,v)=>[340+(u-(L+H)/2)*m,202-(v-(B+T)/2)*m];
 const pts=q.outline.map(v=>at(...v));
 function path(points){
  g.beginPath();g.moveTo(...points[0]);points.slice(1).forEach(v=>g.lineTo(...v));g.closePath()
 }
 path(pts);g.fillStyle='#224b5a';g.fill();g.save();g.clip();
 for(const loop of q.courtyards||[]){path(loop.map(v=>at(...v)));g.fillStyle='#0d2c3a';g.fill();g.lineWidth=1;g.strokeStyle='#7496a1';g.stroke()}
 for(const [u,v,r,t] of q.blocks){
  g.fillStyle=(r-u)*(t-v)>79?'#102f3c':'#54747f';
  g.fillRect(...at(u,t),Math.max(.7,(r-u)*m),Math.max(.7,(t-v)*m));
 }
 g.restore();g.strokeStyle='#89b6bf';g.lineWidth=2;path(pts);g.stroke();
 const here=current(),rot=angle+origin()[3];
 function pin(px,py,txt,fn,cls,title){
  const el=button(map,txt,fn,'mapPin '+cls);el.style.left=px/6.8+'%';el.style.top=py/4.04+'%';
  el.title=title;el.setAttribute('aria-label',title)
 }
 for(let i=0;i<q.rooms.length;i++){
  const row=q.rooms[i],r=q.areas[i],title=roomTitle(row),on=row===here?'chosen':'';
  const choose=()=>{close();toRoom(row)};
  let u=r[4],v=r[5];
  if(q.sectors){[u,v]=q.sectors[String(row[0])]}
  else if(q.court||b.kind==='class'||(b.kind==='dining'&&row[4]!=='return')){u=(r[0]+r[2])/2;v=(r[1]+r[3])/2}
  pin(...at(u,v),String(i+1),choose,on,title);
  button(nav,String(i+1).padStart(2,'0')+'  '+title,choose,on)
 }
 if(q.stair.length){
  const [cx,s,run,t,w,d]=q.stair;
  pin(...at(cx,(q.hall+d/2)*s),'⇅',()=>{
   close();guide=null;setLevel(f);x=cx+(f===b.floors-1?1:-1)*s*w*.241;y=0;
   angle=(s>0?0:Math.PI)-origin()[3];pitch=-.09;camera()
  },'flight','前往楼梯')
 }
 for(const [id,u,v] of q.exits)pin(...at(u,v),'出',()=>{close();leave(id)},'doorOut','步行至'+data.doors[id].title);
 const [a,c]=at(x,y);g.fillStyle='#ffdc96';g.strokeStyle='#193d41';
 path([[-1.48,8],[0,21],[1.48,8],[Math.PI,6]].map(([r,d])=>[a+sin(rot+r)*d,c-cos(rot+r)*d]));g.fill();g.stroke();
 g.font='13px sans-serif';g.fillStyle='#a7d9d0';g.fillText('10 m',22+10*m,391);g.fillRect(16,386,10*m,2);
}

