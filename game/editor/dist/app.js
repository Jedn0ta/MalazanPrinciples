import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {TransformControls} from 'three/addons/controls/TransformControls.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {GLTFExporter} from 'three/addons/exporters/GLTFExporter.js';
import {History,LAYERS,FORMAT,VERSION,transformState,applyTransform,validateDocument,numberValue} from './core.mjs';
import {classify,cityObjects,checkGLTF} from './scene.mjs';
import {createDesktopFileSaver} from './desktop-save.mjs';
import {AssetPreview} from './asset-preview.mjs';
import {openZip,describeModels,ZIP_LIMITS} from './zip-reader.mjs';
import {loadZipModel} from './zip-model.mjs';
import {stageImports} from './import-batch.mjs';

const $=id=>document.getElementById(id);
const viewport=$('viewport');
const status=text=>$('status').textContent=text;
const nativeHost=window.chrome?.webview;
const nativeSave=nativeHost?createDesktopFileSaver(nativeHost):null;
let startupFinished=false,nativeReadySent=false;
const scene=new THREE.Scene();scene.background=new THREE.Color('#344a55');
const documentRoot=new THREE.Group();documentRoot.name='MalazDocument';
let world=new THREE.Group();world.name='World';
let library=new THREE.Group();library.name='AssetLibrary';library.visible=false;
documentRoot.add(world,library);scene.add(documentRoot);
const perspective=new THREE.PerspectiveCamera(42,1,0.2,100000);
const ortho=new THREE.OrthographicCamera(-1,1,1,-1,0.2,100000);
let camera=perspective;
let renderer;
try{renderer=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:false});}
catch(error){$('busy-text').textContent='3D zobrazení není dostupné. Zapni hardwarovou akceleraci prohlížeče.';throw error;}
renderer.setPixelRatio(Math.min(devicePixelRatio,1.5));renderer.setClearColor(0x344a55);renderer.outputColorSpace=THREE.SRGBColorSpace;
renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.35;
viewport.prepend(renderer.domElement);
scene.add(new THREE.HemisphereLight(0xc5e5f4,0x697568,2.4));
const sun=new THREE.DirectionalLight(0xffedcf,3.2);sun.position.set(-1200,2400,1000);scene.add(sun);
const fill=new THREE.DirectionalLight(0xb9e8ff,1);fill.position.set(1000,700,-1200);scene.add(fill);
const grid=new THREE.GridHelper(6000,120,0x648086,0x4b6269);grid.position.y=-0.2;grid.material.transparent=true;grid.material.opacity=.24;scene.add(grid);
const orbit=new OrbitControls(camera,renderer.domElement);orbit.enableDamping=false;orbit.maxDistance=20000;orbit.minDistance=2;orbit.maxPolarAngle=Math.PI*.49;orbit.zoomSpeed=1.3;
const gizmo=new TransformControls(camera,renderer.domElement);gizmo.setSize(.85);scene.add(gizmo.getHelper());
const selectionBox=new THREE.Box3Helper(new THREE.Box3(),0x9bffe3);selectionBox.material.depthTest=false;selectionBox.material.transparent=true;selectionBox.renderOrder=999;selectionBox.visible=false;scene.add(selectionBox);
const raycaster=new THREE.Raycaster();const pointer=new THREE.Vector2();
const loader=new GLTFLoader();
let selected=null,placing=null,ghost=null,busy=false,dirty=false,revision=0,sceneLimit=100,renderPending=false,dragStart=null,dragMoved=false;
let assetEntries=[],layerVisible=Object.fromEntries(LAYERS.map(x=>[x,true]));
let autosaveTimer,autosaveRunning=false,pointerStart=null;
const history=new History(()=>{dirty=true;revision++;refresh();scheduleAutosave();});

function render(){renderPending=false;if(selected&&selected.visible){selectionBox.box.setFromObject(selected);selectionBox.visible=true;}else selectionBox.visible=false;renderer.render(scene,camera);$('stats').textContent=`${world.children.length.toLocaleString('cs')} objektů · ${Math.round(renderer.info.render.triangles/1000).toLocaleString('cs')} tis. trojúhelníků`;if(startupFinished&&nativeHost&&!nativeReadySent){nativeReadySent=true;nativeHost.postMessage({type:'editor-ready',objects:world.children.length,assets:assetEntries.length,triangles:renderer.info.render.triangles,drawCalls:renderer.info.render.calls});}}
function invalidate(){if(!renderPending){renderPending=true;requestAnimationFrame(render);}}
function resize(){const w=viewport.clientWidth,h=viewport.clientHeight;renderer.setSize(w,h);perspective.aspect=w/h;perspective.updateProjectionMatrix();if(camera===ortho){const hh=(ortho.top-ortho.bottom)/2;ortho.left=-hh*w/h;ortho.right=hh*w/h;ortho.updateProjectionMatrix();}invalidate();}
new ResizeObserver(resize).observe(viewport);orbit.addEventListener('change',invalidate);gizmo.addEventListener('change',invalidate);
gizmo.addEventListener('dragging-changed',e=>{orbit.enabled=!e.value;if(e.value){dragStart=selected?transformState(selected):null;dragMoved=true;}else if(selected&&dragStart){const obj=selected,before=dragStart,after=transformState(obj);if(after.scale.some(x=>x<.001)){applyTransform(obj,before);status('Velikost musí zůstat kladná.');}else if(JSON.stringify(before)!==JSON.stringify(after))history.record({undo:()=>applyTransform(obj,before),redo:()=>applyTransform(obj,after)});dragStart=null;updateInspector();}});
gizmo.addEventListener('objectChange',()=>{updateInspector();invalidate();});
function lockUI(value,message){busy=value;$('busy').hidden=!value;if(message)$('busy-text').textContent=message;document.querySelectorAll('header button').forEach(b=>b.disabled=value);document.querySelectorAll('.left,.right,.toolbar').forEach(el=>el.inert=value);if(!value)scheduleThumbnails();}
async function run(task,message){if(busy)return;lockUI(true,message);await new Promise(r=>setTimeout(r,30));try{await task();}catch(e){if(e.name==='AbortError')status('Import zrušen. Město a knihovna zůstaly beze změny.');else{console.error(e);status(`Chyba: ${e.message}`);alert(e.message);}}finally{lockUI(false);invalidate();}}
function visibleObject(obj){return obj.userData.editor.visible!==false&&layerVisible[obj.userData.editor.layer]!==false;}
function syncVisibility(){world.children.forEach(o=>o.visible=visibleObject(o));if(selected)attachGizmo();}
function attachGizmo(){gizmo.detach();if(selected?.visible&&!selected.userData.editor.locked)gizmo.attach(selected);}
function select(obj){selected=obj;attachGizmo();updateInspector();updateSceneList();invalidate();}
function refresh(){if(selected&&!world.children.includes(selected))selected=null;syncVisibility();attachGizmo();updateInspector();updateSceneList();$('undo').disabled=!history.undoStack.length;$('redo').disabled=!history.redoStack.length;$('object-count').textContent=world.children.length.toLocaleString('cs');invalidate();}
async function parseGLB(buffer){const gltf=await loader.parseAsync(buffer,'');checkGLTF(gltf);return gltf;}
function frame(object=world,whole=false){
 const box=new THREE.Box3();if(whole){for(const o of world.children)if(o.visible&&o.userData.editor.layer!=='Terén a voda')box.expandByObject(o);}else box.setFromObject(object);
 if(box.isEmpty())box.setFromCenterAndSize(new THREE.Vector3(),new THREE.Vector3(100,50,100));
 const center=box.getCenter(new THREE.Vector3()),size=box.getSize(new THREE.Vector3());const radius=Math.max(size.length()/2,2);
 orbit.target.copy(center);
 if(camera===ortho){const half=Math.max(size.z,size.x/(viewport.clientWidth/viewport.clientHeight))/2*1.12;ortho.top=half;ortho.bottom=-half;ortho.left=-half*viewport.clientWidth/viewport.clientHeight;ortho.right=-ortho.left;ortho.zoom=1;ortho.position.copy(center).add(new THREE.Vector3(0,Math.max(radius*3,5000),0));ortho.up.set(0,0,-1);ortho.updateProjectionMatrix();}
 else {const distance=radius/Math.sin(THREE.MathUtils.degToRad(camera.fov/2))/Math.min(1,camera.aspect);camera.position.copy(center).add(new THREE.Vector3(.65,.95,1).normalize().multiplyScalar(distance*1.05));}
 camera.lookAt(center);orbit.update();invalidate();
}
function setView(top){camera=top?ortho:perspective;orbit.object=camera;gizmo.camera=camera;orbit.enableRotate=!top;$('view-name').textContent=top?'POHLED SHORA':'PERSPEKTIVA';$('view-top').classList.toggle('active',top);$('view-iso').classList.toggle('active',!top);resize();frame(selected||world,!selected);}
function setMode(mode){gizmo.setMode(mode);document.querySelectorAll('[data-mode]').forEach(b=>b.classList.toggle('active',b.dataset.mode===mode));invalidate();}
function updateSnap(){const enabled=$('snap').checked;const step=Math.max(.01,Number($('snap-step').value)||1);gizmo.setTranslationSnap(enabled?step:null);gizmo.setRotationSnap(enabled?THREE.MathUtils.degToRad(Number($('angle-step').value)):null);gizmo.setScaleSnap(enabled?.1:null);}

