import {CURRENT} from './current-release.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import vm from 'node:vm';
import {gunzipSync} from 'node:zlib';
import {parseCharacters,hash} from './bible-core.mjs';
import {attachCharacterBodies} from './character-body-routes.mjs';
import {loadSceneCatalogs} from './scene-catalog.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),dir='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8'),json=p=>JSON.parse(read(p));
const packed={window:{}};vm.runInNewContext(read('catalog/data.js'),packed);const data=JSON.parse(gunzipSync(Buffer.from(packed.window.BIBLE_PACKED,'base64')));
const chars=()=>parseCharacters(read(dir+'named_character_information_catalog.md'));
const mutate=(p,fn)=>q=>{if(p!==q)return read(q);const o=json(q);fn(o);return JSON.stringify(o);};
test('B92–B94 expose exact identities, distinguish bounded notes and preserve existing profiles',()=>{
 const c=chars();const historical=mutate(dir+'production/character-body-routes.json',o=>o.entries.push(...[...json(dir+'production/b314-b363-profile-review.json').profiles,...json(dir+'production/b364-b373-profile-review.json').profiles,...json(dir+'production/b383-b387-profile-review.json').profiles].map(p=>p.previousRoute).filter(Boolean)));attachCharacterBodies(historical,c);
 assert.match(c.find(c=>c.id==='character-quick-ben').body,/identity/);
 const mammot=c.find(c=>c.id==='character-mammot');assert.equal(mammot.bodyKind,'bounded-note');assert.match(mammot.body,/^- Mammot:/);assert.doesNotMatch(mammot.body,/Circle Breaker:/);
 assert.equal(c.find(c=>c.id==='character-sin-b-alle'),undefined);
 assert.equal(c.find(c=>c.id==='character-siballe-the-unfound').bodyKind,'summary');
 const historicalIds=new Set(JSON.parse(historical(dir+'production/character-body-routes.json')).entries.filter(r=>Number(r.batch.slice(1))<=100).map(r=>r.id));
 assert.equal(c.filter(c=>c.bodyKind==='summary'&&historicalIds.has(c.id)).length,318);
 assert.equal(data.manifest.substantiveCharacterViews,CURRENT.counts.substantiveCharacterViews);assert.ok(data.manifest.readableCharacterViews>=975);assert.equal(data.manifest.boundedCharacterNotes,CURRENT.counts.boundedCharacterNotes);
 const existing=c.find(c=>c.id==='character-quick-ben');existing.body='Preferred reviewed profile';assert.throws(()=>attachCharacterBodies(read,c),/overwrite/);
});
test('character fallback rejects stale sections, duplicate IDs, foreign sources and shared alias substitution',()=>{
 const p=dir+'production/character-body-routes.json';
 assert.throws(()=>attachCharacterBodies(mutate(p,o=>o.entries[0].bodySha256='0'.repeat(64)),chars()),/Stale/);
 assert.throws(()=>attachCharacterBodies(mutate(p,o=>o.entries.push(o.entries[0])),chars()),/duplicate/);
 assert.throws(()=>attachCharacterBodies(mutate(p,o=>o.entries[0].source='game/lore.md'),chars()),/Game adaptation/);
 assert.throws(()=>attachCharacterBodies(mutate(p,o=>o.entries[0].source=dir+'../elsewhere.md'),chars()),/outside bible/);
 assert.throws(()=>attachCharacterBodies(mutate(p,o=>o.entries.find(e=>e.mode==='summary').heading='Another accepted identity'),chars()),/identity/);
});
test('B91 and B94 preserve claim pages, attribution, later-book gates and separate game admission',()=>{
 const ledger=json(dir+'production/b91-b94-evidence-review.json'),facts=json(dir+'canon_evidence_index_seed.json').claims,admitted=new Set(json(dir+'production/reader-claim-review.json').entries.map(e=>e.claimId));
 assert.equal(ledger.domainSubjects.length,15);assert.equal(ledger.claimSourceMap.length,33);assert.equal(ledger.reviewedPageCount,63);
 for(const c of ledger.claimSourceMap){const fact=facts.find(f=>f.claimId===c.claimId);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(c.sourcePages.every(p=>ledger.pages.some(e=>e.path===p)));}
 assert.equal(facts.find(c=>c.claimId==='expansion-b94-aystar-summary').safeVisibleFromBook,'bh');assert.equal(facts.find(c=>c.claimId==='expansion-b94-aystar-later-state').safeVisibleFromBook,'rg');
 const a=json(dir+'named_character_census.json').records.find(r=>r.characterId==='aystar');assert.deepEqual(a.locallyAttestedBooks,['bh','rg']);assert.ok(a.directContextAnchors.some(a=>a.bookId==='rg'&&a.page===370));
 assert.match(data.cards.find(c=>c.id==='character-byrys').body,/post-death prisoner/);
 assert.match(data.cards.find(c=>c.id==='place-wretched-coast').body,/secondhand/);
 const gaps=json(dir+'production/coverage-character-gaps-after-b100.json');assert.equal(gaps.total,gaps.records.length);assert.equal(gaps.total,294);assert.equal(new Set(gaps.resolved.map(r=>r.characterId)).size,10);
});
test('six scene catalogs retain their original records and domain-scoped identities without entity inflation',()=>{
 const s=loadSceneCatalogs(read);assert.deepEqual(s.counts,{geography:90,ecology:131,institutions:112,items:109,languages:105,organizations:64});
 assert.equal(s.cards.length,611);assert.equal(new Set(s.cards.map(c=>c.id)).size,611);
 for(const c of s.cards){assert.ok(read(c.source).includes(c.body));assert.ok(c.claim&&c.attestedBooks&&c.pageTextPaths.length);assert.equal(c.kind,'scene');assert.ok(data.cards.some(x=>x.id===c.id&&x.body===c.body));}
 assert.equal(data.manifest.characterCount,CURRENT.counts.characterCount);assert.equal(data.manifest.placeCount,CURRENT.counts.placeCount);assert.ok(data.manifest.worldCount>=26);assert.equal(data.manifest.sceneRecordCount,CURRENT.counts.sceneRecordCount);assert.equal(data.cards.length,CURRENT.counts.characterCount+CURRENT.counts.placeCount+data.manifest.worldCount+CURRENT.counts.sceneRecordCount);
 const p=dir+'production/scene-catalogs.json';assert.throws(()=>loadSceneCatalogs(mutate(p,o=>o.catalogs[0].source='game/lore.md')),/Game adaptation/);assert.throws(()=>loadSceneCatalogs(mutate(p,o=>o.catalogs[0].expectedRecords++)),/inventory changed/);assert.throws(()=>loadSceneCatalogs(mutate(p,o=>o.catalogs.push(o.catalogs[0]))),/domain/);
});
test('scene section links disambiguate duplicate headings and keep identically named scenes separate',()=>{
 const source=dir+'fixture_scene_catalog.md';
 const row=(heading,id)=>'### '+heading+'\n\n- **Catalog ID:** `'+id+'`\n- **Evidence state:** `source-linked`\n- **Book gate:** `gotm`\n- **Locator:** 4; [page](../source_cache/malazan_text_pages/malazan_1_gardens_of_the_moon/p0004.txt)\n- **Book-supported claim:** An attributed observation.\n\n';
 const fixture=p=>p.endsWith('scene-catalogs.json')?JSON.stringify({schemaVersion:1,catalogs:[{domain:'geography',label:'Places',batch:'B95',source,expectedRecords:3}]}):'# Fixture\n\n## Group\n\n'+row('Same','one')+row('Same-1','two')+row('Same','three');
 const cards=loadSceneCatalogs(fixture).cards;assert.deepEqual(cards.map(c=>c.routes[0].path),[source+'#same',source+'#same-1',source+'#same-2']);assert.equal(cards[0].name,cards[2].name);assert.notEqual(cards[0].id,cards[2].id);
});
test('domain filtering searches scene content and renders inherited evidence and scoped summaries',()=>{
 class Element{constructor(){this.children=[];this.value='';this.hidden=true;this.textContent='';}append(...xs){this.children.push(...xs);}replaceChildren(...xs){this.children=xs;}}
 const ids=Object.fromEntries(['open','gate','workspace','search','kind','domain','review','count','list','detail'].map(id=>[id,new Element()]));
 const context={window:{BIBLE_DATA:data,addEventListener:()=>{}},document:{getElementById:id=>ids[id],createElement:()=>new Element()},location:{hash:'#character-mammot'}};
 vm.runInNewContext(read('catalog/app.js'),context);ids.open.onclick();assert.ok(ids.detail.children.some(n=>n.textContent==='Souvislý profil'));
 ids.kind.value='scene';ids.domain.value='geography';ids.domain.onchange();assert.equal(ids.list.children.length,90);
 ids.search.value='silt-heavy river';ids.search.oninput();assert.ok(ids.list.children.length>0);assert.ok(ids.list.children.some(n=>n.href.includes('geography-01-001')));
 context.location.hash=ids.list.children.find(n=>n.href.includes('geography-01-001')).href;ids.open.onclick();assert.ok(ids.detail.children.some(n=>n.textContent.startsWith('Původní stav evidence: source-linked')));
 ids.domain.value='ecology';ids.search.value='';ids.domain.onchange();assert.equal(ids.list.children.length,131);
 ids.search.value='<script>';ids.search.oninput();assert.equal(ids.list.children.length,0);
});
