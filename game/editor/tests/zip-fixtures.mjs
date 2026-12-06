import {deflateRawSync} from 'node:zlib';
import {crc32} from '../dist/zip-reader.mjs';
export function makeZip(items,options={}){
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
