import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {registerHooks} from 'node:module';
const html=await readFile(new URL('../release/Malaz_Editor_Darujhistan.html',import.meta.url),'utf8');
const imports=JSON.parse(html.match(/<script type="importmap">([\s\S]*?)<\/script>/)[1]).imports;
const models=JSON.parse(html.match(/<script id="embedded-models" type="application\/json">([\s\S]*?)<\/script>/)[1]);
registerHooks({resolve(specifier,context,next){return imports[specifier]?{url:imports[specifier],shortCircuit:true}:next(specifier,context);}});
test('standalone embeds executable 3D modules without external imports',async()=>{
 for(const [id,url] of Object.entries(imports)){assert.ok(url.startsWith('data:text/javascript;base64,'));if(id==='editor/app')continue;const module=await import(id);assert.ok(Object.keys(module).length>0,id);}
 assert.ok(!/<script[^>]+src=/.test(html));assert.ok(!/<link[^>]+stylesheet/.test(html));
});
test('all bundled GLBs match the source byte-for-byte',async()=>{
 for(const [name,base64] of Object.entries(models)){const original=await readFile(new URL('../dist/models/'+name+'.glb',import.meta.url));const embedded=Buffer.from(base64,'base64');assert.equal(createHash('sha256').update(original).digest('hex'),createHash('sha256').update(embedded).digest('hex'));}
});
test('all literal UI bindings have unique corresponding elements',()=>{
 const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);assert.equal(ids.length,new Set(ids).size);
 const app=Buffer.from(imports['editor/app'].split(',')[1],'base64').toString('utf8');
 for(const match of app.matchAll(/\$\('([^']+)'\)/g))assert.ok(ids.includes(match[1]),match[1]);
});