for(const [kind,title,unit] of [['position','Poloha','jednotky'],['rotation','Natočení','stupně'],['scale','Velikost','násobek']]){
 const div=document.createElement('div');div.className='transform-section';div.innerHTML=`<div class="transform-heading"><span>${title}</span><small>${unit}</small></div><div class="xyz">${['x','y','z'].map(axis=>`<label class="axis-field"><span>${axis.toUpperCase()}</span><input type="number" step="${kind==='scale'?'.1':kind==='rotation'?'1':'.5'}" data-kind="${kind}" data-axis="${axis}" aria-label="${title} ${axis.toUpperCase()}"></label>`).join('')}</div>`;$('transform-fields').append(div);
}
for(const layer of LAYERS){const option=new Option(layer,layer);$('object-layer').add(option);const label=document.createElement('label');const input=document.createElement('input');input.type='checkbox';input.checked=true;input.addEventListener('change',()=>{layerVisible[layer]=input.checked;syncVisibility();updateSceneList();invalidate();scheduleAutosave();});label.append(input,layer);$('layers').append(label);}
function updateInspector(){
 $('inspector').hidden=!selected;$('empty-inspector').hidden=!!selected;$('selection-title').textContent=selected?selected.name:'Vyber objekt';if(!selected)return;
 $('object-name').value=selected.name;$('object-layer').value=selected.userData.editor.layer;$('object-visible').checked=selected.userData.editor.visible!==false;$('object-locked').checked=!!selected.userData.editor.locked;
 document.querySelectorAll('[data-kind]').forEach(input=>{const value=selected[input.dataset.kind][input.dataset.axis];input.value=(input.dataset.kind==='rotation'?THREE.MathUtils.radToDeg(value):value).toFixed(3);input.disabled=selected.userData.editor.locked;});
 for(const id of ['delete','ground'])$(id).disabled=selected.userData.editor.locked;
 $('metadata').textContent=JSON.stringify({editor:selected.userData.editor,source:selected.children[0]?.userData||{}},null,2);
}
function transformCommand(change){if(!selected||selected.userData.editor.locked)return;const obj=selected,before=transformState(obj);try{change(obj);obj.updateMatrixWorld(true);const after=transformState(obj);history.record({undo:()=>applyTransform(obj,before),redo:()=>applyTransform(obj,after)});}catch(e){applyTransform(obj,before);updateInspector();status(e.message);}}
document.querySelectorAll('[data-kind]').forEach(input=>input.addEventListener('change',()=>transformCommand(obj=>{let value=numberValue(input.value,input.dataset.kind);if(input.dataset.kind==='rotation')value=THREE.MathUtils.degToRad(value);obj[input.dataset.kind][input.dataset.axis]=value;})));
function propertyCommand(target,key,value){const before=target[key];history.execute({undo:()=>target[key]=before,redo:()=>target[key]=value});}
$('object-name').addEventListener('change',()=>{if(selected)propertyCommand(selected,'name',$('object-name').value.trim()||'Objekt');});
for(const [id,key] of [['object-visible','visible'],['object-locked','locked']])$(id).addEventListener('change',()=>{if(selected)propertyCommand(selected.userData.editor,key,$(id).checked);});
$('object-layer').addEventListener('change',()=>{if(selected)propertyCommand(selected.userData.editor,'layer',$('object-layer').value);});
function addObject(obj){history.execute({redo:()=>world.add(obj),undo:()=>world.remove(obj)});select(obj);}
function duplicate(){if(!selected)return;const copy=selected.clone(true);copy.name=selected.name+' · kopie';copy.userData.editor.locked=false;copy.userData.editor.visible=true;copy.userData.editor.derivedFrom=selected.uuid;copy.position.x+=Math.max(new THREE.Box3().setFromObject(selected).getSize(new THREE.Vector3()).x*1.1,2);addObject(copy);status('Kopie vytvořena.');}
function remove(){if(!selected||selected.userData.editor.locked)return;const obj=selected;history.execute({redo:()=>world.remove(obj),undo:()=>world.add(obj)});status('Objekt smazán. Ctrl+Z jej vrátí.');}
function ground(){transformCommand(obj=>{const box=new THREE.Box3().setFromObject(obj);const center=box.getCenter(new THREE.Vector3());raycaster.set(new THREE.Vector3(center.x,box.max.y+10000,center.z),new THREE.Vector3(0,-1,0));const hit=raycaster.intersectObjects(world.children.filter(o=>o!==obj&&o.visible),true)[0];if(hit)obj.position.y+=hit.point.y-box.min.y;else throw new Error('Pod objektem není žádný povrch.');});}
function updateSceneList(){if($('scene-panel').hidden)return;const query=$('scene-search').value.toLocaleLowerCase('cs');const objects=world.children.filter(o=>o.name.toLocaleLowerCase('cs').includes(query));const frag=document.createDocumentFragment();for(const obj of objects.slice(0,sceneLimit)){const b=document.createElement('button');b.className='scene-row'+(selected===obj?' active':'')+(!obj.visible?' hidden-object':'');const name=document.createElement('span');name.textContent=obj.name;const note=document.createElement('small');note.textContent=obj.userData.editor.locked?'zámek':!obj.visible?'skrytý':'';b.append(name,note);b.title=obj.name;b.onclick=()=>select(obj);b.ondblclick=()=>{select(obj);frame(obj);};frag.append(b);}$('scene-list').replaceChildren(frag);$('scene-more').hidden=objects.length<=sceneLimit;$('scene-more').textContent=`Dalších 100 (${Math.min(sceneLimit,objects.length)} / ${objects.length})`;}

