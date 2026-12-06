// Optional real archive integration check: node tests/check-zip.mjs path/to/archive.zip
import {readFile} from 'node:fs/promises';
import {registerHooks} from 'node:module';
import assert from 'node:assert/strict';
import {openZip,describeModels} from '../dist/zip-reader.mjs';
const root=new URL('../dist/',import.meta.url);
registerHooks({resolve(id,context,next){
 if(id==='three')return {url:new URL('vendor/three.module.min.js',root).href,shortCircuit:true};
 if(id.startsWith('three/addons/'))return {url:new URL('vendor/'+id.slice(13),root).href,shortCircuit:true};
 return next(id,context);
}});
const THREE=await import('three');
// Node verifies geometry only. Actual image decoding/rendering is checked by
// MalazEditor.exe --check-zip, using the real WebView2 graphics runtime.
globalThis.self=globalThis;
globalThis.ProgressEvent??=class extends Event{constructor(type,values){super(type);Object.assign(this,values);}};
globalThis.createImageBitmap=async()=>({width:1,height:1,close(){}});
const {loadZipModel}=await import('../dist/zip-model.mjs');
const {cityObjects}=await import('../dist/scene.mjs');
const path=process.argv[2];if(!path)throw new Error('Provide the archive path.');
const zip=await openZip(new File([await readFile(path)],path.split(/[\\/]/).pop())),models=describeModels(zip);
const candidate=models.find(m=>m.whole);assert.ok(candidate,'Main city found');
const gltf=await loadZipModel(zip,candidate.name);
const originals=gltf.scene.children.map(o=>{o.updateMatrixWorld(true);return {matrix:o.matrixWorld.clone(),bounds:new THREE.Box3().setFromObject(o),name:o.name};});
const city=cityObjects(gltf);assert.equal(city.children.length,originals.length);
for(let i=0;i<originals.length;i++){
 const before=originals[i],object=city.children[i];object.updateMatrixWorld(true);
 object.children[0].matrixWorld.elements.forEach((v,j)=>assert.ok(Math.abs(v-before.matrix.elements[j])<1e-6,before.name));
 const bounds=new THREE.Box3().setFromObject(object);assert.ok(bounds.min.distanceTo(before.bounds.min)<1e-5,before.name);assert.ok(bounds.max.distanceTo(before.bounds.max)<1e-5,before.name);
}
let assets=0;for(const entry of models.filter(m=>m.asset)){const model=await loadZipModel(zip,entry.name);assert.ok(model.scene.children.length);assets++;}
console.log(JSON.stringify({archive:zip.name,files:zip.entries.length,models:models.length,mainModel:candidate.name,objects:city.children.length,assets,sourceTransformsPreserved:true},null,2));
