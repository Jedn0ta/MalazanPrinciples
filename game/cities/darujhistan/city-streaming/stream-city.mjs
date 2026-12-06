/* Engine adapter for the editor's Three.js. No geometry is embedded here.
 * Inject THREE and a GLTFLoader wrapper; URLs resolve against world.json.
 * Calls are serialized, failed loads roll back, cache entries are reference
 * counted per loaded chunk. Editing patches survive unload/reload.
 */
const intersectsXZ=(a,b)=>a[0][0]<=b[1][0]&&a[1][0]>=b[0][0]&&a[0][2]<=b[1][2]&&a[1][2]>=b[0][2];
const defaultJSON=async url=>{const r=await fetch(url);if(!r.ok)throw Error(`HTTP ${r.status}: ${url}`);return r.json();};
function validTransform(t){
 const sizes={translation:3,rotation:4,scale:3,matrix:16};
 if(!t||typeof t!=='object'||Array.isArray(t))throw Error('Invalid transform');
 if(t.matrix&&Object.keys(t).some(k=>k!=='matrix'))throw Error('Use matrix or TRS, not both');
 for(const [k,v] of Object.entries(t))if(!sizes[k]||!Array.isArray(v)||v.length!==sizes[k]||!v.every(Number.isFinite))throw Error(`Invalid transform ${k}`);
}
function applyTransform(object,t){
 validTransform(t);object.position.set(0,0,0);object.quaternion.set(0,0,0,1);object.scale.set(1,1,1);
 object.matrixAutoUpdate=!t.matrix;
 if(t.matrix)object.matrix.fromArray(t.matrix);
 else {if(t.translation)object.position.fromArray(t.translation);if(t.rotation)object.quaternion.fromArray(t.rotation);if(t.scale)object.scale.fromArray(t.scale);object.updateMatrix();}
 object.updateMatrixWorld(true);
}
export class StreamedCity {
 constructor({THREE,loadGLB,fetchJSON=defaultJSON,includeCollision=false,modelQuality='city'}){
  if(!THREE||!loadGLB)throw Error('THREE and loadGLB are required');
  if(!['city','authored'].includes(modelQuality))throw Error('Unknown model quality');
  Object.assign(this,{THREE,loadGLB,fetchJSON,includeCollision,modelQuality});
  this.group=new THREE.Group();this.group.name='Darujhistan streamed city';
  this.chunks=new Map();this.packs=new Map();this.entities=new Map();this.patches=new Map();this.pins=new Set();this.queue=Promise.resolve();this.closed=false;
 }
 enqueue(fn){const next=this.queue.then(fn);this.queue=next.catch(()=>{});return next;}
 async open(worldURL){
  if(this.world)throw Error('City already open');
  this.url=new URL(worldURL,globalThis.location?.href??'file:///');
  this.world=await this.fetchJSON(this.url.href);
  if(this.world.format!=='malaz-streamed-city'||this.world.version!==1)throw Error('Unsupported world format');
  this.catalog=await this.fetchJSON(new URL(this.world.catalog,this.url).href);
  if(this.catalog.format!=='malaz-asset-catalog'||this.catalog.version!==1)throw Error('Unsupported catalog');
  return this;
 }
 async acquire(pack){
  let entry=this.packs.get(pack);
  if(!entry){
   entry={refs:0,promise:this.loadGLB(new URL(pack,this.url).href)};this.packs.set(pack,entry);
   try{entry.gltf=await entry.promise;entry.nodes=new Map();entry.gltf.scene.traverse(n=>{if(n.userData.assetId)entry.nodes.set(n.userData.assetId,n);});}
   catch(error){this.packs.delete(pack);throw error;}
  }else await entry.promise;
  entry.refs++;return entry;
 }
 release(pack){
  const entry=this.packs.get(pack);if(!entry||--entry.refs>0)return;
  const geometries=new Set(),materials=new Set(),textures=new Set(),bitmaps=new Set();entry.gltf.scene.traverse(o=>{if(o.geometry)geometries.add(o.geometry);for(const m of (Array.isArray(o.material)?o.material:[o.material]))if(m)materials.add(m);});
  for(const m of materials)for(const value of Object.values(m))if(value?.isTexture){textures.add(value);if(value.image?.close)bitmaps.add(value.image);}
  for(const g of geometries)g.dispose();for(const m of materials)m.dispose();for(const t of textures)t.dispose();for(const b of bitmaps)b.close();this.packs.delete(pack);
 }
 async loadChunk(info){
  if(this.chunks.has(info.id))return;
  const data=await this.fetchJSON(new URL(info.uri,this.url).href);
  if(data.id!==info.id)throw Error(`Chunk ID mismatch: ${info.id}`);
  const instances=data.instances.filter(o=>this.includeCollision||o.role!=='collision');
  const selected=o=>{const a=this.catalog.assets[o.asset];if(!a)throw Error(`Unknown asset: ${o.asset}`);return this.modelQuality==='authored'?(a.lods?.find(l=>l.level===0)??a):a;};
  const required=[...new Set(instances.map(o=>selected(o).pack))];
  const acquired=[],objects=[],group=new this.THREE.Group();group.name=info.id;
  try{
   for(const pack of required){await this.acquire(pack);acquired.push(pack);}
   for(const record of instances){
    if(this.entities.has(record.id))throw Error(`Duplicate instance: ${record.id}`);
    const asset=selected(record),entry=this.packs.get(asset.pack),prototype=asset.node==='$scene'?entry.gltf.scene:entry.nodes.get(asset.node);
    if(!prototype)throw Error(`Missing prototype: ${asset.node}`);
    const object=prototype.clone(true);object.name=record.name;object.userData={...object.userData,city:{...record,chunkId:info.id}};
    const patch=this.patches.get(record.id);applyTransform(object,patch?.transform??record.transform);
    object.visible=record.role!=='collision'&&(patch?.visible??true);group.add(object);objects.push([record.id,object]);
   }
   for(const [id,object] of objects)this.entities.set(id,object);
   this.group.add(group);this.chunks.set(info.id,{group,packs:acquired,ids:objects.map(o=>o[0])});
  }catch(error){for(const pack of acquired)this.release(pack);throw error;}
 }
 unloadChunk(id){const c=this.chunks.get(id);if(!c)return;this.group.remove(c.group);for(const eid of c.ids)this.entities.delete(eid);for(const pack of c.packs)this.release(pack);this.chunks.delete(id);}
 setRegion(bounds,{retainMargin=128}={}){
  return this.enqueue(async()=>{
   if(this.closed||!this.world)throw Error('City is not open');
   if(!Array.isArray(bounds)||bounds.length!==2||bounds.some(p=>!Array.isArray(p)||p.length!==3||!p.every(Number.isFinite))||bounds[0].some((v,i)=>v>bounds[1][i])||!Number.isFinite(retainMargin)||retainMargin<0)throw Error('Invalid region');
   const retain=[bounds[0].map((v,i)=>v-(i===1?0:retainMargin)),bounds[1].map((v,i)=>v+(i===1?0:retainMargin))];
   const desired=this.world.chunks.filter(c=>c.alwaysLoaded||intersectsXZ(c.bounds,bounds)||this.pins.has(c.id)||(this.chunks.has(c.id)&&intersectsXZ(c.bounds,retain)));
   const added=[];
   try{for(const info of desired)if(!this.chunks.has(info.id)){await this.loadChunk(info);added.push(info.id);}}
   catch(error){for(const id of added)this.unloadChunk(id);throw error;}
   const keep=new Set(desired.map(c=>c.id));for(const id of [...this.chunks.keys()])if(!keep.has(id))this.unloadChunk(id);
   return this.stats();
  });
 }
 setPatch(id,patch){
  if(this.closed)throw Error('City is closed');
  if(!patch||Object.keys(patch).some(k=>!['transform','visible'].includes(k)))throw Error('Patch supports transform and visible');
  if(patch.transform)validTransform(patch.transform);if('visible' in patch&&typeof patch.visible!=='boolean')throw Error('Invalid visibility');
  const object=this.entities.get(id);if(!object)throw Error('Load the instance before editing it');
  if(object.userData.city.role==='collision')throw Error('Rebuild physics instead of editing aggregate colliders');
  const merged={...this.patches.get(id),...structuredClone(patch)};this.patches.set(id,merged);
  if(merged.transform)applyTransform(object,merged.transform);object.visible=merged.visible??true;
  this.pins.add(object.userData.city.chunkId);
 }
 pin(chunkId,value=true){if(!this.world.chunks.some(c=>c.id===chunkId))throw Error('Unknown chunk');if(value)this.pins.add(chunkId);else this.pins.delete(chunkId);}
 exportPatches(){return {format:'malaz-city-patches',version:1,cityId:this.world.cityId,layoutRevision:this.world.layoutRevision,instances:Object.fromEntries(this.patches)};}
 importPatches(data){
  if(data?.format!=='malaz-city-patches'||data.version!==1||data.cityId!==this.world.cityId)throw Error('Patch format mismatch');
  if(data.layoutRevision!==this.world.layoutRevision)throw Error('Patch layout revision mismatch; migrate edits to the new parcels explicitly');
  if(this.chunks.size)throw Error('Import patches before loading chunks');
  const pending=new Map();for(const [id,p] of Object.entries(data.instances)){
   if(!p||Object.keys(p).some(k=>!['transform','visible'].includes(k)))throw Error('Invalid patch');if(p.transform)validTransform(p.transform);if('visible' in p&&typeof p.visible!=='boolean')throw Error('Invalid visibility');pending.set(id,structuredClone(p));
  }this.patches=pending;
 }
 stats(){return {loadedChunks:this.chunks.size,loadedPacks:this.packs.size,loadedInstances:this.entities.size,loadedBytes:[...this.packs.keys()].reduce((sum,p)=>sum+this.catalog.packs[p].bytes,0)};}
 dispose(){return this.enqueue(()=>{for(const id of [...this.chunks.keys()])this.unloadChunk(id);this.pins.clear();this.group.removeFromParent();this.closed=true;});}
}