const labels={quay_straight:'Rovné nábřeží',quay_corner:'Roh nábřeží',quay_end:'Konec nábřeží',quay_parapet:'Kamenný parapet',quay_stairs:'Schody k vodě',quay_slipway:'Skluz k vodě',pier_straight:'Dřevěné molo',pier_corner:'Roh mola',pier_end:'Konec mola',pier_broken:'Poškozené molo',rowboat_open:'Otevřený člun',tree_young:'Mladý strom',tree_umbrella:'Rozložitý strom',tree_wind:'Strom ve větru',tree_pollard:'Ořezaný strom',tree_half_dry:'Proschlý strom',tree_dead:'Suchý strom',tree_twin:'Dvojitý kmen',bush_hedge:'Živý plot',ivy_corner:'Břečťan na rohu',ivy_window:'Břečťan u okna',ivy_patch:'Břečťan',planter_tree:'Strom v květináči',planter_bush:'Keř v květináči',waterfront_rope:'Svinuté lano',waterfront_bollard:'Vyvazovací pachole',waterfront_ring:'Vyvazovací kruh',waterfront_reeds:'Rákosí',waterfront_grass:'Pobřežní tráva'};
Object.assign(labels,{pier_ramp:'Rampa mola',shore_rock:'Skalnatý břeh',shore_gravel:'Štěrkový břeh',shore_sand:'Písčitý břeh',waterfront_piles:'Dřevěné piloty',waterfront_driftwood:'Naplavené dřevo',waterfront_boulder:'Pobřežní balvan',waterfront_breakwater:'Vlnolam',bush_sparse:'Řídký keř',bush_dry:'Suchý keř',ground_green:'Zelený podrost',ground_dry:'Suchý podrost',ground_moss:'Mech'});
const assetPreview=new AssetPreview();
let assetPage=0,thumbnailFrame=0,activeZipImport=null;
const ASSET_PAGE_SIZE=80,thumbnailEntries=new WeakMap(),pendingThumbnails=new Map();
const thumbnailObserver=new IntersectionObserver(changes=>{
 for(const change of changes){
  if(change.isIntersecting&&change.target.isConnected&&change.target.dataset.pending)pendingThumbnails.set(change.target,thumbnailEntries.get(change.target));
  else pendingThumbnails.delete(change.target);
 }
 scheduleThumbnails();
},{root:$('asset-list'),rootMargin:'100px'});
function scheduleThumbnails(){
 if(thumbnailFrame||busy||activeZipImport||previewDialog.open||$('assets-panel').hidden||!pendingThumbnails.size)return;
 thumbnailFrame=requestAnimationFrame(()=>{
  thumbnailFrame=0;
  if(busy||activeZipImport||previewDialog.open||$('assets-panel').hidden)return;
  const [img,entry]=pendingThumbnails.entries().next().value||[];
  if(img){pendingThumbnails.delete(img);thumbnailObserver.unobserve(img);
   if(img.isConnected){try{img.src=thumbnail(entry.template);img.alt='';}catch(error){img.alt='Náhled nedostupný';console.warn(error);}delete img.dataset.pending;}
  }
  scheduleThumbnails();
 });
}
function resetAssetPage(){assetPage=0;$('asset-list').scrollTop=0;renderAssets();}
$('asset-page-prev').onclick=()=>{assetPage--;renderAssets();$('asset-list').scrollTop=0;};
$('asset-page-next').onclick=()=>{assetPage++;renderAssets();$('asset-list').scrollTop=0;};
$('cancel-import').onclick=()=>{if(activeZipImport){activeZipImport.abort();$('cancel-import').disabled=true;$('busy-text').textContent='Ruším import…';}};

