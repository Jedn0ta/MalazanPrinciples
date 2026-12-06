// Generate a reproducible ZIP with 1,000 separate textured props and a tiny city.
import {writeFile,mkdir} from 'node:fs/promises';
import {deflateSync} from 'node:zlib';
import {makeZip} from './zip-fixtures.mjs';
import {crc32} from '../dist/zip-reader.mjs';
function chunk(type,data){
 const head=Buffer.alloc(4);head.writeUInt32BE(data.length);
 const body=Buffer.concat([Buffer.from(type),data]),crc=Buffer.alloc(4);crc.writeUInt32BE(crc32(body));
 return Buffer.concat([head,body,crc]);
}
const ihdr=Buffer.alloc(13);ihdr.writeUInt32BE(1,0);ihdr.writeUInt32BE(1,4);ihdr[8]=8;ihdr[9]=6;
const png=Buffer.concat([Buffer.from([137,80,78,71,13,10,26,10]),chunk('IHDR',ihdr),chunk('IDAT',deflateSync(Buffer.from([0,80,160,100,255]))),chunk('IEND',Buffer.alloc(0))]);
const buffer=Buffer.from(new Float32Array([0,0,0,1,0,0,0,1,0,0,0,1,0,0,1,0,0,1,0,0,1,0,0,1]).buffer);
const json={asset:{version:'2.0'},scene:0,scenes:[{nodes:[0]}],nodes:[{name:'Textured fixture',mesh:0}],meshes:[{primitives:[{attributes:{POSITION:0,NORMAL:1,TEXCOORD_0:2},material:0}]}],materials:[{pbrMetallicRoughness:{baseColorTexture:{index:0},metallicFactor:0,roughnessFactor:1},doubleSided:true}],textures:[{source:0}],images:[{uri:'data:image/png;base64,'+png.toString('base64')}],buffers:[{byteLength:buffer.length}],bufferViews:[{buffer:0,byteOffset:0,byteLength:36},{buffer:0,byteOffset:36,byteLength:36},{buffer:0,byteOffset:72,byteLength:24}],accessors:[{bufferView:0,componentType:5126,count:3,type:'VEC3',min:[0,0,0],max:[1,1,0]},{bufferView:1,componentType:5126,count:3,type:'VEC3'},{bufferView:2,componentType:5126,count:3,type:'VEC2'}]};
const encoded=Buffer.from(JSON.stringify(json)),jsonBytes=Buffer.alloc(Math.ceil(encoded.length/4)*4,32);encoded.copy(jsonBytes);
const header=Buffer.alloc(20);header.writeUInt32LE(0x46546c67);header.writeUInt32LE(2,4);header.writeUInt32LE(28+jsonBytes.length+buffer.length,8);header.writeUInt32LE(jsonBytes.length,12);header.writeUInt32LE(0x4e4f534a,16);
const binHeader=Buffer.alloc(8);binHeader.writeUInt32LE(buffer.length);binHeader.writeUInt32LE(0x004e4942,4);
const glb=Buffer.concat([header,jsonBytes,binHeader,buffer]);
const items=[['city.glb',glb],...Array.from({length:1000},(_,i)=>['assets/bulk_prop_'+String(i).padStart(4,'0')+'.glb',glb])];
const zip=makeZip(items);await mkdir(new URL('../release/',import.meta.url),{recursive:true});
const path=new URL('../release/bulk-1000-test.zip',import.meta.url);await writeFile(path,new Uint8Array(await zip.arrayBuffer()));
console.log(`Created ${items.length} textured models, ${zip.size} ZIP bytes.`);
