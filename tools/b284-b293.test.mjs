import {CURRENT} from './current-release.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {gunzipSync} from 'node:zlib';
import {loadIndividualCapabilities,renderIndividualCapabilities} from './individual-capabilities.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),d='work/malazan_design/',p=d+'production/';
const read=f=>fs.readFileSync(path.join(root,f),'utf8'),json=f=>JSON.parse(read(f));
const data=JSON.parse(gunzipSync(Buffer.from(read('catalog/data.js').match(/window.BIBLE_PACKED = "([^"]+)"/)[1],'base64')));
const mutate=(file,fn)=>f=>{if(f!==file)return read(f);const x=json(file);fn(x);return JSON.stringify(x);};
test('Individual capability register resolves fourteen subjects and nine dossiers with reviewed scene-level evidence',()=>{
 const r=loadIndividualCapabilities(read,data.cards),l=json(p+'b284-b293-evidence-review.json');assert.equal(r.entries.length,31);assert.equal(new Set(r.entries.flatMap(e=>e.subjectIds)).size,14);assert.equal(new Set(r.entries.map(e=>e.dossierId)).size,9);assert.equal(l.pages.length,67);assert.equal(new Set(l.pages.map(p=>p.book)).size,7);assert.equal(read(d+'whole_bible_expansion_batch_293.md'),renderIndividualCapabilities(r));assert.equal(data.manifest.individualCapabilityCount,31);
 const admitted=new Set(json(p+'reader-claim-review.json').entries.map(e=>e.claimId));for(const e of r.entries){assert.equal(admitted.has(e.claimId),false);for(const id of [e.dossierId,...e.subjectIds])assert.ok(data.cards.find(c=>c.id===id).routes.some(route=>route.path===d+'whole_bible_expansion_batch_293.md#'+e.entryId));}
});
test('Register rejects assigning assisted feats to a different person, upgrading testimony and erasing scene context',()=>{
 const file=p+'individual-capability-register.json';for(const change of [x=>x.entries.find(e=>e.status==='observed-assisted-working').status='observed-working',x=>x.entries[0].subjectIds=['character-baruk'],x=>x.entries[0].subjectIds=[],x=>x.entries[0].scene='',x=>x.entries[0].knowledgeAdmission='everyone',x=>x.entries[0].repertoireAdmission='mastered',x=>x.entries[0].gameAdmission='approved',x=>x.entries[0].manaCost=10,x=>x.entries[0].bookId='tcg',x=>x.entries.pop(),x=>x.entries.push(x.entries[0])])assert.throws(()=>loadIndividualCapabilities(mutate(file,change),data.cards));
});
test('Register rejects changed source prose, source substitution and weakening a disclosure boundary',()=>{
 const id=json(p+'individual-capability-register.json').entries[0].claimId;
 for(const change of [c=>c.claimSummary='All effects are available to every participant.',c=>c.evidenceRefs[0].page++,c=>c.evidenceRefs[0].bookId='tcg',c=>c.evidenceRefs[0].sceneContext='Any time',c=>c.safeVisibleFromBook='dhg',c=>c.spoilerGate.visibleFromBook='dhg',c=>c.entityId='world-invented'])assert.throws(()=>loadIndividualCapabilities(mutate(d+'canon_evidence_index_seed.json',x=>change(x.claims.find(c=>c.claimId===id))),data.cards));
 const entry=json(p+'individual-capability-register.json').entries[0];assert.throws(()=>loadIndividualCapabilities(f=>f===d+'whole_bible_expansion_batch_284.md'?read(f).replace(entry.summary,'Unsupported replacement'):read(f),data.cards));
 assert.throws(()=>loadIndividualCapabilities(read,data.cards.filter(c=>c.id!=='character-quick-ben')));
});
test('B293 inventories preserve prior coverage and add each capability only to its actual evidence book',()=>{
 const current=json(p+'book-coverage-after-b293.json'),live=buildBookCoverage(read);for(const b of current.books)assert.ok(b.claims.every(c=>live.books.find(n=>n.book===b.book).claims.some(v=>v.id===c.id)));const prior=json(p+'book-coverage-after-b283.json'),l=json(p+'b284-b293-evidence-review.json');assert.deepEqual(current,json(p+'book-coverage-after-b293.json'));assert.equal(current.package,'B284-B293');
 for(const b of current.books){assert.equal(read(p+'coverage-'+b.book+'-after-b293.md'),renderBookCoverage(b,'B293'));const old=prior.books.find(x=>x.book===b.book);assert.ok(old.claims.every(c=>b.claims.some(n=>n.id===c.id)));const added=b.claims.filter(c=>!old.claims.some(n=>n.id===c.id));assert.equal(added.length,l.claimSourceMap.filter(c=>c.bookGates.includes(b.book)).length);assert.equal(read(p+'coverage-'+b.book+'-after-b283.md'),renderBookCoverage(old,'B283'));}
 assert.ok(read('catalog/INDEX.md').includes('coverage-gotm-after-'+CURRENT.snapshot.toLowerCase()+'.md'));
});
test('Fixed program retains capability scopes and advances to chronology without extending the hundred scopes or asserting the game pilot complete',()=>{
 const pr=json(p+'b264-b363-program.json'),rows=pr.blocks.flatMap(b=>b.batches),state=json(p+'CONTINUATION_STATE.json'),q=json(p+'expansion-backlog.json');assert.equal(rows.length,100);assert.equal(rows.filter(b=>b.status==='completed-in-declared-scope').length,CURRENT.program.completed);assert.equal(rows.filter(b=>b.status==='planned-not-started').length,CURRENT.program.planned);assert.equal(pr.completedBatches,CURRENT.program.completed);assert.equal(pr.nextBatch,CURRENT.nextBatch);assert.equal(state.currentBiblePackage,CURRENT.package);assert.equal(state.nextNewBibleBatch,CURRENT.nextBatch);assert.equal(state.wholeBibleComplete,false);assert.equal(state.reservedBatchRange.from,'B206');assert.equal(state.reservedBatchRange.to,'B233');assert.equal(q.knownContinuationPlanComplete,CURRENT.knownContinuationPlanComplete);assert.equal(q.currentPackage,CURRENT.package);assert.equal(pr.blocks[2].batches.every(b=>b.status==='completed-in-declared-scope'),true);
});