const previewDialog=$('asset-preview-dialog');let previewEntry=null;
function openAssetPreview(entry){
 previewEntry=entry;
 $('asset-preview-title').textContent=entry.name;
 $('asset-preview-category').textContent=entry.category;
 previewDialog.showModal();
 assetPreview.open(entry.template,$('asset-preview-stage'));
 const size=assetPreview.current.size;
 const n=value=>value.toLocaleString('cs',{maximumFractionDigits:2});
 $('asset-preview-size').textContent=[size.x,size.y,size.z].map(n).join(' × ')+' · X / Y / Z';
 document.querySelectorAll('[data-preview-view]').forEach(b=>b.classList.toggle('active',b.dataset.previewView==='iso'));
}
$('asset-preview-close').onclick=()=>previewDialog.close();
previewDialog.addEventListener('close',()=>{assetPreview.close();previewEntry=null;scheduleThumbnails();});
$('asset-preview-place').onclick=()=>{const entry=previewEntry;previewDialog.close();if(entry)beginPlacement(entry);};
document.querySelectorAll('[data-preview-view]').forEach(button=>button.onclick=()=>{
 assetPreview.fit(button.dataset.previewView);
 document.querySelectorAll('[data-preview-view]').forEach(b=>b.classList.toggle('active',b===button));
});
new ResizeObserver(()=>{if(previewDialog.open)assetPreview.resize($('asset-preview-stage'));}).observe($('asset-preview-stage'));
$('asset-card-size').onchange=()=>{$('asset-list').classList.toggle('large-cards',$('asset-card-size').value==='large');};
function thumbnail(template){return assetPreview.thumbnail(template);}
function registerTemplate(object,name,category,attach=true){const template=object.clone(true);template.name=name;template.position.set(0,0,0);template.visible=true;template.userData.asset={name,category};delete template.userData.editor;if(attach)library.add(template);return template;}
function normalizeTemplate(object,name,category,attach=true){const copy=object.clone(true);copy.position.set(0,0,0);copy.updateMatrixWorld(true);const box=new THREE.Box3().setFromObject(copy);copy.position.set(-(box.min.x+box.max.x)/2,-box.min.y,-(box.min.z+box.max.z)/2);const group=new THREE.Group();group.add(copy);return registerTemplate(group,name,category,attach);}
function rebuildCatalog(){assetEntries=library.children.map(template=>({template,name:template.userData.asset?.name||template.name,category:template.userData.asset?.category||'Vlastní'}));const categories=[...new Set(assetEntries.map(a=>a.category))];const previous=$('asset-category').value;$('asset-category').replaceChildren(new Option('Všechny kategorie',''),...categories.map(c=>new Option(c,c)));$('asset-category').value=categories.includes(previous)?previous:'';renderAssets();}
function renderAssets(){
 thumbnailObserver.disconnect();pendingThumbnails.clear();
 if(thumbnailFrame)cancelAnimationFrame(thumbnailFrame);thumbnailFrame=0;
 const query=$('asset-search').value.toLocaleLowerCase('cs'),category=$('asset-category').value;
 const filtered=assetEntries.filter(a=>(!category||a.category===category)&&a.name.toLocaleLowerCase('cs').includes(query));
 const frag=document.createDocumentFragment();
 const pages=Math.max(1,Math.ceil(filtered.length/ASSET_PAGE_SIZE));assetPage=Math.max(0,Math.min(assetPage,pages-1));
 $('asset-pagination').hidden=pages===1;$('asset-page-label').textContent=(assetPage+1)+' / '+pages;
 $('asset-page-prev').disabled=assetPage===0;$('asset-page-next').disabled=assetPage===pages-1;
 for(const entry of filtered.slice(assetPage*ASSET_PAGE_SIZE,(assetPage+1)*ASSET_PAGE_SIZE)){
  const card=document.createElement('article');card.className='asset-card'+(placing===entry?' active':'');
  const view=document.createElement('button');view.className='asset-image';view.title='Prohlédnout: '+entry.name;view.setAttribute('aria-label','3D náhled: '+entry.name);
  const img=new Image();img.width=384;img.height=288;img.decoding='async';
  const cached=assetPreview.cachedThumbnail(entry.template);
  if(cached){img.src=cached;img.alt='';}else{img.alt='Připravuji náhled…';img.dataset.pending='true';thumbnailEntries.set(img,entry);}
  const hint=document.createElement('span');hint.className='asset-view-hint';hint.textContent='⤢ 3D náhled';
  view.append(img,hint);view.onclick=()=>openAssetPreview(entry);
  const name=document.createElement('b');name.textContent=entry.name;
  const cat=document.createElement('small');cat.textContent=entry.category;
  const add=document.createElement('button');add.className='asset-place';add.textContent='＋ Vložit';add.title='Vložit do mapy: '+entry.name;add.setAttribute('aria-label','Vložit: '+entry.name);add.onclick=()=>beginPlacement(entry);
  card.append(view,cat,name,add);frag.append(card);
 }
 if(!filtered.length){const empty=document.createElement('p');empty.className='asset-empty';empty.textContent='Žádný model neodpovídá hledání.';frag.append(empty);}
 $('asset-count').textContent=filtered.length+' / '+assetEntries.length;
 $('asset-list').replaceChildren(frag);$('asset-list').querySelectorAll('img[data-pending]').forEach(img=>thumbnailObserver.observe(img));
}
function makeAsset(){if(!selected)return;const name=selected.name+' · asset';const template=registerTemplate(selected,name,'Vlastní');library.remove(template);history.execute({redo:()=>{library.add(template);rebuildCatalog();},undo:()=>{library.remove(template);rebuildCatalog();}});status('Vybraný model přidán do knihovny.');}
function beginPlacement(entry){cancelPlacement();placing=entry;ghost=entry.template.clone(true);ghost.traverse(o=>{if(o.material){const mats=Array.isArray(o.material)?o.material:[o.material];const ghostMats=mats.map(m=>{const c=m.clone();c.transparent=true;c.opacity=.55;c.depthWrite=false;return c;});o.material=Array.isArray(o.material)?ghostMats:ghostMats[0];}});ghost.visible=false;scene.add(ghost);gizmo.detach();$('placement-bar').hidden=false;$('placement-name').textContent=entry.name;renderAssets();status(`Vkládání: ${entry.name}. Klikni na povrch; Shift přidá více kopií.`);}
function cancelPlacement(){if(ghost){scene.remove(ghost);ghost.traverse(o=>{if(o.material)(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>m.dispose());});}ghost=null;placing=null;$('placement-bar').hidden=true;attachGizmo();renderAssets();invalidate();}
function setRay(event){const r=renderer.domElement.getBoundingClientRect();pointer.set((event.clientX-r.left)/r.width*2-1,-(event.clientY-r.top)/r.height*2+1);raycaster.setFromCamera(pointer,camera);}
function placementPoint(event){setRay(event);const hit=raycaster.intersectObjects(world.children.filter(o=>o.visible),true)[0];if(hit)return hit.point;const p=new THREE.Vector3();return raycaster.ray.intersectPlane(new THREE.Plane(new THREE.Vector3(0,1,0),0),p)?p:null;}
renderer.domElement.addEventListener('pointermove',event=>{if(!placing||busy)return;const point=placementPoint(event);ghost.visible=!!point;if(point){ghost.position.copy(point);if($('snap').checked){const step=Math.max(.01,Number($('snap-step').value)||1);ghost.position.x=Math.round(point.x/step)*step;ghost.position.z=Math.round(point.z/step)*step;}}invalidate();});
renderer.domElement.addEventListener('pointerdown',event=>{pointerStart={x:event.clientX,y:event.clientY};dragMoved=false;});
renderer.domElement.addEventListener('pointerup',event=>{
 if(busy||event.button!==0||!pointerStart||Math.hypot(event.clientX-pointerStart.x,event.clientY-pointerStart.y)>5||dragMoved||gizmo.dragging)return;
 if(placing){const point=placementPoint(event);if(!point)return;const obj=placing.template.clone(true);obj.name=placing.name;obj.position.copy(point);if($('snap').checked){const step=Math.max(.01,Number($('snap-step').value)||1);obj.position.x=Math.round(point.x/step)*step;obj.position.z=Math.round(point.z/step)*step;}obj.userData.editor={layer:LAYERS.includes(placing.category)?placing.category:'Vlastní',visible:true,locked:false,assetName:placing.name};delete obj.userData.asset;addObject(obj);if(!event.shiftKey)cancelPlacement();else gizmo.detach();return;}
 if(gizmo.axis)return;setRay(event);const hit=raycaster.intersectObjects(world.children.filter(o=>o.visible),true)[0];let obj=hit?.object;while(obj&&obj.parent!==world)obj=obj.parent;select(obj||null);
});
renderer.domElement.addEventListener('dblclick',()=>{if(selected&&!placing)frame(selected);});

