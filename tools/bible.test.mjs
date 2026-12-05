import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import vm from 'node:vm';
import {gunzipSync} from 'node:zlib';
import {hash,parseCharacters,parsePlaces,impact,validateBrief,sourcePath} from './bible-core.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const briefs=JSON.parse(fs.readFileSync(path.join(root,'work/malazan_design/production/briefs.json')));
test('real scene carries correct participants and does not quietly include Sorry',()=>{
 const b=briefs.find(x=>x.id==='street-repairs');assert.equal(b.status,'ready');
 for(const name of ['Whiskeyjack','Trotts','Hedge','Fiddler','Mallet'])assert.ok(b.requiredElements.includes(name));
 assert.ok(!b.requiredElements.includes('Sorry'));assert.match(b.scene,/po odchodu Sorry/);
});
test('map reconstruction cannot be marked ready with an unreviewed map',()=>{
 const b=structuredClone(briefs.find(x=>x.id==='darujhistan-block'));b.status='ready';assert.ok(validateBrief(b).includes('blocking unknown marked ready'));
});
test('later-book fact rejected even if the rest of the brief is valid',()=>{
 const b=structuredClone(briefs[0]);b.facts[0].book='moi';assert.ok(validateBrief(b).some(x=>x.startsWith('unsafe book')));
});
test('unscoped absence and unsupported evidence are not accepted',()=>{
 const b=structuredClone(briefs[0]);delete b.unknowns[0].scope;b.facts[0].verification='guessed';assert.ok(validateBrief(b).includes('unscoped unknown'));assert.ok(validateBrief(b).some(x=>x.startsWith('invalid verification')));
});
test('source change marks dependent card and preserves asset references',()=>{
 const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'malaz-test-'));try{
 fs.writeFileSync(path.join(tmp,'source.md'),'before');const b={id:'a',status:'ready',assets:['portrait-v1.png'],dependencies:[{path:'source.md',claimId:'claim-a',sha256:hash('before')}]};
 assert.equal(impact(tmp,[b])[0].status,'ready');assert.equal(impact(tmp,[b],['claim-a'])[0].status,'requires-review');
 fs.writeFileSync(path.join(tmp,'source.md'),'after');const r=impact(tmp,[b])[0];assert.equal(r.status,'requires-review');assert.deepEqual(r.assets,['portrait-v1.png']);
 fs.unlinkSync(path.join(tmp,'source.md'));assert.match(impact(tmp,[b])[0].reasons[0],/unavailable/);
 }finally{fs.rmSync(tmp,{recursive:true});}
});
test('source traversal outside repository rejected',()=>assert.throws(()=>sourcePath(root,'../secret')));

test('game adaptation cannot enter bible through source paths or dependencies',()=>{
 for(const p of ['game/cities/darujhistan/DESIGN.md','./game/README.md','work/../game/README.md','GAME/README.md','game\\README.md',path.join(root,'game/README.md')]){
  assert.throws(()=>sourcePath(root,p),/Game adaptation/);
  const b={id:'blocked-import',status:'ready',assets:[],dependencies:[{path:p,sha256:'0'.repeat(64)}]};
  assert.throws(()=>impact(root,[b]),/Game adaptation/);
 }
 assert.equal(sourcePath(root,'work/malazan_design/BIBLE_INDEX.md'),path.join(root,'work/malazan_design/BIBLE_INDEX.md'));
});
test('all imported identities have unique IDs and places remain separate cards',()=>{
 const c=parseCharacters(fs.readFileSync(path.join(root,'work/malazan_design/named_character_information_catalog.md'),'utf8'));
 assert.equal(c.length,1275);assert.equal(new Set(c.map(x=>x.id)).size,c.length);
 const p=parsePlaces(fs.readFileSync(path.join(root,'work/malazan_design/places_geography_canon_bible.md'),'utf8'));assert.ok(p.some(x=>x.id==='place-darujhistan'));assert.ok(p.length>10);
});
test('generated browser data executes without HTML injection and preserves counts',()=>{
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const data=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));assert.equal(data.manifest.characterCount,1275);assert.ok(data.cards.some(x=>x.id==='character-whiskeyjack'));
});
test('source files are unchanged since briefing and existing cards validate',()=>{
 for(const b of briefs)assert.deepEqual(validateBrief(b),[]);assert.ok(impact(root,briefs).every(x=>x.status!=='requires-review'));
});
test('reviewed B73 corrections override stale longer summaries',()=>{
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const {cards}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
 const card=id=>cards.find(c=>c.id===id);
 for(const id of ['character-t-iam','character-t-morol','character-tak','character-talo-krafar','character-tanal-yathvanar'])assert.equal(card(id).bodySource,'work/malazan_design/character_tier3_profile_batch_73.md');
 assert.match(card('character-talo-krafar').body,/narration explicitly states his death/);
 assert.doesNotMatch(card('character-t-morol').body,/within the Teblor-related group/);
 assert.match(card('character-tak').body,/explicitly untested/);
 assert.match(card('character-tanal-yathvanar').body,/Janath kills Tanal/);
 assert.match(card('character-t-iam').body,/forming manifestation tears apart/);
});
test('browser loader decompresses offline data and loads the application',async()=>{
 const nodes=[];const context={window:{},atob,Uint8Array,Blob,DecompressionStream,Response,document:{createElement:()=>({}),body:{appendChild:n=>nodes.push(n)},getElementById:()=>({})}};
 vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 await vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/loader.js'),'utf8'),context);
 assert.equal(context.window.BIBLE_DATA.cards.length,1298);assert.equal(nodes[0].src,'app.js');
});
test('B74 preserves identity conflict and distinguishes physical ageing from age',()=>{
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const {cards}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));const card=id=>cards.find(c=>c.id===id);
 assert.match(card('character-the-mhybe').body,/young, unmarried woman less than a season earlier/);
 assert.match(card('character-the-seer').body,/earlier death claim based on GotM 366 is invalid/);
 assert.ok(card('character-the-seer').issues.some(i=>i.status==='open'));assert.ok(card('character-pannion-seer').issues.some(i=>i.status==='open'));
 assert.doesNotMatch(card('character-temper').body,/Temper remains alive and active in late TCG conversations/);
});
test('browser interaction opens gated view, searches and routes a card',()=>{
 class Element {constructor(){this.children=[];this.hidden=false;this.value='';this.textContent='';}append(...n){this.children.push(...n);}replaceChildren(...n){this.children=n;}}
 const ids=Object.fromEntries(['gate','workspace','open','search','kind','count','list','detail'].map(k=>[k,new Element()]));ids.workspace.hidden=true;
 const window={addEventListener:()=>{}};const context={window,document:{getElementById:id=>ids[id],createElement:()=>new Element()},location:{hash:'#character-whiskeyjack'}};
 vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);window.BIBLE_DATA=JSON.parse(gunzipSync(Buffer.from(window.BIBLE_PACKED,'base64')));
 vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/app.js'),'utf8'),context);assert.equal(ids.workspace.hidden,true);
 ids.open.onclick();assert.equal(ids.workspace.hidden,false);assert.equal(ids.detail.children[0].textContent,'Whiskeyjack');
 ids.search.value='Whiskeyjack';ids.search.oninput();assert.equal(ids.list.children.length,1);assert.equal(ids.list.children[0].href,'#character-whiskeyjack');
 ids.kind.value='place';ids.kind.onchange();assert.equal(ids.list.children.length,0);
});
