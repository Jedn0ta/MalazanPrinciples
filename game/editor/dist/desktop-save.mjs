// Bounded, acknowledged transfer to the native application's file writer.
// The host chooses the path using SaveFileDialog; the webpage never supplies paths.
export function createDesktopFileSaver(host){
 let active=null;
 host.addEventListener('message',event=>{
  const message=event.data;if(!active||message?.id!==active.id||!active.wait)return;
  const wait=active.wait;active.wait=null;
  if(message.type==='file-error')wait.reject(new Error(message.message||'Uložení souboru selhalo.'));
  else wait.resolve(message);
 });
 function exchange(message){return new Promise((resolve,reject)=>{active.wait={resolve,reject};host.postMessage({...message,id:active.id});});}
 return async function save(blob,name){
  if(active)throw new Error('Nejdřív dokonči předchozí ukládání.');
  active={id:crypto.randomUUID(),wait:null};
  try{
   const begin=await exchange({type:'file-begin',name,size:blob.size});
   if(begin.type==='file-cancelled')return false;
   if(begin.type!=='file-ready')throw new Error('Aplikace nepotvrdila cíl uložení.');
   const chunkSize=256*1024;
   for(let offset=0;offset<blob.size;offset+=chunkSize){
    const bytes=new Uint8Array(await blob.slice(offset,offset+chunkSize).arrayBuffer());
    let binary='';for(let i=0;i<bytes.length;i+=16384)binary+=String.fromCharCode(...bytes.subarray(i,i+16384));
    const ack=await exchange({type:'file-chunk',offset,data:btoa(binary)});
    if(ack.type!=='file-ack'||ack.received!==offset+bytes.length)throw new Error('Aplikace nepotvrdila úplný přenos dat.');
   }
   const done=await exchange({type:'file-finish'});
   if(done.type!=='file-complete'||done.bytes!==blob.size)throw new Error('Soubor nebyl uložen celý.');
   return true;
  }catch(error){host.postMessage({type:'file-abort',id:active.id});throw error;}
  finally{active=null;}
 };
}