function projectDocument(){return {format:FORMAT,version:VERSION,savedAt:new Date().toISOString(),scene:documentRoot.toJSON(),view:{camera:camera===ortho?'top':'perspective',position:camera.position.toArray(),target:orbit.target.toArray(),ortho:{top:ortho.top,bottom:ortho.bottom,left:ortho.left,right:ortho.right,zoom:ortho.zoom}},layers:layerVisible,source:{name:world.userData.importSource?.path||world.userData.importSource?.file||'Darujhistan harbour',import:world.userData.importSource,units:'design units; not calibrated metres',status:'GAME ADAPTATION'}};}
async function encodeProject(doc){const blob=new Blob([JSON.stringify(doc)],{type:'application/json'});if(typeof CompressionStream==='undefined')return blob;return new Response(blob.stream().pipeThrough(new CompressionStream('gzip'))).blob();}
async function decodeProject(file){if(file.size>350*1024*1024)throw new Error('Projekt je příliš velký (limit 350 MB).');const signature=new Uint8Array(await file.slice(0,2).arrayBuffer());let input=file;if(signature[0]===31&&signature[1]===139){if(typeof DecompressionStream==='undefined')throw new Error('Pro otevření komprimovaného projektu je potřeba aktuální prohlížeč.');input=await new Response(file.stream().pipeThrough(new DecompressionStream('gzip'))).blob();}if(input.size>750*1024*1024)throw new Error('Rozbalený projekt je příliš velký.');return validateDocument(JSON.parse(await input.text()));}
function download(blob,name){if(nativeSave)return nativeSave(blob,name);const a=document.createElement('a'),url=URL.createObjectURL(blob);a.href=url;a.download=name;setTimeout(()=>URL.revokeObjectURL(url),60000);a.click();return Promise.resolve(true);}
async function saveProject(){const savedRevision=revision;const blob=await encodeProject(projectDocument());const saved=await download(blob,`Darujhistan-${new Date().toISOString().slice(0,10)}.malaz`);if(saved){if(revision===savedRevision)dirty=false;status(`Projekt uložen (${(blob.size/1048576).toFixed(1)} MB), včetně knihovny assetů.`);}else status('Uložení nebylo dokončeno. Změny zůstávají v editoru.');return saved;}
function disposeTree(root){const geometries=new Set(),materials=new Set(),textures=new Set();root.traverse(o=>{if(o.geometry)geometries.add(o.geometry);if(o.material)for(const m of Array.isArray(o.material)?o.material:[o.material]){materials.add(m);Object.values(m).forEach(v=>{if(v?.isTexture)textures.add(v);});}});geometries.forEach(g=>g.dispose());materials.forEach(m=>m.dispose());textures.forEach(t=>t.dispose());}
async function loadProject(doc){validateDocument(doc);const parsed=await new THREE.ObjectLoader().parseAsync(doc.scene);const nextWorld=parsed.children.find(c=>c.name==='World'),nextLibrary=parsed.children.find(c=>c.name==='AssetLibrary');if(!nextWorld||!nextLibrary)throw new Error('Chybí obsah projektu.');for(const o of nextWorld.children){o.userData.editor??={layer:classify(o),visible:o.visible,locked:false};if(!LAYERS.includes(o.userData.editor.layer))o.userData.editor.layer='Vlastní';}cancelPlacement();select(null);assetPreview.cache.clear();disposeTree(documentRoot);documentRoot.clear();world=nextWorld;library=nextLibrary;library.visible=false;documentRoot.add(world,library);layerVisible=Object.fromEntries(LAYERS.map(l=>[l,doc.layers?.[l]!==false]));document.querySelectorAll('#layers input').forEach((el,i)=>el.checked=layerVisible[LAYERS[i]]);history.clear();dirty=false;rebuildCatalog();refresh();setView(doc.view?.camera==='top');if(doc.view?.position?.every(Number.isFinite)&&doc.view?.target?.every(Number.isFinite)){camera.position.fromArray(doc.view.position);orbit.target.fromArray(doc.view.target);if(camera===ortho&&doc.view.ortho){for(const key of ['top','bottom','left','right','zoom'])if(Number.isFinite(doc.view.ortho[key]))ortho[key]=doc.view.ortho[key];ortho.updateProjectionMatrix();resize();}orbit.update();}status('Projekt otevřen.');}
async function exportGLB(){const exportScene=new THREE.Scene();for(const object of world.children)if(object.visible)exportScene.add(object.clone(true));const result=await new GLTFExporter().parseAsync(exportScene,{binary:true,onlyVisible:true,trs:true});const saved=await download(new Blob([result],{type:'model/gltf-binary'}),'Darujhistan-upraveny.glb');status(saved?'GLB s viditelnými objekty je uložený.':'Export do souboru nebyl dokončen.');}
let dbPromise;
function database(){return dbPromise??=new Promise((resolve,reject)=>{const request=indexedDB.open('malaz-map-editor',1);request.onupgradeneeded=()=>request.result.createObjectStore('projects');request.onsuccess=()=>resolve(request.result);request.onerror=()=>reject(request.error);});}
async function saveBackup(){if(autosaveRunning||busy){scheduleAutosave();return;}autosaveRunning=true;const snapshotRevision=revision;try{const data=await encodeProject(projectDocument());const db=await database();await new Promise((resolve,reject)=>{const tx=db.transaction('projects','readwrite');tx.objectStore('projects').put(data,'autosave');tx.oncomplete=resolve;tx.onerror=()=>reject(tx.error);tx.onabort=()=>reject(tx.error);});$('autosave-status').textContent='Záloha '+new Date().toLocaleTimeString('cs',{hour:'2-digit',minute:'2-digit'});if(revision!==snapshotRevision)scheduleAutosave();}catch(e){$('autosave-status').textContent='Záloha selhala – ulož projekt do souboru.';console.warn(e);}finally{autosaveRunning=false;}}
function scheduleAutosave(){clearTimeout(autosaveTimer);$('autosave-status').textContent='Čeká na místní zálohu…';autosaveTimer=setTimeout(saveBackup,5000);}
async function restoreBackup(){const db=await database();const blob=await new Promise((resolve,reject)=>{const r=db.transaction('projects').objectStore('projects').get('autosave');r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error);});if(!blob)throw new Error('V tomto prohlížeči zatím není místní záloha.');if(dirty&&!confirm('Nahradit rozpracovanou scénu místní zálohou?'))return;await loadProject(await decodeProject(blob));}

