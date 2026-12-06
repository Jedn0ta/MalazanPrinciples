// Stage first, commit once. A failed or cancelled batch never reaches the library.
export async function stageImports(items,{load,prepare=()=>{},dispose=()=>{},signal,onProgress=()=>{},yieldToUI=()=>new Promise(resolve=>setTimeout(resolve,0))}){
 const staged=[];let current;
 const release=value=>{try{dispose(value);}catch(error){console.warn('Import cleanup failed',error);}};
 try{
  for(let index=0;index<items.length;index++){
   signal?.throwIfAborted();onProgress({completed:index,total:items.length,item:items[index]});
   await yieldToUI();signal?.throwIfAborted();
   current=await load(items[index],signal);signal?.throwIfAborted();
   await prepare(current,items[index]);signal?.throwIfAborted();
   staged.push(current);current=undefined;
   onProgress({completed:index+1,total:items.length,item:items[index]});
  }
  signal?.throwIfAborted();return staged;
 }catch(error){
  if(current!==undefined)release(current);
  for(const value of staged)release(value);
  throw error;
 }
}
