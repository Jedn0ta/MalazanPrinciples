import test from 'node:test';
import assert from 'node:assert/strict';
import {deflateRawSync} from 'node:zlib';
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

function makeZip(items,options={}){
 const locals=[],central=[];let offset=0;
 for(const [name,value] of items){
  const raw=Buffer.from(value),path=Buffer.from(name),method=options.method??8;
  const packed=method===8?deflateRawSync(raw):raw,flags=0x800|(options.descriptor?8:0)|(options.encrypted?1:0);
  const local=Buffer.alloc(30);local.writeUInt32LE(0x04034b50);local.writeUInt16LE(20,4);local.writeUInt16LE(flags,6);local.writeUInt16LE(method,8);local.writeUInt16LE(path.length,26);
  if(!options.descriptor){local.writeUInt32LE(crc32(raw),14);local.writeUInt32LE(packed.length,18);local.writeUInt32LE(raw.length,22);}
  const header=Buffer.alloc(46);header.writeUInt32LE(0x02014b50);header.writeUInt16LE(20,4);header.writeUInt16LE(20,6);header.writeUInt16LE(flags,8);header.writeUInt16LE(method,10);
  header.writeUInt32LE(options.badCRC?0:crc32(raw),16);header.writeUInt32LE(packed.length,20);header.writeUInt32LE(options.declaredSize??raw.length,24);header.writeUInt16LE(path.length,28);header.writeUInt32LE(offset,42);
  const descriptor=Buffer.alloc(options.descriptor?16:0);if(options.descriptor){descriptor.writeUInt32LE(0x08074b50);descriptor.writeUInt32LE(crc32(raw),4);descriptor.writeUInt32LE(packed.length,8);descriptor.writeUInt32LE(raw.length,12);}
  locals.push(local,path,packed,descriptor);central.push(header,path);offset+=local.length+path.length+packed.length+descriptor.length;
 }
 const dir=Buffer.concat(central),end=Buffer.alloc(22);end.writeUInt32LE(0x06054b50);end.writeUInt16LE(items.length,8);end.writeUInt16LE(items.length,10);end.writeUInt32LE(dir.length,12);end.writeUInt32LE(offset,16);
 return new File([...locals,dir,end],'test.zip');
}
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