document.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>setMode(b.dataset.mode));
document.querySelectorAll('[data-tab]').forEach(b=>b.onclick=()=>{document.querySelectorAll('[data-tab]').forEach(x=>x.classList.toggle('active',x===b));$('assets-panel').hidden=b.dataset.tab!=='assets';$('scene-panel').hidden=b.dataset.tab!=='scene';updateSceneList();scheduleThumbnails();});
$('space').onchange=()=>{gizmo.setSpace($('space').value);invalidate();};for(const id of ['snap','snap-step','angle-step'])$(id).onchange=updateSnap;
$('undo').onclick=()=>history.undo();$('redo').onclick=()=>history.redo();$('view-top').onclick=()=>setView(true);$('view-iso').onclick=()=>setView(false);$('frame-all').onclick=()=>frame(world,true);
$('grid-toggle').onclick=()=>{grid.visible=!grid.visible;$('grid-toggle').classList.toggle('active',grid.visible);invalidate();};$('focus').onclick=()=>selected&&frame(selected);$('duplicate').onclick=duplicate;$('delete').onclick=remove;$('ground').onclick=ground;$('make-asset').onclick=makeAsset;
$('asset-search').oninput=resetAssetPage;$('asset-category').onchange=resetAssetPage;$('scene-search').oninput=()=>{sceneLimit=100;updateSceneList();};$('scene-more').onclick=()=>{sceneLimit+=100;updateSceneList();};$('cancel-placement').onclick=cancelPlacement;
$('help').onclick=()=>$('help-dialog').showModal();document.querySelector('.dialog-close').onclick=()=>$('help-dialog').close();
const zipDialog=$('zip-import-dialog');let zipState=null,zipPreferred='auto';
function replaceCity(gltf,source){
 const next=[...cityObjects(gltf).children],previous=[...world.children],previousSource=world.userData.importSource;
 if(!next.length)throw new Error('Model neobsahuje žádné objekty města.');
 cancelPlacement();select(null);
 history.execute({redo:()=>{world.clear();world.add(...next);world.userData.importSource=source;},undo:()=>{world.clear();world.add(...previous);world.userData.importSource=previousSource;}});
 frame(world,true);
}
async function importZipSelection(archive,paths,mode,{onProgress}={}){
 paths=[...new Set(paths)];
 if(!['city','assets'].includes(mode)||!paths.length||(mode==='city'&&paths.length!==1))throw new Error('Vyber jeden model města nebo alespoň jeden asset.');
 let total=0;for(const path of paths){const e=archive.byName.get(path);if(!e)throw new Error('Vybraný model v ZIPu chybí.');total+=e.size;}
 if(total>ZIP_LIMITS.selection)throw new Error('Vybrané modely přesahují 500 MB. Vyber menší část.');
 const controller=new AbortController();activeZipImport=controller;
 $('cancel-import').hidden=false;$('cancel-import').disabled=false;
 const progress=$('import-progress');progress.hidden=false;progress.max=paths.length;progress.value=0;
 try{
  const prepared=await stageImports(paths,{
   signal:controller.signal,
   yieldToUI:()=>new Promise(resolve=>requestAnimationFrame(resolve)),
   load:async(path,signal)=>({gltf:await loadZipModel(archive,path,{signal}),path}),
   prepare:item=>{
    let meshes=0;item.gltf.scene.traverse(o=>{if(o.isMesh)meshes++;});if(!meshes)throw new Error('Model neobsahuje geometrii: '+item.path);
    if(mode==='assets'){
     const name=item.path.split('/').pop().replace(/.(glb|gltf)$/i,'').replaceAll('_',' ');
     item.template=normalizeTemplate(item.gltf.scene,name,'ZIP · '+archive.name.replace(/.zip$/i,''),false);
     item.template.userData.asset.source={archive:archive.name,path:item.path};
    }
   },
   dispose:item=>disposeTree(item.gltf.scene),
   onProgress:update=>{
    progress.value=update.completed;
    $('busy-text').textContent='Načítám '+update.completed+' / '+update.total+': '+update.item.split('/').pop();
    onProgress?.(update);
   }
  });
  if(mode==='city'){
   replaceCity(prepared[0].gltf,{archive:archive.name,path:prepared[0].path});
   status('Město ze ZIPu načteno: '+world.children.length.toLocaleString('cs')+' objektů. Ctrl+Z vrátí původní scénu.');
  }else{
   const templates=prepared.map(item=>item.template);
   history.execute({redo:()=>{for(const t of templates)library.add(t);rebuildCatalog();},undo:()=>{for(const t of templates)library.remove(t);rebuildCatalog();}});
   status('Ze ZIPu přidáno '+templates.length+' assetů. Celou sadu vrátí Ctrl+Z.');
  }
  return {objects:world.children.length,assets:assetEntries.length,imported:paths.length,mode};
 }finally{activeZipImport=null;progress.hidden=true;$('cancel-import').hidden=true;scheduleThumbnails();}
}
function setZipMode(mode){
 if(!zipState)return;zipState.mode=mode;
 const models=zipState.models;
 zipState.selected=new Set(mode==='city'?[models.find(m=>m.whole)?.name||models.find(m=>!m.auxiliary&&!m.streaming)?.name||models[0].name]:models.filter(m=>m.asset).map(m=>m.name));
 $('zip-mode-city').checked=mode==='city';$('zip-mode-assets').checked=mode==='assets';
 renderZipModels();
}
function updateZipSelection(){
 if(!zipState)return;const count=zipState.selected.size;
 $('zip-selection-count').textContent='Vybráno '+count+' / '+zipState.models.length+' modelů';
 $('zip-import-confirm').disabled=!count;
 $('zip-import-confirm').textContent=zipState.mode==='city'?'Načíst město':'Přidat '+count+' assetů';
}
function renderZipModels(){
 if(!zipState)return;const state=zipState,showExtra=$('zip-show-extra').checked;
 $('zip-asset-actions').hidden=state.mode==='city';
 $('zip-import-note').textContent=state.mode==='city'?'Vybraný model nahradí město. Knihovna zůstane; celou změnu můžeš vrátit pomocí Ctrl+Z.':'Každý vybraný model bude samostatný asset v knihovně. Město zůstane beze změny.';
 const visible=state.models.filter(m=>showExtra||(!m.auxiliary&&!m.streaming));
 const frag=document.createDocumentFragment();
 for(const model of visible){
  const row=document.createElement('label');row.className='zip-model-row';
  const input=document.createElement('input');input.type=state.mode==='city'?'radio':'checkbox';input.name='zip-model';input.value=model.name;input.checked=state.selected.has(model.name);
  input.onchange=()=>{if(state.mode==='city')state.selected.clear();input.checked?state.selected.add(model.name):state.selected.delete(model.name);updateZipSelection();};
  const body=document.createElement('span');body.className='zip-model-info';const title=document.createElement('strong');title.textContent=model.name.split('/').pop();
  const path=document.createElement('small');path.textContent=model.name;
  const hint=document.createElement('em');hint.textContent=model.hint+(model.whole?' · doporučeno pro město':'');
  body.append(title,path,hint);const size=document.createElement('span');size.className='zip-model-size';size.textContent=(model.size/1048576).toFixed(1)+' MB';row.append(input,body,size);frag.append(row);
 }
 $('zip-model-list').replaceChildren(frag);updateZipSelection();
}
async function openZipPicker(file,preferred='auto'){
 await run(async()=>{
  const archive=await openZip(file),models=describeModels(archive);
  if(!models.length)throw new Error('V ZIPu není žádný GLB ani glTF model. Soubor .blend nejdřív exportuj z Blenderu do GLB.');
  zipState={archive,models,mode:'assets',selected:new Set()};
  $('zip-import-name').textContent=file.name;
  $('zip-import-summary').textContent=models.length+' modelů v '+archive.entries.length+' souborech. Načtou se jen vybrané modely a jejich textury.';
  $('zip-show-extra').checked=false;
  setZipMode(preferred==='auto'?(models.some(m=>m.whole)?'city':'assets'):preferred);
  zipDialog.showModal();
 },'Prohlížím obsah ZIPu…');
}
$('import-zip').onclick=()=>{zipPreferred='auto';$('zip-file').click();};
$('import-zip-assets').onclick=()=>{zipPreferred='assets';$('zip-file').click();};
$('zip-file').onchange=event=>{const file=event.target.files[0];event.target.value='';if(file)openZipPicker(file,zipPreferred);};
$('zip-mode-city').onchange=()=>setZipMode('city');$('zip-mode-assets').onchange=()=>setZipMode('assets');
$('zip-show-extra').onchange=()=>{if(!$('zip-show-extra').checked&&zipState){for(const m of zipState.models)if(m.auxiliary||m.streaming)zipState.selected.delete(m.name);}renderZipModels();};
$('zip-select-assets').onclick=()=>{zipState.selected=new Set(zipState.models.filter(m=>m.asset).map(m=>m.name));renderZipModels();};
$('zip-select-none').onclick=()=>{zipState.selected.clear();renderZipModels();};
$('zip-import-cancel').onclick=()=>zipDialog.close();
zipDialog.addEventListener('close',()=>{zipState=null;});
$('zip-import-confirm').onclick=()=>{if(!zipState)return;const {archive,mode,selected}=zipState;const paths=[...selected];zipDialog.close();run(()=>importZipSelection(archive,paths,mode),'Načítám vybrané modely ze ZIPu…');};

