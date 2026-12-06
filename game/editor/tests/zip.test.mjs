import test from 'node:test';
import assert from 'node:assert/strict';
import {makeZip} from './zip-fixtures.mjs';
import {registerHooks} from 'node:module';
import {openZip,describeModels,crc32,resolveZipPath,ZIP_LIMITS} from '../dist/zip-reader.mjs';
const root=new URL('../dist/',import.meta.url);
registerHooks({resolve(id,context,next){
 if(id==='three')return {url:new URL('vendor/three.module.min.js',root).href,shortCircuit:true};
 if(id.startsWith('three/addons/'))return {url:new URL('vendor/'+id.slice(13),root).href,shortCircuit:true};
 return next(id,context);
}});
const {prepareZipModel,loadZipModel}=await import('../dist/zip-model.mjs');
globalThis.ProgressEvent??=class extends Event{constructor(type,values){super(type);Object.assign(this,values);}};


test('stored and deflated ZIPs, data descriptors and UTF-8 paths preserve exact bytes',async()=>{
 assert.equal(crc32(Buffer.from('123456789')),0xcbf43926);
 const data=Buffer.from(Array.from({length:100000},(_,i)=>i%256));
 for(const method of [0,8])for(const descriptor of [false,true]){
  const archive=await openZip(makeZip([['město/dům.glb',data]],{method,descriptor}));
  assert.deepEqual(Buffer.from(await archive.read('město/dům.glb')),data);
 }
});
test('corrupt, oversized, encrypted and ambiguous ZIPs fail without an unchecked extraction',async()=>{
 await assert.rejects(openZip(makeZip([['a.glb','x']],{declaredSize:ZIP_LIMITS.entry+1})),/limit/);
 for(const options of [{badCRC:true},{declaredSize:1},{encrypted:true}]){
  const archive=await openZip(makeZip([['a.glb','longer contents']],options));await assert.rejects(archive.read('a.glb'));
 }
 await assert.rejects(openZip(makeZip([['../escape.glb','x']])),/mimo archiv/);
 await assert.rejects(openZip(makeZip([['a.glb','x'],['./a.glb','y']])),/opakovanou/);
 const good=makeZip([['a.glb','x']]);await assert.rejects(openZip(good.slice(0,good.size-3)));
});
test('main city and standalone assets are distinguished from collision and streaming parts',async()=>{
 const names=['game/city-complete/darujhistan-city.glb','game/city-complete/darujhistan-collision.glb','game/assets/medina/models/house.glb','game/city-streaming/geometry/cell_0.glb','game/city.blend'];
 const models=describeModels(await openZip(makeZip(names.map(name=>[name,'x']))));
 assert.equal(models.length,4);assert.equal(models.filter(m=>m.whole).length,1);assert.equal(models[0].name,names[0]);assert.deepEqual(models.filter(m=>m.asset).map(m=>m.name),[names[2]]);
});
test('glTF resources resolve relative to the model, with percent encoding and no network fallback',async()=>{
 const json={asset:{version:'2.0'},buffers:[{uri:'../data/mesh.bin',byteLength:4}],images:[{uri:'textures/wall%20stone.png'}]};
 const zip=await openZip(makeZip([['pack/models/model.gltf',JSON.stringify(json)],['pack/data/mesh.bin',Buffer.from([1,2,3,4])],['pack/models/textures/wall stone.png','image-data']]));
 const prepared=await prepareZipModel(zip,'pack/models/model.gltf');
 assert.deepEqual([...prepared.resources.get('../data/mesh.bin').bytes],[1,2,3,4]);assert.equal(prepared.resources.get('textures/wall%20stone.png').path,'pack/models/textures/wall stone.png');
 for(const uri of ['https://example.com/remote.bin','/outside.bin','../../../../outside.bin']){
  assert.throws(()=>resolveZipPath('pack/model.gltf',uri));
 }
 const broken=await openZip(makeZip([['model.gltf',JSON.stringify(json)]]));await assert.rejects(prepareZipModel(broken,'model.gltf'));
});
test('glTF with an external buffer imports from ZIP with original vertex data',async()=>{
 const vertices=new Float32Array([0,0,0,1,0,0,0,1,0]);
 const doc={asset:{version:'2.0'},scene:0,scenes:[{nodes:[0]}],nodes:[{name:'Triangle',mesh:0}],meshes:[{primitives:[{attributes:{POSITION:0}}]}],buffers:[{uri:'triangle.bin',byteLength:36}],bufferViews:[{buffer:0,byteLength:36}],accessors:[{bufferView:0,componentType:5126,count:3,type:'VEC3',min:[0,0,0],max:[1,1,0]}]};
 const zip=await openZip(makeZip([['model/triangle.gltf',JSON.stringify(doc)],['model/triangle.bin',Buffer.from(vertices.buffer)]]));
 const gltf=await loadZipModel(zip,'model/triangle.gltf');
 assert.deepEqual([...gltf.scene.children[0].geometry.attributes.position.array],[...vertices]);
});

test('ZIP extraction respects cancellation',async()=>{
 const archive=await openZip(makeZip([['prop.glb',Buffer.alloc(5000000,42)]]));
 const controller=new AbortController();const promise=archive.read('prop.glb',{signal:controller.signal});controller.abort();
 await assert.rejects(promise,{name:'AbortError'});
});
