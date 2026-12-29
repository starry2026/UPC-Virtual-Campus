const get=id=>document.getElementById('d-'+id).textContent.trim();
const config=JSON.parse(get('config'));
const {batches,lights,worlds,src:glsl,sh,avg}=config;
const decode=x=>Uint8Array.fromBase64?Uint8Array.fromBase64(x):Uint8Array.from(atob(x),c=>c.charCodeAt(0));
const js=text=>URL.createObjectURL(new Blob([text],{type:'text/javascript'}));
const core=js(decode(get('core'))), main=js(new TextDecoder().decode(decode(get('module'))).replaceAll('./three.core.min.js',core));
const T=await import(main);
const R=new T.WebGLRenderer({canvas:$('scene'),powerPreference:'high-performance',antialias:false,alpha:false});
R.autoClear=false;R.debug.onShaderError=(gl,pr,vs,fs)=>{throw Error(gl.getProgramInfoLog(pr)+' / '+gl.getShaderInfoLog(fs)+' / '+gl.getShaderInfoLog(vs))};
const gl=R.getContext(), V=(x,y,z)=>new T.Vector3(x,y,z), M=()=>new T.Matrix4(),A=(arr,n,normalized=false)=>new T.BufferAttribute(arr,n,normalized);
const lightMode=gl.getParameter(gl.MAX_TEXTURE_SIZE)<16384||matchMedia('(pointer:coarse)').matches||new URLSearchParams(location.search).has('lite');
const tick=()=>new Promise(r=>requestAnimationFrame(r));
async function unpack(n,type=Uint8Array){
 const stream=new Blob([decode(get(n))]).stream().pipeThrough(new DecompressionStream("gzip"));
 return new type(await new Response(stream).arrayBuffer())
}
function scan(a){for(let i=1;i<a.length;i++)a[i]+=a[i-1];return a}
async function image(id){
 const blob=new Blob([decode(get(id))],{type:'image/'+(id.endsWith('.png')?'png':'jpeg')});
 return await createImageBitmap(blob,{premultiplyAlpha:'none',colorSpaceConversion:'none'})
}
const U={},put=(k,v)=>{if(U[k])U[k].value=v;else U[k]={value:v};return v};
const vector=(k,a)=>put(k,V(...a));
function withMips(obj,clamp=false){
 obj.needsUpdate=true;obj.flipY=false;obj.generateMipmaps=true;obj.minFilter=T.LinearMipmapLinearFilter;obj.magFilter=T.LinearFilter;
 if(!clamp)obj.wrapS=obj.wrapT=T.RepeatWrapping;obj.anisotropy=4;return obj
}
function surface(kind,uniforms,depth=false){
 return new T.RawShaderMaterial({uniforms,glslVersion:T.GLSL3,vertexShader:glsl[kind],fragmentShader:glsl[depth?'depth':'scene'],side:T.DoubleSide,depthWrite:true,depthTest:true})
}
function quad(fs,uniforms){
 const s=new T.Scene(),g=new T.BufferGeometry();
 g.setAttribute('position',A(new Float32Array(9),3));
 const ob=new T.Mesh(g,new T.RawShaderMaterial({uniforms,glslVersion:T.GLSL3,vertexShader:glsl.pass,fragmentShader:glsl[fs],depthWrite:false,depthTest:false}));
 ob.frustumCulled=false;s.add(ob);return s
}
notice('正在展开校园建筑与道路',15);await tick();
const [pos0,ix,nor,col,mat,pane]=await Promise.all([unpack('pos',Uint32Array),unpack('indices',Uint32Array),unpack('nor',Int8Array),unpack('col',Uint16Array),unpack('mat'),unpack('pane')]);
scan(ix);const index=A(ix,1);
const N=mat.length,pa=new Uint32Array(pos0.length);
for(let i=0;i<3;i++){const p=scan(pos0.subarray(i*N,(i+1)*N));for(let j=0;j<N;j++)pa[j*3+i]=p[j]}
const attributes={shadeCode:A(await unpack('shadeUV'),4,true),pos:A(new Float32Array(pa.buffer),3),nor:A(nor,3,true),col:A(col,3,true),mat:A(mat,1),paneCoord:A(pane,4,true)};
function geom(){
 const g=new T.BufferGeometry();for(const [k,v] of Object.entries(attributes))g.setAttribute(k,v);
 g.setIndex(index);g.setAttribute('position',attributes.pos);return g
}
const [leaf,trees,faces]=await Promise.all([unpack('leaf',Float32Array),unpack('trees',Float32Array),unpack('branches',Uint16Array)]);
const view=new T.Scene(),shade=new T.Scene(), vp=put('vp',M()),light=put('light',M()),rays=put('rays',new T.Matrix3());
const cam=new T.PerspectiveCamera(50,1,.12,14000),emptyCam=new T.Camera();cam.up.set(0,0,1);
let seed=9852;const grid=Uint8Array.from({length:512*512},()=>{seed=(seed*1664525+1013904223)>>>0;return seed>>>24});
put('noiseT',withMips(new T.DataTexture(grid,512,512,T.RedFormat)));
put('average',new Float32Array(avg));put('probeSH',new Float32Array(27));put('eye',cam.position);
put('time',0);put('climate',new T.Vector2());put('floorAmount',0);put('plane',new T.Vector4(0,0,1,-.13));
const roof=put('roofField',new T.DataTexture(await unpack('shelter'),3072,3072,T.RGBAFormat));
roof.needsUpdate=true;roof.minFilter=roof.magFilter=T.NearestFilter;
put('tick',0);put('orbit',3);put('sun',V(0,0,1));put('quality',0);
notice('正在载入贴图、楼牌与树木',35);await tick();
await Promise.all(Object.entries(config.pictures).map(async ([key,file])=>put(key,withMips(new T.Texture(await image(file)),true))));
U.storm.value.wrapS=T.RepeatWrapping;
const [skyV,colors,relief,finish]=await Promise.all([unpack('exposure'),unpack('paint'),unpack('relief'),unpack('finishes')]);
const exposure=new T.DataTexture(skyV,8192,skyV.length/16384,T.RGFormat);
exposure.magFilter=exposure.minFilter=T.LinearFilter;exposure.needsUpdate=true;put('facadeMap',exposure);
const bytes=1024*1024*4,paint=new Uint8Array(bytes*20);
paint.set(colors.subarray(0,11*bytes));paint.set(finish,11*bytes);paint.set(colors.subarray(11*bytes),19*bytes);
const layer=(data,n,format)=>{const t=new T.DataArrayTexture(data,1024,1024,n);t.format=format;return withMips(t)};
put('paintMap',layer(paint,20,T.RGBAFormat));put('reliefMap',layer(relief,10,T.RGFormat));
const shadowSize=Math.min(R.capabilities.maxTextureSize,4096);
const shadowDepth=new T.DepthTexture(shadowSize,shadowSize,T.UnsignedIntType);shadowDepth.compareFunction=T.LessEqualCompare;
shadowDepth.minFilter=shadowDepth.magFilter=T.LinearFilter;
const shadowFB=new T.WebGLRenderTarget(shadowSize,shadowSize,{depthTexture:shadowDepth,depthBuffer:true,stencilBuffer:false,format:T.RedFormat});
put('shadow',shadowDepth);
const depthU={vp:U.light,tick:{value:0},leaf:U.leaf};
const campusMat=surface('model',U),water=campusMat.clone();water.uniforms=U;water.transparent=true;
const staticMesh=new T.Mesh(geom(),surface('model',depthU,true));staticMesh.frustumCulled=false;shade.add(staticMesh);
for(let i=0;i<batches.length;i++){
 const [first,n,x,y,z,a,b,c]=batches[i],geo=geom();
 geo.setDrawRange(first,n);geo.boundingSphere=new T.Sphere(V(x,y,z),Math.hypot(a,b,c)+.001);
 const piece=new T.Mesh(geo,i===batches.length-1?water:campusMat);
 view.add(piece)
}
const treeMat=surface('tree',U),woodShadow=surface('tree',depthU,true);
const attr=new T.InterleavedBuffer(leaf,10),treeAttributes={};
for(const [key,off,len] of [['pos',0,3],['nor',3,3],['col',6,3],['mat',9,1]])treeAttributes[key]=new T.InterleavedBufferAttribute(attr,len,off);
function forest(indices,instances,shader,parent){
 const g=new T.InstancedBufferGeometry(),buf=new T.InstancedInterleavedBuffer(instances,8);
 g.setIndex(A(indices,1));for(const [key,at] of Object.entries(treeAttributes))g.setAttribute(key,at);
 g.setAttribute('position',treeAttributes.pos);g.setAttribute('shift',new T.InterleavedBufferAttribute(buf,4,0));g.setAttribute('tint',new T.InterleavedBufferAttribute(buf,4,4));
 g.instanceCount=instances.length/8;const ob=new T.Mesh(g,shader);ob.frustumCulled=false;parent.add(ob);return {g,buf}
}
const far=[],med=[];let card=0;
for(let i=0;i<faces.length;){
 if(leaf[faces[i]*10+9]===24){
  if(card%6===0)far.push(...faces.subarray(i,i+6));if(card%3===0)med.push(...faces.subarray(i,i+6));card++;i+=6
 }else {if(i<204)far.push(...faces.subarray(i,i+3));if(i<354)med.push(...faces.subarray(i,i+3));i+=3}
}
forest(new Uint16Array(med),trees,woodShadow,shade);
const lod=[faces,new Uint16Array(med),new Uint16Array(far)].map(f=>forest(f,new Float32Array(trees.length),treeMat,view));
const frustum=new T.Frustum(),sphere=new T.Sphere();
function cull(){
 frustum.setFromProjectionMatrix(vp);const count=[0,0,0];
 for(let j=0;j<trees.length;j+=8){
  const t=trees[j+3];sphere.center.fromArray(trees,j);sphere.center.z+=.48*t;sphere.radius=t*.97;
  if(!frustum.intersectsSphere(sphere))continue;
  const dist=cam.position.distanceToSquared(sphere.center);
  if(dist>(cam.position.z<120?500000:3900000))continue;
  const k=dist<2400?0:dist<20164?1:2;
  lod[k].buf.array.set(trees.subarray(j,j+8),8*count[k]++)
 }
 lod.forEach(({g,buf},k)=>{g.instanceCount=count[k];buf.needsUpdate=true})
}
const shower=new T.Scene(),streaks=new T.InstancedBufferGeometry();
streaks.setAttribute('position',A(new Float32Array(18),3));streaks.instanceCount=0;
const flakes=new T.Mesh(streaks,new T.RawShaderMaterial({uniforms:U,glslVersion:T.GLSL3,vertexShader:glsl.drops,fragmentShader:glsl.trails,transparent:true,side:T.DoubleSide,forceSinglePass:true,depthWrite:false,depthTest:true}));
flakes.frustumCulled=false;shower.add(flakes);
const reflectedCamera=new T.Camera(),originalVP=M(),reflectXY=M().makeScale(1,1,-1).setPosition(0,0,.26);
const floorFB=new T.WebGLRenderTarget(1,1,{depthBuffer:true});
put('floorImage',floorFB.texture);
const wetShader=kind=>new T.RawShaderMaterial({uniforms:U,glslVersion:T.GLSL3,vertexShader:glsl[kind],fragmentShader:glsl.floor,side:T.DoubleSide,depthTest:true});
const reflectedModels=wetShader('model'),reflectedBranches=wetShader('tree');
const originals=view.children.map(obj=>obj.material);
function puddles(){
 const amount=U.climate.value.x>0&&cam.position.z<80.&&pitch<.48;
 put('floorAmount',amount?1:0);if(!amount)return;
 originalVP.copy(vp);vp.multiply(reflectXY);reflectedCamera.projectionMatrix.copy(vp);
 view.children.forEach((o,i)=>o.material=originals[i]===treeMat?reflectedBranches:reflectedModels);
 cull();R.setRenderTarget(floorFB);R.setClearColor(0,0);R.clear();R.render(view,reflectedCamera);R.setClearColor(0,1);
 view.children.forEach((o,i)=>o.material=originals[i]);vp.copy(originalVP)
}
const sky=quad('sky',U), linear=R.extensions.has('EXT_color_buffer_float');
const fb=new T.WebGLRenderTarget(1,1,{type:linear?T.HalfFloatType:T.UnsignedByteType,depthTexture:new T.DepthTexture(1,1,T.UnsignedIntType),samples:linear?2:0});
put('src',fb.texture);put('dep',fb.depthTexture);const res=put('res',new T.Vector2(1,1)),post=quad('post',U);
put('viewportPx',res);
let wx=0,approachAt=null;
put('arrival',0);
const [shipData,lightData]=await Promise.all([unpack('craft',Float32Array),unpack('glow',Float32Array)]);
function skymesh(geometry,key,additive=false){
 const s=new T.Scene(),mat=new T.RawShaderMaterial({uniforms:U,glslVersion:T.GLSL3,vertexShader:glsl[key+'V'],fragmentShader:glsl[key+'F'],side:T.DoubleSide,transparent:additive,depthWrite:!additive,depthTest:true,blending:additive?T.AdditiveBlending:T.NoBlending});
 mat.forceSinglePass=true;
 const mesh=new T.Mesh(geometry,mat);mesh.frustumCulled=false;s.add(mesh);return s
}
const shipGeo=new T.BufferGeometry(),decor=new T.InterleavedBuffer(shipData,9);
for(const [k,key]of ['hull','axis','params'].entries())shipGeo.setAttribute(key,new T.InterleavedBufferAttribute(decor,3,k*3));
shipGeo.setAttribute('position',shipGeo.getAttribute('hull'));
const polys=new Uint32Array(shipData.length/6);
for(let i=0;i<polys.length;i+=6){let b=i/6*4;polys.set([b,b+1,b+2,b,b+2,b+3],i)}
shipGeo.setIndex(A(polys,1));
const mothership=skymesh(shipGeo,'craft'),lightGeo=new T.InstancedBufferGeometry();
lightGeo.setAttribute('position',A(new Float32Array(18),3));lightGeo.instanceCount=lightData.length/4;
lightGeo.setAttribute('anchor',new T.InstancedBufferAttribute(lightData,4));
const radiance=skymesh(lightGeo,'lamp',true);
function setWeather(i){
 wx=(i+config.weather.length)%config.weather.length;
 mark('weather',wx);changed=true
}
function evolve(dt){
 const state=U.climate.value,k=Math.min(.25,dt*1.47);
 state.x+=T.MathUtils.clamp(Number(wx===1)-state.x,-k,k);
 state.y+=T.MathUtils.clamp(Number(wx===2)-state.y,-k,k);
}
let angle=0,pitch=0,env=-1,ready=false,viewId=0,task=0,changed=true;
const names=['图书馆总馆','南门','实验室','公寓','校园全景','光华大道','凤华路'];
const spots=[[-27,184,37,1,12.6],[-11.58,-211.3,2.15,0,13],[-23,-135.16,25.6,270,1],[-167,276.7,1.87,88,11],[-178,280,44,0,9],[25,35,2.1,0,7],[-76.5,218,1.68,1,-3]];
// INSIDE
function size(){
 indoor.resetSize();
 const w=innerWidth,h=innerHeight,d=Math.min(devicePixelRatio,lightMode?1.5:2.5,1920/w,1200/h);
 R.setSize(Math.round(d*w),Math.round(d*h),false);
 fb.setSize(R.domElement.width,R.domElement.height);res.set(fb.width,fb.height);
 floorFB.setSize(Math.max(64,Math.round(fb.width*.42)),Math.max(64,Math.round(fb.height*.42)));
 cam.aspect=w/h;cam.fov=Math.max(49,2*Math.atan(.65/cam.aspect)*180/Math.PI);cam.updateProjectionMatrix();changed=true
}
function mark(id,i){Array.from($(id).children).forEach((el,j)=>el.setAttribute('aria-pressed',String(i===j)))}
function place(i,alt=false){
 indoor.dismiss();viewId=i;const [x,y,z,a,h]=alt?[-8,-191,12,319,10]:spots[i];cam.position.set(x,y,z);
 angle=a*Math.PI/180;pitch=h*Math.PI/180;mark('views',i);changed=true
}
async function environment(i){
 const id=++task;if(i===env){$('mode').textContent=worlds[i][0];return}
 $('mode').textContent='正在更新光照…';
 const bitmap=await image('sky'+i);
 if(id!==task){bitmap.close();return}
 const dom=withMips(new T.Texture(bitmap),true);dom.wrapS=T.RepeatWrapping;dom.anisotropy=2;
 const old=U.dome?.value;put('dome',dom);if(old){old.dispose();old.image.close()}
 env=i;approachAt=null;put('orbit',i);U.probeSH.value.set(sh[i]);for(const [j,n] of ['fillLight','beam','haze'].entries())vector(n,lights[i][j]);
 const sun=vector('sun',worlds[i][1]),center=V(122,226,0);
 const m=M().lookAt(center,center.clone().sub(sun),cam.up).setPosition(center).invert();
 light.makeScale(1/924,1/840,-1/1500).multiply(m);
 R.setRenderTarget(shadowFB);R.clear();R.render(shade,emptyCam);R.setRenderTarget(null);
 $('mode').textContent=worlds[i][0];mark('worlds',i);changed=true
}
function render(t){
 indoor.sync();
 const dir=V(Math.sin(angle)*Math.cos(pitch),Math.cos(angle)*Math.cos(pitch),Math.sin(pitch));
 cam.lookAt(cam.position.clone().add(dir));cam.updateMatrixWorld(true);vp.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);
 const fy=Math.tan(cam.fov*Math.PI/360);rays.setFromMatrix4(cam.matrixWorld).multiply(new T.Matrix3().set(fy*cam.aspect,0,0,0,fy,0,0,0,-1));
 U.time.value=U.tick.value=t*.001;
 puddles();cull();R.setRenderTarget(fb);R.clear();R.render(sky,emptyCam);
 if(env===10){if(approachAt===null)approachAt=t;U.arrival.value=Math.max(0,(t-approachAt)/1000);R.render(mothership,cam)}
 R.render(view,cam);if(env>=9)R.render(radiance,cam);
 const level=U.climate.value;
 if(level.x+level.y>.001){streaks.instanceCount=level.x>level.y?46000:23500;R.render(shower,emptyCam)}
 indoor.draw(t);
 R.setRenderTarget(null);R.clear();R.render(post,emptyCam)
}
function items(name,titles,fn){titles.forEach((t,i)=>{const e=document.createElement('button');e.textContent=t;e.onclick=()=>fn(i);$(name).appendChild(e)})}
items('weather',config.weather,setWeather);setWeather(0);items('views',names,place);items('worlds',worlds.map(w=>w[0].split(' · ')[0]),environment);
$('credits').textContent=config.credits;
$('screen').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();
$('info').onclick=()=>$('about').showModal();$('close').onclick=()=>$('about').close();
const keys=new Set();let drag=null,last=0,painted=0,alt=false;
const stick=$('thumb'),knob=stick.querySelector('i'),pad={x:0,y:0,id:null,climb:0};
function releasePad(e){
 if(e&&pad.id!==e.pointerId)return;
 pad.x=pad.y=0;pad.id=null;knob.style.transform='';
}
function thumbDrag(e){
 if(e.pointerId!==pad.id)return;
 const r=stick.getBoundingClientRect(),u=e.clientX-r.x-r.width*.5,v=e.clientY-r.y-r.height*.5,
 len=Math.hypot(u,v),travel=r.width*.305,level=Math.max(0,Math.min(1,(len-3)/(travel-3))),gain=level/Math.max(.001,len);
 pad.x=u*gain;pad.y=-v*gain;
 knob.style.transform='translate('+(pad.x*travel)+'px,'+(-pad.y*travel)+'px)';
}
stick.onpointerdown=e=>{e.preventDefault();if(pad.id!==null)return;stick.setPointerCapture(e.pointerId);pad.id=e.pointerId;thumbDrag(e)};
stick.onpointermove=thumbDrag;stick.onlostpointercapture=stick.onpointercancel=stick.onpointerup=releasePad;
for(const [name,sign] of [['ascend',1],['descend',-1]]){
 const b=$(name);
 b.onpointerdown=e=>{e.preventDefault();b.setPointerCapture(e.pointerId);pad.climb=sign};
 b.onlostpointercapture=b.onpointerup=b.onpointercancel=()=>{if(pad.climb===sign)pad.climb=0};
}
function clearInput(){keys.clear();drag=null;releasePad();pad.climb=0}
const canvas=$('scene');canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY]};
canvas.onpointermove=e=>{if(!drag)return;angle+=(e.clientX-drag[0])*.003;pitch=Math.max(-1.566,Math.min(1.566,pitch-(e.clientY-drag[1])*.003));drag=[e.clientX,e.clientY];changed=true};
canvas.onlostpointercapture=canvas.onpointercancel=canvas.onpointerup=()=>drag=null;
function move(x,y,z){
 if(indoor.active){indoor.moveLocal(x,y);return}
 indoor.advanceOutside(Math.cos(angle)*x+Math.sin(angle)*y,-Math.sin(angle)*x+Math.cos(angle)*y,z)
}
canvas.onwheel=e=>{e.preventDefault();const d=-Math.sign(e.deltaY)*(indoor.active?.49:Math.min(23,1.6+cam.position.z*.074));move(0,d*Math.cos(pitch),indoor.speedFactor(false)?0:d*Math.sin(pitch))};
onkeydown=e=>{
 if(e.repeat||$('about').open||indoor.key(e))return;
 if(/^(Key[WASDQE]|ShiftLeft|ShiftRight)$/.test(e.code))keys.add(e.code);
 if(e.code==='KeyX')environment((env+(e.shiftKey?worlds.length-1:1))%worlds.length);
 if(e.code==='Digit9'||e.code==='Numpad9')setWeather(wx+(e.shiftKey?-1:1));
 if(e.code==='Digit0'||e.code==='Numpad0')place(6);
 if(e.code==='KeyC')place((viewId+1)%spots.length);
 if(e.code==='KeyZ'){place(2,alt);alt=!alt}
 if(e.code==='KeyR')place(0);
 if(e.code==='KeyH')$('nav').hidden=!$('nav').hidden
};
onkeyup=e=>keys.delete(e.code);onblur=clearInput;
onresize=size;size();place(0);indoor.follow();window.addEventListener('hashchange',indoor.follow);
canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();fail('显存不足或图形上下文中断，释放显存后请刷新页面。')});
document.addEventListener('visibilitychange',()=>{if(document.hidden)clearInput()});
notice('正在生成实时阴影与环境光',78);await tick();await environment(config.start);render(0);
notice('正在检查画面',96);await tick();render(1);
if(gl.getError()!==0)throw Error('WebGL 无法完成绘制');
$('cover').hidden=true;document.body.dataset.ready='yes';
function loop(t){
 const dt=Math.min(.117,(t-last)/1000);last=t;
 indoor.tickMotion(Math.min(.062,dt));
 if($('buildings').open||$('about').open){
  if(keys.size||drag||pad.id!==null||pad.climb)clearInput();
 }else if(pad.id!==null||pad.climb){
  const speed=dt*(indoor.active?2.71:(indoor.speedFactor(false)||Math.min(38,6.65+cam.position.z*.227)));
  move(pad.x*speed,pad.y*speed,pad.climb*speed);
 }else if(keys.size){
  const k=a=>Number(keys.has('Key'+a)),fast=keys.has('ShiftLeft')||keys.has('ShiftRight'),speed=dt*(indoor.active?(fast?4.147:2.366)/Math.max(1,Math.hypot(k('D')-k('A'),k('W')-k('S'))):(indoor.speedFactor(fast)||(fast?66:Math.min(33,5.7+cam.position.z*.165))));
  move((k('D')-k('A'))*speed,(k('W')-k('S'))*speed,(k('E')-k('Q'))*speed)
 }
 evolve(dt);
 if(changed||wx!==0||U.climate.value.lengthSq()>.00001||t-painted>90){render(t);painted=t;changed=false}
 requestAnimationFrame(loop)
}
requestAnimationFrame(loop);