$('save').onclick=()=>run(saveProject,'Ukládám úplný projekt…');$('export').onclick=()=>run(exportGLB,'Exportuji viditelnou geometrii do GLB…');$('open').onclick=()=>$('project-file').click();$('restore').onclick=()=>run(restoreBackup,'Obnovuji místní zálohu…');
$('project-file').onchange=event=>{const file=event.target.files[0];if(!file)return;run(async()=>{if(dirty&&!confirm('Otevřením projektu nahradíš současnou scénu. Pokračovat?'))return;const doc=await decodeProject(file);await loadProject(doc);scheduleAutosave();},'Otevírám projekt…');event.target.value='';};
$('import-asset').onclick=()=>$('asset-file').click();
$('asset-file').onchange=event=>{const files=[...event.target.files];run(async()=>{for(const file of files){if(file.size>150*1024*1024)throw new Error('GLB přesahuje 150 MB.');const gltf=await parseGLB(await file.arrayBuffer());const template=normalizeTemplate(gltf.scene,file.name.replace(/\.glb$/i,''),'Vlastní');library.remove(template);history.execute({redo:()=>{library.add(template);rebuildCatalog();},undo:()=>{library.remove(template);rebuildCatalog();}});}status(`Přidáno ${files.length} vlastních modelů do knihovny.`);},'Importuji assety…');event.target.value='';};
$('import-city').onclick=()=>$('city-file').click();
$('city-file').onchange=event=>{const file=event.target.files[0];event.target.value='';if(!file)return;if(/\.zip$/i.test(file.name)){openZipPicker(file,'city');return;}run(async()=>{if(!confirm('Nahradit město novým GLB? Knihovna zůstane; scénu můžeš vrátit pomocí Zpět.'))return;if(file.size>150*1024*1024)throw new Error('GLB přesahuje 150 MB.');replaceCity(await parseGLB(await file.arrayBuffer()),{file:file.name});status('Nový model načten; původní scénu vrátí Ctrl+Z.');},'Načítám model města…');};
window.addEventListener('keydown',event=>{if(event.target.closest('input,textarea,select')||$('help-dialog').open||previewDialog.open||zipDialog.open||busy)return;const key=event.key.toLowerCase(),modifier=event.ctrlKey||event.metaKey;if(modifier&&['s','z','y','d','o'].includes(key)){event.preventDefault();if(key==='s')run(saveProject,'Ukládám úplný projekt…');if(key==='z')event.shiftKey?history.redo():history.undo();if(key==='y')history.redo();if(key==='d')duplicate();if(key==='o')$('project-file').click();return;}if(modifier||event.altKey)return;if(key==='w')setMode('translate');if(key==='e')setMode('rotate');if(key==='r')setMode('scale');if(key==='f'&&selected)frame(selected);if(key==='home'){event.preventDefault();frame(world,true);}if(key==='delete'){event.preventDefault();remove();}if(key==='escape'){if(placing)cancelPlacement();else select(null);}});
window.malazDesktop=Object.freeze({isDirty:()=>dirty});
window.addEventListener('beforeunload',event=>{if(dirty&&!nativeHost){event.preventDefault();event.returnValue='';}});

