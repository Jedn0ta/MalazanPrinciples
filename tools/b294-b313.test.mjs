import {CURRENT} from './current-release.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {gunzipSync} from 'node:zlib';
import {loadRegionalCharacterStates,renderRegionalCharacterStates} from './regional-character-states.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),d='work/malazan_design/',p=d+'production/';
const read=f=>fs.readFileSync(path.join(root,f),'utf8'),json=f=>JSON.parse(read(f));
const data=JSON.parse(gunzipSync(Buffer.from(read('catalog/data.js').match(/window.BIBLE_PACKED = "([^"]+)"/)[1],'base64')));
const mutate=(file,fn)=>f=>{if(f!==file)return read(f);const x=json(file);fn(x);return JSON.stringify(x);};
test('Regional and character registers resolve all reviewed records and preserve separate admission',()=>{
 const r=loadRegionalCharacterStates(read,data.cards),l=json(p+'b294-b313-evidence-review.json');assert.equal(r.entries.length,54);assert.equal(new Set(r.entries.flatMap(e=>e.subjectIds)).size,20);assert.equal(new Set(r.entries.map(e=>e.dossierId)).size,18);assert.equal(l.pages.length,77);assert.equal(new Set(l.pages.map(p=>p.book)).size,10);
 const admitted=new Set(json(p+'reader-claim-review.json').entries.map(e=>e.claimId));
 for(const [kind,batch,key] of [['geography',303,'regionalGeographyEntryCount'],['character-state',313,'characterStateEntryCount']]){assert.equal(r.entries.filter(e=>e.kind===kind).length,27);assert.equal(data.manifest[key],27);assert.equal(read(d+'whole_bible_expansion_batch_'+batch+'.md'),renderRegionalCharacterStates(r,kind));for(const e of r.entries.filter(e=>e.kind===kind)){assert.ok(admitted.has(e.claimId));for(const id of [e.dossierId,...e.subjectIds])assert.ok(data.cards.find(c=>c.id===id).routes.some(route=>route.path===d+'whole_bible_expansion_batch_'+batch+'.md#'+e.entryId));}}
});
test('Geography rejects invented coordinates, universal journey times and planned-to-observed promotion',()=>{
 const file=p+'regional-geography-register.json';for(const change of [x=>x.entries.find(e=>e.status==='planned').status='observed',x=>x.entries[0].detail.geometry='surveyed',x=>x.entries[0].detail.coordinates=[0,0],x=>x.entries.find(e=>e.detail.measurements.length).detail.measurements[0].status='universal-duration',x=>x.entries[0].detail.orderedStops.reverse(),x=>x.entries[0].knowledgeAdmission='everyone',x=>x.entries[0].gameAdmission='approved',x=>x.entries[0].bookId='tcg',x=>x.entries.pop(),x=>x.entries.push(x.entries[0])])assert.throws(()=>loadRegionalCharacterStates(mutate(file,change),data.cards));
});
test('Character states reject permanent conditions, automatic identity merges and subject substitution',()=>{
 const file=p+'character-state-register.json';for(const change of [x=>x.entries[0].detail.validity='permanent',x=>x.entries[0].detail.identityMerge='automatic',x=>x.entries[0].subjectIds=['character-baruk'],x=>x.entries[0].subjectIds=[],x=>x.entries[0].scene='',x=>x.entries[0].knowledgeAdmission='all-observers',x=>x.entries[0].hitPoints=10,x=>x.entries.pop()])assert.throws(()=>loadRegionalCharacterStates(mutate(file,change),data.cards));
 assert.throws(()=>loadRegionalCharacterStates(read,data.cards.filter(c=>c.id!=='character-fiddler')));
});
test('Registers reject altered central prose, source substitution and disclosure leaks',()=>{
 for(const file of ['regional-geography-register.json','character-state-register.json']){const entry=json(p+file).entries[0];for(const change of [c=>c.claimSummary='Unsupported replacement',c=>c.evidenceRefs[0].page++,c=>c.evidenceRefs[0].sourcePath='game/unsupported.json',c=>c.evidenceRefs[0].bookId='tcg',c=>c.evidenceRefs[0].sceneContext='Any time',c=>c.safeVisibleFromBook='dhg',c=>c.spoilerGate.visibleFromBook='dhg',c=>c.entityId='world-invented'])assert.throws(()=>loadRegionalCharacterStates(mutate(d+'canon_evidence_index_seed.json',x=>change(x.claims.find(c=>c.claimId===entry.claimId))),data.cards));const source=json(p+'world-catalog.json').entries.find(w=>w.id===entry.dossierId).source;assert.throws(()=>loadRegionalCharacterStates(f=>f===source?read(f).replace(entry.summary,'Unsupported replacement'):read(f),data.cards));}
 assert.throws(()=>loadRegionalCharacterStates(mutate(p+'b294-b313-evidence-review.json',x=>x.pages[0].sha256='invalid'),data.cards));
});
test('B313 inventories preserve prior books and count only actual evidence membership',()=>{
 const current=json(p+'book-coverage-after-b313.json'),prior=json(p+'book-coverage-after-b293.json'),l=json(p+'b294-b313-evidence-review.json');assert.deepEqual(current,json(p+'book-coverage-after-b313.json'));assert.equal(current.package,'B294-B313');
 for(const b of current.books){assert.equal(read(p+'coverage-'+b.book+'-after-b313.md'),renderBookCoverage(b,'B313'));const old=prior.books.find(x=>x.book===b.book);assert.ok(old.claims.every(c=>b.claims.some(n=>n.id===c.id)));const added=b.claims.filter(c=>!old.claims.some(n=>n.id===c.id));assert.equal(added.length,l.claimSourceMap.filter(c=>c.bookGates.includes(b.book)).length);assert.equal(read(p+'coverage-'+b.book+'-after-b293.md'),renderBookCoverage(old,'B293'));}
 assert.ok(read('catalog/INDEX.md').includes('coverage-gotm-after-'+CURRENT.snapshot.toLowerCase()+'.md'));
});
test('Historical twenty-scope package remains intact and the current game pilot boundary stays separate',()=>{
 const pr=json(p+'b264-b363-program.json'),rows=pr.blocks.flatMap(b=>b.batches),state=json(p+'CONTINUATION_STATE.json'),q=json(p+'expansion-backlog.json'),plan=json(p+'b294-b313-plan.json');assert.equal(rows.length,100);assert.equal(rows.filter(b=>b.status==='completed-in-declared-scope').length,CURRENT.program.completed);assert.equal(rows.filter(b=>b.status==='planned-not-started').length,CURRENT.program.planned);assert.equal(pr.completedBatches,CURRENT.program.completed);assert.equal(pr.nextBatch,CURRENT.nextBatch);assert.equal(plan.batches.length,20);assert.equal(plan.batches.reduce((n,b)=>n+b.newClaimCount,0),54);assert.ok(pr.blocks.slice(3,5).flatMap(b=>b.batches).every(b=>b.status==='completed-in-declared-scope'));assert.equal(state.currentBiblePackage,CURRENT.package);assert.equal(state.nextNewBibleBatch,CURRENT.nextBatch);assert.equal(state.wholeBibleComplete,false);assert.equal(state.reservedBatchRange.from,'B206');assert.equal(state.reservedBatchRange.to,'B233');assert.equal(q.knownContinuationPlanComplete,CURRENT.knownContinuationPlanComplete);assert.equal(q.currentPackage,CURRENT.package);
});
