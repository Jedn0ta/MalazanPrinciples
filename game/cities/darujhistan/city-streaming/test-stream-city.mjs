import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {StreamedCity} from './stream-city.mjs';
const root=new URL('./',import.meta.url),reads=new Map(),gltfLoader=new GLTFLoader();
// Node verifies embedded image payloads and glTF material wiring, not raster output.
// Blender renders exercise the real image decoder/materials separately.
globalThis.self=globalThis;
globalThis.createImageBitmap=async blob=>{assert(blob.size>0);return {width:128,height:128,close(){}};};
const fetchJSON=async url=>JSON.parse(await fs.readFile(new URL(url),'utf8'));
const loadGLB=async url=>{
 reads.set(url,(reads.get(url)??0)+1);const b=await fs.readFile(new URL(url));
 return gltfLoader.parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),'');
};
const city=await new StreamedCity({THREE,loadGLB,fetchJSON,includeCollision:true}).open(new URL('world.json',root));
const world=city.world;
const f=world.defaultFocus,region=[[f[0]-60,-100,f[2]-60],[f[0]+60,200,f[2]+60]];
const initial=await city.setRegion(region,{retainMargin:0});
assert(initial.loadedChunks<world.chunks.length/2,'Initial load must not load the whole city');
assert(initial.loadedBytes<Object.values(city.catalog.packs).reduce((s,p)=>s+p.bytes,0));
const houses=[...city.entities.values()].filter(o=>o.userData.city.kind==='building'&&o.userData.city.role==='visual');
assert(houses.length>2);
const byAsset=new Map();let pair;
for(const h of houses){const a=h.userData.city.asset;if(byAsset.has(a)){pair=[byAsset.get(a),h];break;}byAsset.set(a,h);}
assert(pair,'At least two loaded buildings must share a model');
const meshes=o=>{const out=[];o.traverse(n=>{if(n.isMesh)out.push(n);});return out;};
assert.equal(meshes(pair[0])[0].geometry,meshes(pair[1])[0].geometry);
assert.equal(meshes(pair[0])[0].material,meshes(pair[1])[0].material);
for(const o of city.entities.values()){
 o.updateWorldMatrix(true,true);const box=new THREE.Box3().setFromObject(o),expected=o.userData.city.bounds;
 const local=city.catalog.assets[o.userData.city.asset].bounds;
 const enclosing=new THREE.Box3(new THREE.Vector3(...local[0]),new THREE.Vector3(...local[1])).applyMatrix4(o.matrixWorld);
 for(let i=0;i<3;i++){
  assert(Math.abs(enclosing.min.getComponent(i)-expected[0][i])<.015,o.name+' transform min');assert(Math.abs(enclosing.max.getComponent(i)-expected[1][i])<.015,o.name+' transform max');
  assert(box.min.getComponent(i)>=expected[0][i]-.015,o.name+' containment min');assert(box.max.getComponent(i)<=expected[1][i]+.015,o.name+' containment max');
 }
 if(o.userData.city.role==='collision')assert.equal(o.visible,false);
}
const edited=pair[0],id=edited.userData.city.id,chunk=edited.userData.city.chunkId;
const watchedTexture=meshes(edited)[0].material.map;
assert(watchedTexture,'Authored medina material has an embedded texture');
let textureDisposed=false;watchedTexture.addEventListener('dispose',()=>{textureDisposed=true;});
const transform=structuredClone(edited.userData.city.transform);transform.translation=[...transform.translation];transform.translation[0]+=3;
city.setPatch(id,{transform,visible:false});const saved=city.exportPatches();city.pin(chunk,false);
await city.setRegion([[20000,-100,20000],[20100,200,20100]],{retainMargin:0});
assert.equal(city.chunks.size,1);assert(!city.entities.has(id));
assert.equal(city.packs.size,1,'Only the water model should remain');
assert(textureDisposed,'Unloaded model textures must be released');
await city.setRegion(region,{retainMargin:0});assert.equal(city.entities.get(id).position.x,transform.translation[0]);assert.equal(city.entities.get(id).visible,false);
assert.deepEqual(city.exportPatches(),saved);
// Every pack must be importable by the actual editor loader, including unloaded areas.
let meshesParsed=0;
for(const uri of Object.keys(city.catalog.packs)){
 const gltf=await loadGLB(new URL(uri,root));assert(gltf.scene.children.length>0);gltf.scene.traverse(n=>{if(n.isMesh)meshesParsed++;});
}
await city.dispose();assert.equal(city.entities.size,0);assert.equal(city.packs.size,0);assert.equal(city.chunks.size,0);
// A failed region load must not retain partially acquired packs or chunks.
let calls=0;
const broken=await new StreamedCity({THREE,fetchJSON,loadGLB:async url=>{if(++calls===3)throw Error('injected failure');return loadGLB(url);}}).open(new URL('world.json',root));
await assert.rejects(broken.setRegion(region),/injected failure/);assert.equal(broken.packs.size,0);assert.equal(broken.entities.size,0);assert.equal(broken.chunks.size,0);await broken.dispose();
// Queued camera requests finish in order; an unloaded edit imports and reapplies.
const restored=await new StreamedCity({THREE,fetchJSON,loadGLB}).open(new URL('world.json',root));
assert.throws(()=>restored.importPatches({...saved,layoutRevision:'previous-parcel-layout'}),/layout revision mismatch/);
restored.importPatches(saved);
await Promise.all([restored.setRegion(region),restored.setRegion([[20000,0,20000],[20100,200,20100]],{retainMargin:0})]);assert.equal(restored.chunks.size,1);
await restored.setRegion(region);assert.equal(restored.entities.get(id).position.x,transform.translation[0]);await restored.dispose();
const report={status:'PASS',initialRegion:region,initialLoad:initial,totalChunks:world.chunks.length,packsParsed:Object.keys(city.catalog.packs).length,meshesParsed,checks:['Actual Three.js GLTFLoader import of every pack','Shared geometry and materials across building instances','World bounds match exported transforms','Region unload and cache disposal','Persistent editor transform/visibility patches','Failed load rollback','Serialized overlapping camera requests']};
// Derived low-rise assets must also work in the authored close-up mode.
const authored=await new StreamedCity({THREE,fetchJSON,loadGLB,modelQuality:'authored'}).open(new URL('world.json',root));
await authored.setRegion(region,{retainMargin:0});let authoredHouses=0;
for(const o of authored.entities.values()){
 const a=authored.catalog.assets[o.userData.city.asset];const lod=a.lods?.find(l=>l.level===0);
 if(!lod)continue;
 assert(authored.packs.has(lod.pack),'Missing authored prototype '+lod.pack);
 assert(meshes(o).length>0,'Empty close-up building');
 assert.equal(o.userData.city.metadata.floors,o.userData.city.sourceExtras.floors);
 authoredHouses++;
}
assert(authoredHouses>0);await authored.dispose();
report.authoredHouses=authoredHouses;report.checks.push('Authored close-up mode resolves lower-storey variants and preserves instance metadata');
await fs.writeFile(new URL('runtime-test-report.json',root),JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify(report,null,2));