async function initialize(){
 try{
 const embeddedElement=document.getElementById('embedded-models');
 const embedded=embeddedElement?JSON.parse(embeddedElement.textContent):null;
 const [city,waterfront,vegetation]=await Promise.all(['darujhistan','waterfront','vegetation'].map(async name=>{
  if(!embedded)return loader.loadAsync(`./models/${name}.glb`);
  const raw=atob(embedded[name]),bytes=new Uint8Array(raw.length);for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i);
  return loader.parseAsync(bytes.buffer,'');
 }));
 embeddedElement?.remove();
 const loaded=cityObjects(city);world.add(...[...loaded.children]);
 for(const [gltf,category] of [[waterfront,'Nábřeží'],[vegetation,'Vegetace']])for(const object of gltf.scene.children){const id=object.userData.asset_id||object.name.replace(/_LOD1$/,'');normalizeTemplate(object,labels[id]||id.replaceAll('_',' '),category);}
 const buildings=world.children.filter(o=>/^DEN/.test(o.name));const signatures=new Set();for(const object of buildings){const floors=object.children[0]?.userData.floors||'?';let geometryId='';object.traverse(o=>{if(o.isMesh&&!geometryId)geometryId=o.geometry.uuid;});const key=floors+geometryId;if(signatures.has(key))continue;signatures.add(key);registerTemplate(object,`Městský dům · ${floors} podl. · ${signatures.size}`,'Budovy');if(signatures.size===12)break;}
 for(const object of world.children.filter(o=>o.userData.editor.layer==='Dominanty').slice(0,8))registerTemplate(object,object.name,'Dominanty');
 rebuildCatalog();refresh();resize();frame(world,true);status(`Darúdžhistán načten · ${world.children.length.toLocaleString('cs')} objektů · ${assetEntries.length} assetů`);
 $('autosave-status').textContent='Záloha se vytvoří po první úpravě.';
 }catch(error){console.error(error);nativeHost?.postMessage({type:'editor-error',message:error.message});status('Načtení selhalo: '+error.message);$('busy-text').textContent='Model se nepodařilo načíst. Obnov stránku.';return;}
 startupFinished=true;lockUI(false);invalidate();
 if(nativeHost&&new URLSearchParams(location.search).get('diagnostics')==='1'){
  await new Promise(resolve=>requestAnimationFrame(resolve));
  try{
   if(new URLSearchParams(location.search).get('zip-check')==='1'){
    const response=await fetch('https://malaz-import-check.local/model.zip');if(!response.ok)throw new Error('ZIP test fixture unavailable.');
    const archive=await openZip(new File([await response.blob()],'Import-check.zip'));
    const models=describeModels(archive),main=models.find(m=>m.whole);if(!main)throw new Error('No primary city in ZIP.');
    const beforeObjects=world.children.length,beforeAssets=assetEntries.length;
    await importZipSelection(archive,[main.name],'city');
    const importedObjects=world.children.length;
    const props=models.filter(m=>m.asset).map(m=>m.name);
    let zipBatchCancelled=null;
    if(props.length>200){
     const steps=history.undoStack.length,unchangedRevision=revision;
     try{await importZipSelection(archive,props,'assets',{onProgress:({completed})=>{if(completed===Math.min(250,props.length))activeZipImport.abort();}});}
     catch(error){if(error.name!=='AbortError')throw error;zipBatchCancelled=true;}
     if(!zipBatchCancelled||assetEntries.length!==beforeAssets||world.children.length!==importedObjects||history.undoStack.length!==steps||revision!==unchangedRevision)throw new Error('Cancelled import changed the project.');
    }
    if(props.length)await importZipSelection(archive,props,'assets');
    let zipUndoRedo=true;
    if(props.length)history.undo();history.undo();
    zipUndoRedo&&=world.children.length===beforeObjects&&assetEntries.length===beforeAssets;
    history.redo();if(props.length)history.redo();
    zipUndoRedo&&=world.children.length===importedObjects&&assetEntries.length===beforeAssets+props.length;
    await new Promise(resolve=>requestAnimationFrame(resolve));render();
    const zipLibraryCount=assetEntries.length;
    const zipLibraryPaged=$('asset-list').querySelectorAll('.asset-card').length<=ASSET_PAGE_SIZE;
    const lastEntry=assetEntries.at(-1);$('asset-search').value=lastEntry.name;resetAssetPage();
    const zipLastAssetPreview=$('asset-list').textContent.includes(lastEntry.name)&&thumbnail(lastEntry.template).startsWith('data:image/png;base64,');
    $('asset-search').value='';resetAssetPage();
    if(!zipLibraryPaged||!zipLastAssetPreview)throw new Error('Large library navigation failed.');
    let textures=0;world.traverse(o=>{if(o.material)for(const m of Array.isArray(o.material)?o.material:[o.material])if(m.map?.image?.width)textures++;});
    nativeHost.postMessage({type:'editor-zip-checked',zipImported:importedObjects>0,zipUndoRedo,zipObjects:importedObjects,zipAssets:props.length,zipBatchCancelled,zipLibraryCount,zipLibraryPaged,zipLastAssetPreview,zipModels:models.length,zipTriangles:renderer.info.render.triangles,zipTexturedMeshes:textures,zipMainModel:main.name});
   }
   dirty=true;revision++;const saved=await saveProject();let projectReloaded=false;
   if(saved&&new URLSearchParams(location.search).get('zip-check')==='1'){
    const expectedObjects=world.children.length,expectedAssets=assetEntries.length;
    const response=await fetch('https://malaz-import-check.local/project.malaz');if(!response.ok)throw new Error('Saved project not readable.');
    await loadProject(await decodeProject(await response.blob()));
    await new Promise(resolve=>requestAnimationFrame(resolve));render();
    let loadedMaps=0;world.traverse(o=>{if(o.material)for(const m of Array.isArray(o.material)?o.material:[o.material])if(m.map?.image?.width)loadedMaps++;});
    projectReloaded=world.children.length===expectedObjects&&assetEntries.length===expectedAssets&&loadedMaps>0;
   }
   nativeHost.postMessage({type:'editor-io-checked',saved,dirty,projectReloaded});
  }
  catch(error){nativeHost.postMessage({type:'editor-error',message:error.message});}
 }
}
lockUI(true,'Načítám Darúdžhistán a knihovnu modelů…');initialize();
