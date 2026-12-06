import test from 'node:test';
import assert from 'node:assert/strict';
import {createDesktopFileSaver} from '../dist/desktop-save.mjs';
function host(respond){let listener;const sent=[];return {sent,addEventListener(_,fn){listener=fn;},postMessage(message){sent.push(message);queueMicrotask(()=>{const reply=respond(message);if(reply)listener({data:{...reply,id:message.id}});});}};}
test('native transfer preserves binary data across several bounded chunks',async()=>{
 const original=Uint8Array.from({length:700123},(_,i)=>i%256),parts=[];let received=0;
 const bridge=host(m=>{if(m.type==='file-begin')return {type:'file-ready'};if(m.type==='file-chunk'){const bytes=Buffer.from(m.data,'base64');assert.equal(m.offset,received);assert.ok(bytes.length<=256*1024);received+=bytes.length;parts.push(bytes);return {type:'file-ack',received};}if(m.type==='file-finish')return {type:'file-complete',bytes:received};});
 assert.equal(await createDesktopFileSaver(bridge)(new Blob([original]),'Test.malaz'),true);assert.deepEqual(Buffer.concat(parts),Buffer.from(original));
});
test('cancelled Windows dialog does not transfer or report a saved file',async()=>{const bridge=host(()=>({type:'file-cancelled'}));assert.equal(await createDesktopFileSaver(bridge)(new Blob(['original']),'Test.malaz'),false);assert.equal(bridge.sent.length,1);});
test('write failure aborts and does not report successful save',async()=>{const bridge=host(m=>m.type==='file-begin'?{type:'file-ready'}:m.type==='file-chunk'?{type:'file-error',message:'Disk full'}:null);await assert.rejects(createDesktopFileSaver(bridge)(new Blob(['payload']),'Test.malaz'),/Disk full/);assert.equal(bridge.sent.at(-1).type,'file-abort');assert.equal(bridge.sent.some(m=>m.type==='file-finish'),false);});
