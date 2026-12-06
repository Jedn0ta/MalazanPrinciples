import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {registerHooks} from 'node:module';
import {gzipSync,gunzipSync} from 'node:zlib';
import {History,FORMAT,VERSION,validateDocument,transformState,applyTransform,numberValue} from '../dist/core.mjs';
const threeURL=new URL('../dist/vendor/three.module.min.js',import.meta.url).href;
registerHooks({resolve(specifier,context,next){return specifier==='three'?{url:threeURL,shortCircuit:true}:next(specifier,context);}});
const THREE=await import(threeURL);
const {GLTFLoader}=await import('../dist/vendor/loaders/GLTFLoader.js');
const {GLTFExporter}=await import('../dist/vendor/exporters/GLTFExporter.js');
const {cityObjects,checkGLTF}=await import('../dist/scene.mjs');
globalThis.FileReader=class{
 readAsArrayBuffer(blob){blob.arrayBuffer().then(value=>{this.result=value;this.onloadend?.();});}
 readAsDataURL(blob){blob.arrayBuffer().then(value=>{this.result='data:'+blob.type+';base64,'+Buffer.from(value).toString('base64');this.onloadend?.();});}
};
async function loadModel(name){const b=await readFile(new URL('../dist/models/'+name+'.glb',import.meta.url));return new GLTFLoader().parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),'');}
const city=await loadModel('darujhistan');
const originals=city.scene.children.map(o=>{o.updateMatrixWorld(true);return {name:o.name,matrix:o.matrixWorld.clone(),metadata:JSON.stringify(o.userData),bounds:new THREE.Box3().setFromObject(o)};});
const world=cityObjects(city);world.name='World';
test('all 6355 source objects keep world transforms, bounds and source metadata when editing pivots are created',()=>{
 assert.equal(world.children.length,6355);
 world.updateMatrixWorld(true);
 for(let i=0;i<originals.length;i++){
  const source=originals[i],object=world.children[i].children[0];
  assert.equal(object.name,source.name);assert.equal(JSON.stringify(object.userData),source.metadata);
  object.matrixWorld.elements.forEach((v,j)=>assert.ok(Math.abs(v-source.matrix.elements[j])<1e-8,source.name));
  const box=new THREE.Box3().setFromObject(world.children[i]);assert.ok(box.min.distanceTo(source.bounds.min)<1e-7);assert.ok(box.max.distanceTo(source.bounds.max)<1e-7);
 }
});
test('free three-axis rotation, nonuniform scaling and exact undo/redo survive a project round-trip with hidden objects and custom library',async()=>{
 const root=new THREE.Group(),library=new THREE.Group();library.name='AssetLibrary';library.visible=false;root.add(world,library);
 const object=world.children.find(o=>o.name.startsWith('DEN'));
 const before=transformState(object);object.position.add(new THREE.Vector3(12.345,5.25,-8.5));object.rotation.set(.21,.832,-.177);object.scale.set(1.2,.7,1.8);object.visible=false;object.userData.editor.visible=false;
 const after=transformState(object);const h=new History();h.record({undo:()=>applyTransform(object,before),redo:()=>applyTransform(object,after)});h.undo();assert.deepEqual(transformState(object),before);h.redo();assert.deepEqual(transformState(object),after);
 const asset=object.clone(true);asset.position.set(0,0,0);asset.name='Custom building';asset.userData.asset={name:'Custom building',category:'Vlastní'};library.add(asset);
 const doc={format:FORMAT,version:VERSION,scene:root.toJSON()};const bytes=gzipSync(JSON.stringify(doc));const restored=validateDocument(JSON.parse(gunzipSync(bytes).toString()));
 const parsed=await new THREE.ObjectLoader().parseAsync(restored.scene);const result=parsed.getObjectByProperty('uuid',object.uuid);assert.ok(result);const actual=transformState(result);for(const key of Object.keys(after))after[key].forEach((v,i)=>assert.ok(Math.abs(v-actual[key][i])<1e-9));assert.equal(result.visible,false);assert.equal(result.userData.editor.visible,false);assert.equal(parsed.getObjectByName('AssetLibrary').children[0].name,'Custom building');assert.equal(parsed.getObjectByName('World').children.length,6355);
 const firstGeometry=o=>{let g;o.traverse(c=>{if(c.geometry&&!g)g=c.geometry;});return g;};
 assert.ok(firstGeometry(result));assert.equal(firstGeometry(result),firstGeometry(parsed.getObjectByName('AssetLibrary').children[0]),'shared geometries remain shared');
 applyTransform(object,before);object.visible=true;object.userData.editor.visible=true;
 console.log('Round-trip gzip bytes:',bytes.length);
});
test('visible GLB export reimports with source model geometry and arbitrary transforms',async()=>{
 const object=world.children.find(o=>o.name.startsWith('DEN')).clone(true);object.position.set(22,9,-45);object.rotation.set(.3,.7,.2);object.scale.set(1.4,.8,1.2);object.updateMatrixWorld(true);const before=new THREE.Box3().setFromObject(object);
 const scene=new THREE.Scene();scene.add(object);const hidden=object.clone(true);hidden.visible=false;scene.add(hidden);
 const bytes=await new GLTFExporter().parseAsync(scene,{binary:true,onlyVisible:true,trs:true});const result=await new GLTFLoader().parseAsync(bytes,'');assert.equal(result.scene.children.length,1);const after=new THREE.Box3().setFromObject(result.scene);assert.ok(before.min.distanceTo(after.min)<.001);assert.ok(before.max.distanceTo(after.max)<.001);
});
test('all 41 waterfront and vegetation library assets load as static geometry',async()=>{
 let count=0;for(const name of ['waterfront','vegetation']){const gltf=await loadModel(name);checkGLTF(gltf);count+=gltf.scene.children.length;for(const o of gltf.scene.children)assert.ok(!new THREE.Box3().setFromObject(o).isEmpty());}assert.equal(count,41);
});
test('new history branch invalidates redo, and deletion can be undone',()=>{let state=0;const h=new History();h.execute({redo:()=>state=1,undo:()=>state=0});h.undo();assert.equal(state,0);h.execute({redo:()=>state=2,undo:()=>state=0});h.redo();assert.equal(state,2);const object=world.children[50];const n=world.children.length;h.execute({redo:()=>world.remove(object),undo:()=>world.add(object)});assert.equal(world.children.length,n-1);h.undo();assert.equal(world.children.length,n);});
test('invalid project and unsafe numeric transforms fail before replacing data',()=>{assert.throws(()=>validateDocument({format:'other'}));assert.throws(()=>numberValue('NaN','position'));assert.throws(()=>numberValue('0','scale'));assert.throws(()=>numberValue('-2','scale'));assert.equal(numberValue('37.15','rotation'),37.15);assert.equal(numberValue('-900','position'),-900);});
