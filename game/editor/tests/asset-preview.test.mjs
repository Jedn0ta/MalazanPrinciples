import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {registerHooks} from 'node:module';
const root=new URL('../dist/',import.meta.url);
registerHooks({resolve(id,context,next){
 if(id==='three')return {url:new URL('vendor/three.module.min.js',root).href,shortCircuit:true};
 if(id.startsWith('three/addons/'))return {url:new URL('vendor/'+id.slice('three/addons/'.length),root).href,shortCircuit:true};
 return next(id,context);
}});
const THREE=await import('three');
const {preparePreview,fitPreviewCamera}=await import('../dist/asset-preview.mjs');
const {GLTFLoader}=await import('three/addons/loaders/GLTFLoader.js');

test('all bundled props fit thumbnail and detail views without changing source transforms or materials',async()=>{
 let count=0;
 for(const name of ['waterfront','vegetation']){
  const b=await readFile(new URL('models/'+name+'.glb',root));
  const gltf=await new GLTFLoader().parseAsync(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),'');
  for(const template of gltf.scene.children){
   const before=JSON.stringify(template.toJSON());
   const {root:preview,bounds}=preparePreview(template);
   assert.ok(Math.abs(bounds.min.y)<1e-6,template.name);
   const size=bounds.getSize(new THREE.Vector3());assert.ok(Math.abs(Math.max(size.x,size.y,size.z)-2)<1e-6);
   for(const aspect of [4/3,1,2.4])for(const view of ['iso','front','side','top']){
    const camera=new THREE.OrthographicCamera();fitPreviewCamera(camera,bounds,aspect,view);
    for(const x of [bounds.min.x,bounds.max.x])for(const y of [bounds.min.y,bounds.max.y])for(const z of [bounds.min.z,bounds.max.z]){
     const p=new THREE.Vector3(x,y,z).project(camera);
     assert.ok(Math.abs(p.x)<.9&&Math.abs(p.y)<.9&&Math.abs(p.z)<1,`${template.name} ${aspect} ${view}: clipped corner`);
    }
   }
   preview.rotation.y=1.2;preview.scale.setScalar(5);
   assert.equal(JSON.stringify(template.toJSON()),before,template.name+' mutated source');count++;
  }
 }
 assert.equal(count,41);
});

test('preview handles transformed, thin and very tall imported models',()=>{
 for(const dims of [[1,100,.1],[100,.01,2],[.001,.001,.001]]){
  const mesh=new THREE.Mesh(new THREE.BoxGeometry(...dims),new THREE.MeshStandardMaterial());
  mesh.position.set(1234,-30,-540);mesh.rotation.set(.3,.9,.1);mesh.scale.set(2,.5,3);
  const original=mesh.matrix.clone();const preview=preparePreview(mesh);
  assert.ok(preview.size.toArray().every(n=>Number.isFinite(n)&&n>0));
  assert.ok(Math.abs(preview.bounds.min.y)<1e-6);
  assert.deepEqual(mesh.matrix.elements,original.elements);
  mesh.geometry.dispose();mesh.material.dispose();
 }
});
