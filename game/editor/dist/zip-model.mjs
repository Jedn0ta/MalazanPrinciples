import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {checkGLTF} from './scene.mjs';
import {resolveZipPath,ZIP_LIMITS} from './zip-reader.mjs';

function modelJSON(bytes,name){
 if(/\.gltf$/i.test(name))return JSON.parse(new TextDecoder().decode(bytes));
 const view=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength);
 if(bytes.length<20||view.getUint32(0,true)!==0x46546c67||view.getUint32(4,true)!==2||view.getUint32(8,true)!==bytes.length||view.getUint32(16,true)!==0x4e4f534a)throw new Error('Neplatný GLB: '+name);
 const length=view.getUint32(12,true);if(20+length>bytes.length)throw new Error('Poškozený GLB: '+name);
 return JSON.parse(new TextDecoder().decode(bytes.subarray(20,20+length)));
}
export async function prepareZipModel(archive,name,{signal}={}){
 const bytes=await archive.read(name,{signal}),json=modelJSON(bytes,name);
 const resources=new Map();let total=bytes.length;
 for(const resource of [...(json.buffers||[]),...(json.images||[])]){
  const uri=resource.uri;if(!uri)continue;if(typeof uri!=='string')throw new Error('Neplatný odkaz v modelu.');
  if(uri.startsWith('data:'))continue;
  const path=resolveZipPath(name,uri),entry=archive.byName.get(path);
  if(!entry)throw new Error('Model potřebuje soubor, který v ZIPu chybí: '+path);
  if((total+=entry.size)>ZIP_LIMITS.selection)throw new Error('Model s texturami přesahuje 500 MB.');
  if(!resources.has(uri))resources.set(uri,{path,bytes:await archive.read(path,{signal})});
 }
 return {bytes,json,resources};
}
export async function loadZipModel(archive,name,{signal}={}){
 const prepared=await prepareZipModel(archive,name,{signal}),urls=new Map();
 signal?.throwIfAborted();
 const manager=new THREE.LoadingManager();
 try{
  for(const [uri,resource] of prepared.resources){
   const ext=resource.path.split('.').pop().toLowerCase();
   const type={png:'image/png',jpg:'image/jpeg',jpeg:'image/jpeg',webp:'image/webp',avif:'image/avif'}[ext]||'application/octet-stream';
   urls.set(uri,URL.createObjectURL(new Blob([resource.bytes],{type})));
  }
  manager.setURLModifier(uri=>{
   if(urls.has(uri))return urls.get(uri);
   if(uri.startsWith('blob:')||uri.startsWith('data:'))return uri;
   throw new Error('Soubor nelze načíst z ZIPu: '+uri);
  });
  const data=/\.gltf$/i.test(name)?JSON.stringify(prepared.json):prepared.bytes.buffer;
  const gltf=await new GLTFLoader(manager).parseAsync(data,'');checkGLTF(gltf);return gltf;
 }finally{for(const url of urls.values())URL.revokeObjectURL(url);}
}
