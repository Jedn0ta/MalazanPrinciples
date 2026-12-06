// ZIP32 directory reader. Only selected files are inflated, in bounded streams.
// Store and Deflate follow PKWARE APPNOTE 6.3.10; archive data never reaches disk.
const MiB=1024*1024;
export const ZIP_LIMITS=Object.freeze({archive:512*MiB,entry:250*MiB,total:1024*MiB,selection:500*MiB,entries:10000});
const table=Uint32Array.from({length:256},(_,n)=>{for(let k=0;k<8;k++)n=n&1?0xedb88320^(n>>>1):n>>>1;return n>>>0;});
export function crc32(bytes){let crc=0xffffffff;for(const byte of bytes)crc=table[(crc^byte)&255]^(crc>>>8);return (crc^0xffffffff)>>>0;}
const utf8=new TextDecoder('utf-8',{fatal:true});
function safePath(value,relative=false){
 const name=value.replaceAll('\\','/');
 if(!name||name.startsWith('/')||/[:\x00-\x1f]/.test(name))throw new Error('ZIP obsahuje neplatnou cestu k souboru.');
 const parts=[];
 for(const part of name.split('/')){
  if(!part||part==='.')continue;
  if(part==='..'){if(!relative||!parts.length)throw new Error('Cesta v ZIPu míří mimo archiv.');parts.pop();}else parts.push(part);
 }
 return parts.join('/');
}
export function resolveZipPath(modelPath,uri){
 let decoded;try{decoded=decodeURIComponent(uri);}catch{throw new Error('Neplatný odkaz v modelu: '+uri);}
 if(/^(?:[a-z][a-z\d+.-]*:|[\\/])/i.test(decoded))throw new Error('Model odkazuje mimo ZIP: '+uri);
 return safePath(modelPath.slice(0,modelPath.lastIndexOf('/')+1)+decoded,true);
}
export async function openZip(file){
 if(file.size>ZIP_LIMITS.archive)throw new Error('ZIP přesahuje 512 MB.');
 if(file.size<22)throw new Error('Soubor není platný ZIP.');
 const tailOffset=Math.max(0,file.size-65557),tail=new DataView(await file.slice(tailOffset).arrayBuffer());
 let end=-1;
 for(let i=tail.byteLength-22;i>=0;i--)if(tail.getUint32(i,true)===0x06054b50&&i+22+tail.getUint16(i+20,true)===tail.byteLength){end=i;break;}
 if(end<0)throw new Error('ZIP je neúplný nebo poškozený.');
 const count=tail.getUint16(end+10,true),length=tail.getUint32(end+12,true),offset=tail.getUint32(end+16,true);
 if(count===65535||length===0xffffffff||offset===0xffffffff)throw new Error('ZIP64 není podporován. Použij běžný ZIP menší než 512 MB.');
 if(tail.getUint16(end+4,true)||tail.getUint16(end+6,true)||tail.getUint16(end+8,true)!==count)throw new Error('Vícedílný ZIP není podporován.');
 if(count>ZIP_LIMITS.entries||length>8*MiB||offset+length>tailOffset+end)throw new Error('Neplatný nebo příliš velký seznam souborů ZIP.');
 const directory=new Uint8Array(await file.slice(offset,offset+length).arrayBuffer()),view=new DataView(directory.buffer);
 const entries=[],byName=new Map();let cursor=0,total=0;
 for(let i=0;i<count;i++){
  if(cursor+46>length||view.getUint32(cursor,true)!==0x02014b50)throw new Error('Poškozený seznam souborů ZIP.');
  const flags=view.getUint16(cursor+8,true),method=view.getUint16(cursor+10,true),crc=view.getUint32(cursor+16,true);
  const compressed=view.getUint32(cursor+20,true),size=view.getUint32(cursor+24,true);
  const nameLength=view.getUint16(cursor+28,true),extraLength=view.getUint16(cursor+30,true),commentLength=view.getUint16(cursor+32,true);
  const local=view.getUint32(cursor+42,true),next=cursor+46+nameLength+extraLength+commentLength;
  if(next>length||!nameLength||local+30>offset||view.getUint16(cursor+34,true))throw new Error('Poškozená položka ZIP.');
  if(size===0xffffffff||compressed===0xffffffff||local===0xffffffff)throw new Error('ZIP64 není podporován.');
  let original;try{original=utf8.decode(directory.subarray(cursor+46,cursor+46+nameLength));}catch{throw new Error('Názvy v ZIPu musí používat UTF-8. Zabal model znovu do ZIP.');}
  const name=safePath(original);cursor=next;
  if(original.endsWith('/'))continue;
  if(size>ZIP_LIMITS.entry||(total+=size)>ZIP_LIMITS.total)throw new Error('Rozbalený ZIP překračuje limit: 250 MB na soubor, 1 GB celkem.');
  if(byName.has(name))throw new Error('ZIP obsahuje opakovanou cestu: '+name);
  const entry=Object.freeze({name,size,compressed,method,flags,crc,local});entries.push(entry);byName.set(name,entry);
 }
 if(cursor!==length)throw new Error('Nepodporovaný konec seznamu souborů ZIP.');
 async function read(name,{signal}={}){
  signal?.throwIfAborted();
  const entry=byName.get(name);if(!entry)throw new Error('V ZIPu chybí soubor: '+name);
  if(entry.flags&0x41)throw new Error('ZIP chráněný heslem není podporován.');
  if(![0,8].includes(entry.method))throw new Error('ZIP musí používat běžnou kompresi Deflate nebo Store.');
  const local=new DataView(await file.slice(entry.local,entry.local+30).arrayBuffer());
  if(local.getUint32(0,true)!==0x04034b50||local.getUint16(6,true)!==entry.flags||local.getUint16(8,true)!==entry.method)throw new Error('Poškozená hlavička souboru: '+name);
  const nameLength=local.getUint16(26,true),extraLength=local.getUint16(28,true),start=entry.local+30+nameLength+extraLength;
  if(start+entry.compressed>offset)throw new Error('Soubor přesahuje hranice ZIPu: '+name);
  const localName=utf8.decode(await file.slice(entry.local+30,entry.local+30+nameLength).arrayBuffer());
  if(safePath(localName)!==name)throw new Error('Neshodné názvy souboru v ZIPu.');
  let stream=file.slice(start,start+entry.compressed).stream();
  if(entry.method===8){
   let decompressor;try{decompressor=new DecompressionStream('deflate-raw');}catch{throw new Error('Import ZIP vyžaduje aktuální WebView2 nebo prohlížeč.');}
   stream=stream.pipeThrough(decompressor);
  }
  const output=new Uint8Array(entry.size),reader=stream.getReader();let position=0;
  const cancel=()=>{reader.cancel(signal.reason).catch(()=>{});};
  signal?.addEventListener('abort',cancel,{once:true});
  try{
   signal?.throwIfAborted();
   for(;;){const {value,done}=await reader.read();signal?.throwIfAborted();if(done)break;if(position+value.length>output.length)throw new Error('Rozbalený soubor je větší než uvádí ZIP: '+name);output.set(value,position);position+=value.length;}
  }catch(error){await reader.cancel().catch(()=>{});throw error;}finally{signal?.removeEventListener('abort',cancel);reader.releaseLock();}
  if(position!==entry.size||crc32(output)!==entry.crc)throw new Error('Kontrola ZIP selhala; soubor je poškozený: '+name);
  return output;
 }
 return {name:file.name||'Archiv.zip',entries,byName,read};
}

export function describeModels(archive){
 return archive.entries.filter(e=>/\.(glb|gltf)$/i.test(e.name)&&!/(^|\/)__MACOSX\//.test(e.name)).map(entry=>{
  const name=entry.name,base=name.split('/').pop();
  const auxiliary=/collision|collider|navmesh/i.test(name),streaming=/(?:^|\/)city-streaming\//i.test(name);
  const whole=!auxiliary&&!streaming&&/(?:^|\/)[^/]*(?:city|město|mesto|scene|world)[^/]*\.(?:glb|gltf)$/i.test(name);
  const asset=!auxiliary&&!streaming&&!whole;
  return {...entry,label:base.replace(/\.(glb|gltf)$/i,''),auxiliary,streaming,whole,asset,
   hint:auxiliary?'Kolizní / pomocný model':streaming?'Část postupně načítaného města':whole?'Celé město / scéna':'Samostatný asset'};
 }).sort((a,b)=>Number(b.whole)-Number(a.whole)||Number(b.asset)-Number(a.asset)||a.name.localeCompare(b.name));
}
