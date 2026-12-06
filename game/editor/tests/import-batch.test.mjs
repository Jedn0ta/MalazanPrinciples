import test from 'node:test';
import assert from 'node:assert/strict';
import {stageImports} from '../dist/import-batch.mjs';

test('one thousand assets stage sequentially without a count cap or partial commit',async()=>{
 const items=Array.from({length:1000},(_,i)=>i),released=[],progress=[];
 let working=0,maximum=0,yields=0;
 const staged=await stageImports(items,{
  load:async id=>{working++;maximum=Math.max(maximum,working);await Promise.resolve();working--;return {id};},
  prepare:value=>{value.ready=true;},dispose:value=>released.push(value.id),
  onProgress:value=>progress.push(value.completed),yieldToUI:async()=>{yields++;}
 });
 assert.equal(maximum,1);assert.equal(yields,1000);assert.equal(staged.length,1000);
 assert.ok(staged.every((v,i)=>v.id===i&&v.ready));assert.deepEqual(released,[]);
 assert.equal(progress[0],0);assert.equal(progress.at(-1),1000);
});

test('cancellation after asset 250 releases all staging and returns nothing to commit',async()=>{
 const controller=new AbortController(),released=[];let loaded=0,committed=false;
 await assert.rejects(async()=>{
  await stageImports(Array.from({length:1000},(_,i)=>i),{
   signal:controller.signal,load:async id=>{loaded++;return {id};},
   dispose:value=>released.push(value.id),yieldToUI:async()=>{},
   onProgress:({completed})=>{if(completed===250)controller.abort();}
  });committed=true;
 },{name:'AbortError'});
 assert.equal(committed,false);assert.equal(loaded,250);assert.equal(released.length,250);assert.equal(new Set(released).size,250);
});

test('late cancellation and preparation failures release the current model as well',async()=>{
 for(const cancel of [true,false]){
  const controller=new AbortController(),released=[];
  await assert.rejects(stageImports([0,1,2],{
   signal:controller.signal,
   load:async id=>{if(cancel&&id===1)controller.abort();return {id};},
   prepare:value=>{if(!cancel&&value.id===1)throw new Error('Bad geometry');},
   dispose:value=>released.push(value.id),yieldToUI:async()=>{}
  }));
  assert.deepEqual(released.sort(),[0,1]);
 }
});
