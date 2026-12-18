// Same floor / door registry, light maps and instanced meshes as the desktop viewer.
async function buildRooms(){
 const [jsonData,geo,rect,panel,lightImage]=await Promise.all([
  unpack('insidePlans'),unpack('insideMesh',Float32Array),unpack('insideUV',Uint16Array),
  image('insideText.png'),image('indoorLight.png')
 ]);
 const data=JSON.parse(new TextDecoder().decode(jsonData));
 const rig=await unpack('outerMount',Float32Array),trim=await unpack('windowTrim',Float32Array);
 const xy=new Float32Array(Math.ceil(rect.length/4096)*4096);xy.set(rect);
 const look=new T.DataTexture(xy,1024,xy.length/4096,T.RGBAFormat,T.FloatType);
 look.needsUpdate=true;look.magFilter=look.minFilter=T.NearestFilter;put('atlasRect',look);
 const irradiance=new T.Texture(lightImage);
 irradiance.flipY=false;irradiance.minFilter=irradiance.magFilter=T.LinearFilter;
 irradiance.generateMipmaps=false;irradiance.needsUpdate=true;
 const bounce0=new T.Texture(await image('bounced.png'));
 bounce0.flipY=false;bounce0.minFilter=bounce0.magFilter=T.LinearFilter;
 bounce0.generateMipmaps=false;bounce0.needsUpdate=true;
 const fittings=await unpack('fixtures',Float32Array);
 const lights=new T.DataTexture(fittings,1024,fittings.length/4096,T.RGBAFormat,T.FloatType);
 lights.needsUpdate=true;lights.magFilter=lights.minFilter=T.NearestFilter;
 put('bounced',bounce0);put('fixtures',lights);put('finishMap',U.paintMap.value);put('elevator',0);
 put('irradiance',irradiance);put('letters',withMips(new T.Texture(panel),true));put('grainMap',U.noiseT.value);
 put('tagGrid',new T.Vector2(...data.atlas));put('phase',0);put('floorNum',0);
 put('interiorOn',0);put('cutaway',new T.Vector4(0,0,0,0));put('cutBase',0);
 put('portalA',new T.Vector4());put('openingA',new T.Vector4());
 const interiorScene=new T.Scene();
 const [split,verts]=data.shapes;
 function make(kind,lim,glass){
  const coords=new T.InterleavedBuffer(new Float32Array(kind?verts.slice(split*6):verts.slice(0,split*6)),6);
  const g=new T.InstancedBufferGeometry(),buf=new T.InstancedInterleavedBuffer(new Float32Array(lim*12),12);
  buf.setUsage(T.DynamicDrawUsage);
  g.setAttribute('pos',new T.InterleavedBufferAttribute(coords,3,0));
  g.setAttribute('position',g.getAttribute('pos'));g.setAttribute('nor',new T.InterleavedBufferAttribute(coords,3,3));
  ['boxA','boxB','boxC'].forEach((tag,j)=>g.setAttribute(tag,new T.InterleavedBufferAttribute(buf,4,j*4)));
  const mat=new T.RawShaderMaterial({uniforms:U,glslVersion:T.GLSL3,vertexShader:glsl.roomsV,fragmentShader:glsl.roomsF,
     side:T.FrontSide,depthWrite:!glass,transparent:glass,depthTest:true});
  const m=new T.Mesh(g,mat);m.frustumCulled=false;interiorScene.add(m);
  return {g,m,buf,lim,size:0}
 }
 const passes=[make(0,78000,false),make(1,42000,false),make(0,14000,true)];
 function add(ki,x,y,z,a,preview=false){
  const {at,n}=data.kits[ki],c=Math.cos(a),s=Math.sin(a);
  for(let i=at;i<at+n;i++){
   const u=i*12,k=geo[u+11],type=geo[u+9]===14?2:k,pass=passes[type],o=pass.size*12,v=pass.buf.array;
   pass.size++;
   if(pass.size>pass.lim)throw Error('超出单层可见构件数');
   v[o]=x+geo[u]*c-geo[u+1]*s;v[o+1]=y+geo[u]*s+geo[u+1]*c;v[o+2]=z+geo[u+2];
   for(let j=3;j<11;j++)v[o+j]=geo[u+j];
   v[o+6]+=a;v[o+11]=preview?-i*2-k-2:i*2+k;
  }
 }
 let b=null,f=0,flight=null,q=null,x=0,y=0,z=0,entry=null,nearDoor=null,grp=0,expires=0;
 let cache='',lastText='';
 const viewHint=$('hint').textContent;
 const showFloor=()=>f+1+(b?.offset||0);
 function closest(){
  if(b||cam.position.z>115)return null;
  const P=cam.position;
  let best=160,e=null;
  for(const d of data.doors){
   
   const [u,v,w,t]=d.sill,x=P.x-u,y=P.y-v;
   const dist=x*x+y*y;
   if(dist>=best||P.z-w<.25||P.z-w>3.17)continue;
   if(y*Math.cos(t)-x*Math.sin(t)>sill+.0001||Math.abs(x*Math.cos(t)+y*Math.sin(t))>5.26)continue;
   best=dist;e=d
  }
  return e
 }
 function sync(){
  const see=b?frameExit():closest();projection(see);U.elevator.value=b&&isLift(see)?ride:0;
  const tiles=[cam.position.x,cam.position.y,cam.position.z].map(x=>Math.round(x/19)*19);
  const key=b?[b.id,f,flight,see?.id,ride].join(':'):'campus'+(see?see.id:'')+tiles.join(':');
  if(key===cache)return;cache=key;
  if(see){U.portalA.value.set(...see.sill);U.openingA.value.set(...see.opening,see.floor+1,see.id+1)}
  else{U.portalA.value.set(0,0,0,0);U.openingA.value.set(0,0,0,0)}
  for(const pass of passes)pass.size=0;
  U.interiorOn.value=b?1:0;
  if(b){
   const [X,Y,Z,r]=origin(),c=Math.cos(r),s=Math.sin(r);
   U.cutaway.value.set(...b.mask);U.cutBase.value=Math.min(Z-.152,.074);
   U.floorNum.value=showFloor();
   for(let j=Math.max(0,f-1);j<Math.min(f+2,b.floors);j++){
    const plan=data.plans[b.levels[j]],here=j===f;
    if(!here&&!plan.stair.length)continue;
    plan.pieces.forEach(([ki,u,v,w,t,num],i)=>{
     if(!here&&i!==plan.stairIndex){
      if(flight===null||!(j===flight||j===flight+1))return;
      if(num&&Math.abs(u-plan.stair[0])>plan.W*1.49)return;
     }
     add(ki,X+c*u-s*v,Y+s*u+c*v,Z+j*b.h+w,r+t)
    });
   }
  }else{
   const ghost=see?data.buildings[see.b]:null;
   U.cutaway.value.set(...(ghost?ghost.mask:[0,0,0,0]));U.cutBase.value=ghost?Math.min(ghost.base[2]-.152,.074):0;U.floorNum.value=0;
   for(const e of data.doors)add(e.kit,...e.world)
   for(let j=0;j<rig.length;j+=5){
    const dx=tiles[0]-rig[j+1],dy=tiles[1]-rig[j+2],dz=tiles[2]-rig[j+3];
    if(dx*dx+dy*dy+dz*dz<84*84)add(rig[j],rig[j+1],rig[j+2],rig[j+3],rig[j+4]);
   }
   for(let j=0;j<trim.length;j+=5){
    const dx=tiles[0]-trim[j+1],dy=tiles[1]-trim[j+2],dz=tiles[2]-trim[j+3];
    if(dx*dx+dy*dy+dz*dz<53*53)add(trim[j],trim[j+1],trim[j+2],trim[j+3],trim[j+4]);
   }
   if(see&&!isLift(see)){
    const p=data.plans[data.buildings[see.b].levels[see.floor]];
    const [,ox,oy]=p.exits.find(e=>e[0]===see.id);
    const [X,Y,Z,t]=see.world,r=t+see.inside[2],c=Math.cos(r),s=Math.sin(r);
    for(const [ki,u,v,w,g,n]of p.pieces){
     if(n>0&&Math.abs(u-ox)>20)continue;
     add(ki,X+c*(u-ox)-s*(v-oy),Y+s*(u-ox)+c*(v-oy),Z+w,r+g,true)
    }
   }
  }
  if(see){
   if(b&&(!isLift(see)||ride<=.18))add(see.kit,...see.world);
   if(isLift(see))add(data.cab,see.sill[0],see.sill[1],b?origin()[2]+z:see.sill[2],see.sill[3]);
  }
  for(const {g,m,buf,size} of passes){
   g.instanceCount=size;m.visible=size>0;
   buf.clearUpdateRanges();if(size)buf.addUpdateRange(0,size*12);buf.needsUpdate=true
  }
  document.body.dataset.floor=b?String(showFloor()):'0';
  document.body.dataset.building=b?String(b.id):'';
  document.body.classList.toggle('indoors',!!b);
  $('views').hidden=!!b;
  $('roomTools').hidden=!b;
  $('bedQuick').hidden=!!b;
  $('floorUp').disabled=$('floorDown').disabled=!b||b.floors<=1;
  $('nextRoom').disabled=!q||!q.rooms.length;
  document.body.dataset.walk=guide?(guide.out?"exit":"enter"):"";
 }
 function camera(){
  if(!b)return;
  const [X,Y,Z,r]=origin();
  cam.position.set(X+Math.cos(r)*x-Math.sin(r)*y,Y+Math.sin(r)*x+Math.cos(r)*y,Z+z+eyeH+head);
  changed=true
 }
 function setLevel(i){
  ride=1;riding=0;head=0;f=i;q=data.plans[b.levels[i]];flight=null;z=i*b.h;
 }
 function clearMove(){keys.clear();drag=null;changed=true}
 function dismiss(){
  guide=null;ride=1;riding=0;head=0;b=null;nearDoor=null;q=null;flight=null;changed=true;lastText='';
  $('hint').textContent=viewHint
 }
 function outside(i,front=false){
  dismiss();clearMove();const d=data.doors[i],[X,Y,Z,r]=d.approach;
  cam.position.set(X,Y,Z+1.65);angle=r+(front?0:Math.PI);
  const a=d.world,h=[123,124,125].includes(i)?d.out[2]:a[2];
  pitch=front?Math.atan2(h-Z+.062,Math.max(1.6,Math.hypot(a[0]-X,a[1]-Y))):.012;
  expires=performance.now()+590;mark('views',-1);
 }
 function enter(i,sleep=false){
  guide=null;entry=data.doors[i];b=data.buildings[entry.b];grp=b.group;nearDoor=null;
  clearMove();setLevel(entry.floor);[x,y,angle]=entry.inside;if(isLift(entry))[x,y]=inner(entry,0,2.21);angle-=origin()[3];pitch=-.042;
  if(sleep)toRoom(q.rooms.find(row=>row[4]==='dorm'));
  camera();expires=performance.now()+230;
 }
 function current(){
  if(!b||flight!==null||Math.abs(y)<q.hall+.053)return;
  return q.rooms.find(row=>y*row[3]>0&&Math.abs(x-row[1])<q.W*.5);
 }
 function toRoom(row){
  if(!row)return;guide=null;setLevel(f);x=row[1];y=row[2]+row[3]*.453;angle=(row[3]>0?0:Math.PI)-origin()[3];pitch=-.082;
  clearMove();camera()
 }
 function next(dir=1){
  if(!b||!q.rooms.length)return;
  const v=current();let k=q.rooms.indexOf(v);if(k<0)k=dir>0?-1:0;
  toRoom(q.rooms[(k+dir+q.rooms.length)%q.rooms.length])
 }
 function lift(df){
  if(!b||f+df<0||f+df>=b.floors)return;
  guide=null;setLevel(f+df);x=q.stair.length?q.stair[0]:0;y=0;
  angle=(x<=0?1:-1)*Math.PI/2-origin()[3];pitch=-.063;clearMove();camera()
 }
 function blocked(X,Y){
  const door=barrier(X,Y);if(door!==null)return door;
  if(Math.abs(X)>q.L*.5-.297||Math.abs(Y)>q.D*.5-.297)return true;
  let j=flight===null?f:flight+Number((X-q.stair[0])*q.stair[1]>0);
  for(const v of data.plans[b.levels[j]].blocks){
   if(X>v[0]-.199&&Y>v[1]-.199&&X<v[2]+.199&&Y<v[3]+.199)return true
  }
  return false
 }
 function stair(){
  if(!q.stair.length)return;
  const [cx,s,run,start,w]=q.stair,u=(x-cx)*s,t=y*s-q.hall;
  if(flight===null&&Math.abs(u)<w*.5-.045&&t>.025){
   const j=f-Number(u>0);
   if(j>=0&&j<b.floors-1)flight=j;
  }
  if(flight!==null){
   if(t<=.021)setLevel(flight+Number(u>0));
   else{
    const k=Math.min(1,Math.max(0,(t-start)/run))*.5;
    z=(flight+(u>0?1-k:k))*b.h;
    f=flight+Number(u>0);q=data.plans[b.levels[f]];
   }
  }
 }
 const pcm=await unpack('stepBank',Int16Array),paths=await unpack('walkPath');
 let sound=null,silent=false,pace=.71,stepAt=0,count=0;
 const soundCache=new Map();
 function startAudio(){
  if(!sound&&window.AudioContext)sound=new AudioContext();
  if(sound?.state==='suspended')sound.resume().catch(()=>{})
 }
 document.addEventListener('pointerdown',startAudio,{passive:true});
 document.addEventListener('keydown',startAudio);
 function stepSound(m){
  if(!sound||silent||!m||riding)return;
  if(!b&&abs(cam.position.z-1.68)>.37&&!closeBy())return;
  pace+=m/(flight!==null?1.04:b?1.27:1.76);
  if(pace<1||sound.currentTime-stepAt<.245)return;
  pace=0;stepAt=sound.currentTime;
  let name='paving';
  if(b)name=flight!==null?'stair':current()?'room':b.kind==='gym'?'wood':'tile';
  else{
   const v=paths[Math.floor((cam.position.y+390)*3)*4896+Math.floor((cam.position.x+640)*3)];
   name=wx===2?'snow':v===1?'grass':wx===1?'wet':'paving'
  }
  const choices=config.steps[name],[offset,n]=choices[(++count*7)%choices.length];
  if(!soundCache.has(offset)){
   const buff=sound.createBuffer(1,n,24000),d=buff.getChannelData(0);
   for(let i=0;i<n;i++)d[i]=pcm[offset+i]/32768;
   soundCache.set(offset,buff);
  }
  const source=sound.createBufferSource(),gain=sound.createGain();gain.gain.value=.31;
  source.buffer=soundCache.get(offset);source.connect(gain);gain.connect(sound.destination);source.start()
 }
 // PATHS
 function closeBy(){
  let d=1e4,choice=null;
  for(const e of data.doors){
   const [X,Y,Z,t]=e.sill,[u,v,h]=e.out,loc=cam.position,dist=Math.hypot(loc.x-X,loc.y-Y);
   if(dist>7.8||Math.min(Math.abs(Z+1.65-loc.z),Math.abs(h+1.65-loc.z),Math.abs(e.approach[2]+1.65-loc.z))>2.63)continue;
   const facing=Math.cos(angle+t),score=dist-.55*facing;

   if(score<d){choice=e;d=score}
  }
  return choice
 }
 function draw(t){
  U.phase.value=t*.001;
  if(b)R.clearDepth();
  if(b||cam.position.z<130)R.render(interiorScene,cam);
  let text='';
  if(b){
   const v=current();text=b.name+'  /  '+showFloor()+' F   ·   '+(v?(100*showFloor()+v[0])+' '+(q.balcony&&Math.abs(y)>q.hall+7.32?'阳台':data.labels[v[4]]):flight!==null?'楼梯间':q.hall?(Math.abs(y)<q.hall?'走廊':'门厅'):data.labels[b.kind]||'服务厅');
  }else{
   nearDoor=closeBy();if(nearDoor)text='Enter   进入 '+nearDoor.title;
  }
  if(riding)text+=riding>0?' · 升降厅上行':' · 升降厅下行';
  if(guide)text+=(guide.out?'  步行出楼':'  步行入楼')+' · WASD 取消';
  document.body.dataset.walk=guide?(guide.out?'exit':'enter'):'';
  if(text!==lastText){
   $('roomStatus').textContent=text;$('roomStatus').hidden=!text;lastText=text;
  }else if(!text)$('roomStatus').hidden=true;
  $('hint').textContent=b?'WASD 移动　拖动转向　[ ] 换房间　PgUp / PgDn 换层　Backspace 步行出楼':viewHint;
 }

 const panelEl=$('buildings'),list=$('buildingList'),tabs=$('roomTabs');
 function button(target,label,fn,css=''){
  const a=document.createElement('button');a.textContent=label;a.className=css;
  a.type='button';a.onclick=()=>{fn();a.blur()};target.append(a);return a
 }
 function close(){if(panelEl.open)panelEl.close();clearMove()}
 function open(label,info){
  clearMove();$('roomHeading').textContent=label;$('roomHelp').textContent=info;
  list.replaceChildren();tabs.replaceChildren();
  if(!panelEl.open)panelEl.showModal();
  panelEl.scrollTop=0
 }
 function directory(j=grp){
  grp=j;open('楼宇漫游','室内为模拟布局，选择门口可先看外观。靠近入口按 Enter 进楼。');
  data.groups.forEach((name,k)=>button(tabs,name,()=>directory(k)).setAttribute('aria-pressed',String(k===j)));
  list.className='entries';
  for(const idx of data.order){
   const rec=data.buildings[idx];if(rec.group!==j)continue;
   const row=document.createElement('section'),txt=document.createElement('div'),name=document.createElement('strong'),info=document.createElement('small');
   row.dataset.building=String(idx);name.textContent=rec.name;
   let n=rec.levels.reduce((v,t)=>v+data.plans[t].rooms.filter(r=>r[4]==='dorm').length,0);
   info.textContent=rec.floors+' 层  ·  '+rec.doors.length+' 处入口'+(n?'  ·  '+n+' 间寝室':'');
   txt.append(name,info);row.append(txt);
   let k=rec.doors[0];
   if(rec.kind==='dorm')button(row,'寝室',()=>{close();enter(k,true)});
   button(row,'门口',()=>{close();outside(k,true)});button(row,'进入',()=>{close();enter(k)},'chosen');list.append(row);
  }
 }
 function plan(){
  if(!b)return;
  open(b.name+'   /   '+showFloor()+' F','示意平面图。点门牌进入房间，点出口后将步行出楼，WASD 可取消。');
  button(tabs,'楼宇目录',()=>directory());
  if(f>0)button(tabs,'下一层',()=>{lift(-1);plan()});
  if(f<b.floors-1)button(tabs,'上一层',()=>{lift(1);plan()});
  button(tabs,'沿原路步行出楼',()=>{close();leave(entry.id)});
  list.className='levels';
  if(q.hall){
   const n=Math.round(q.L/q.W);
   list.style.setProperty('--count',n);
   for(const s of [1,-1]){
    const row=document.createElement('div');row.className='roomsLine';list.append(row);
    for(let j=0;j<n;j++){
     const u=(j+.5)*q.W-q.L/2,rm=q.rooms.find(a=>a[3]===s&&Math.abs(a[1]-u)<.1);
     const ex=q.exits.find(t=>t[4]===s&&Math.abs(t[1]-u)<.11);
     if(rm){
      const el=button(row,String(100*showFloor()+rm[0]),()=>{close();toRoom(rm)},rm===current()?'chosen':'');
      el.title=data.labels[rm[4]];
      if(n<=14){const label=document.createElement('small');label.textContent=el.title;el.append(label)}
     }else if(ex)button(row,'出口',()=>{close();leave(ex[0])},'doorOut');
     else{
      const stairwell=q.stair.length&&Math.abs(q.stair[0]-u)<.1&&q.stair[1]===s;
      button(row,stairwell?'楼梯':'前台',()=>{
       close();guide=null;setLevel(f);x=u+(stairwell?(f===b.floors-1?1:-1)*s*q.W*.242:0);y=0;
       angle=(s>0?0:Math.PI)-origin()[3];pitch=-.13;camera()
      },stairwell?'flight':'')
     }
    }
    if(s===1){
     const hall=document.createElement('div');hall.className='indoorHall';hall.textContent='走    廊';
     list.append(hall);
    }
   }
  }
  const exits=document.createElement('div');exits.className='exitRow';list.append(exits);
  for(const e of q.exits)button(exits,'离开 · '+data.doors[e[0]].title,()=>{close();leave(e[0])});
 }
 function key(ev){
  const code=ev.code;
  if(panelEl.open){
   if(code==='Enter'||code==='Slash'||code==='Escape'){ev.preventDefault();close()}
   else if(b&&(code==='PageUp'||code==='PageDown')){ev.preventDefault();lift(code==='PageUp'?1:-1);plan()}
   return true
  }
  if(code==='KeyV'){silent=!silent;return true}
  if(code==='Slash'){ev.preventDefault();directory();return true}
  if(code==='Enter'||code==='NumpadEnter'){
   ev.preventDefault();const e=closeBy();
   if(b)plan();else if(e)walkIn(e);else directory();
   return true
  }
  if(code==='Backspace'&&guide){guide=null;changed=true;ev.preventDefault();return true}
  if(!b)return false;
  if(code==='Backspace')leave();
  else if(code==='PageUp'||code==='PageDown')lift(code==='PageUp'?1:-1);
  else if(code==='BracketLeft'||code==='BracketRight')next(code==='BracketLeft'?-1:1);
  else return false;
  ev.preventDefault();return true
 }
 $('buildingOpen').onclick=()=>directory();$('buildingClose').onclick=close;
 $('bedQuick').onclick=()=>enter(data.buildings[27].doors[0],true);
 $('roomExit').onclick=()=>leave();$('roomGuide').onclick=plan;
 $('nextRoom').onclick=()=>next(1);$('floorDown').onclick=()=>lift(-1);$('floorUp').onclick=()=>lift(1);
 $('roomStatus').onclick=()=>{if(b)plan();else if(nearDoor)walkIn(nearDoor)};
 panelEl.addEventListener('close',()=>{document.activeElement?.blur()});
 function follow(){
  const m=location.hash.match(/^#(door|bed|visit)-([0-9]{1,3})$/);
  if(!m)return;
  const i=Number(m[2]);
  if(m[1]==='door'){
   if(data.doors[i]){close();outside(i,true)}
  }else if(data.buildings[i]){
   close();
   const block=data.buildings[i];enter(block.doors[0],m[1]==='bed'&&block.kind==='dorm');
  }
 }
 return {draw,key,sync,dismiss,moveLocal,advanceOutside,tickMotion,speedFactor,follow,resetSize(){cache=''},get active(){return !!b}}
}
const indoor=await buildRooms();
