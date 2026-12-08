import {CURRENT} from './current-release.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {gunzipSync} from 'node:zlib';
import {books} from './bible-core.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
import {loadMagicCases,renderMagicCases} from './magic-cases.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),d='work/malazan_design/',p=d+'production/';
const read=f=>fs.readFileSync(path.join(root,f),'utf8'),json=f=>JSON.parse(read(f));
const data=JSON.parse(gunzipSync(Buffer.from(read('catalog/data.js').match(/window.BIBLE_PACKED = "([^"]+)"/)[1],'base64')));
const ledger=json(p+'b254-b263-evidence-review.json'),facts=new Map(json(d+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c]));
const mutate=(file,fn)=>f=>{if(f!==file)return read(f);const x=json(file);fn(x);return JSON.stringify(x);};
test('B254-B263 completes ten scopes with 38 gated claims supported by 65 extraction pages across ten books',()=>{
 assert.deepEqual(ledger.batches,Array.from({length:10},(_,i)=>'B'+(254+i)));assert.equal(ledger.claimSourceMap.length,38);assert.equal(ledger.pages.length,65);assert.equal(ledger.reviewedPageCount,65);assert.deepEqual(books.filter(b=>ledger.pages.some(p=>p.book===b)),books);
 const admitted=new Set(json(p+'reader-claim-review.json').entries.map(e=>e.claimId)),world=new Map(json(p+'world-catalog.json').entries.map(e=>[e.id,e]));
 for(const c of ledger.claimSourceMap){const fact=facts.get(c.claimId);assert.ok(fact,c.claimId);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates[0]);assert.equal(fact.spoilerGate.visibleFromBook,c.bookGates[0]);assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(read(c.profileSource).includes(c.summary));assert.ok(world.get(c.entityId).claimIds.includes(c.claimId));assert.ok(c.sourcePages.every(s=>ledger.pages.some(e=>e.path===s)));assert.deepEqual(new Set(fact.evidenceRefs.map(e=>e.bookId)),new Set(c.bookGates));}
 assert.equal(facts.size,CURRENT.counts.claims);assert.equal([...facts.values()].filter(c=>c.claimType==='magic').length,CURRENT.counts.magicClaims);
 const q=json(p+'expansion-backlog.json');assert.equal(q.currentPackage,CURRENT.package);assert.equal(q.wholeBibleComplete,false);assert.equal(q.batches.filter(b=>ledger.batches.includes(b.batch)&&b.status==='completed-in-declared-scope').length,10);assert.equal(q.batches.find(b=>b.batch==='B263').newClaimCount,0);
 const state=json(p+'CONTINUATION_STATE.json');assert.equal(state.currentBiblePackage,q.currentPackage);assert.equal(state.nextNewBibleBatch,CURRENT.nextBatch);assert.equal(state.reservedBatchRange.from,'B206');
});
test('B263 historical inventory remains reproducible and its claims survive in current coverage',()=>{
 const current=json(p+'book-coverage-after-b263.json'),prior=json(p+'book-coverage-after-b253.json'),live=buildBookCoverage(read);assert.equal(current.package,'B254-B263'); for(const b of current.books)assert.ok(b.claims.every(c=>live.books.find(n=>n.book===b.book).claims.some(v=>v.id===c.id)));
 for(const b of current.books){assert.equal(read(p+'coverage-'+b.book+'-after-b263.md'),renderBookCoverage(b,'B263'));assert.ok(prior.books.find(o=>o.book===b.book).claims.every(c=>b.claims.some(n=>n.id===c.id)));const expected=ledger.claimSourceMap.filter(c=>c.bookGates.includes(b.book));assert.deepEqual(new Set(b.claims.filter(c=>ledger.claimSourceMap.some(s=>s.claimId===c.id)).map(c=>c.id)),new Set(expected.map(c=>c.claimId)));}
 for(const b of prior.books)assert.equal(read(p+'coverage-'+b.book+'-after-b253.md'),renderBookCoverage(b,'B253'));
});
test('B263 links 26 cases to local roles and 38 claims without inflating legacy scene or timeline counts',()=>{
 const v=loadMagicCases(read,data.cards);assert.equal(v.cases.length,26);assert.equal(data.manifest.magicCaseCount,26);assert.equal(data.manifest.sceneRecordCount,CURRENT.counts.sceneRecordCount);assert.equal(data.manifest.editorialSceneDossierCount,23);assert.equal(data.manifest.worldCount,CURRENT.counts.worldCount);assert.equal(data.manifest.worldRelationshipCount,CURRENT.counts.worldRelationshipCount);assert.equal(data.cards.length,CURRENT.counts.cards);assert.equal(json(d+'book_event_timeline_seed.json').timeline.length,53);
 assert.equal(read(d+'whole_bible_expansion_batch_263.md'),renderMagicCases(v));
 for(const s of v.cases)for(const id of [...s.worldDossierIds,...s.participants.map(a=>a.entityId)])assert.ok(data.cards.find(c=>c.id===id).routes.some(r=>r.path===d+'whole_bible_expansion_batch_263.md#'+s.caseId));
 assert.equal(v.cases.find(s=>s.caseId==='magic-b263-paran-wall').participants.find(a=>a.entityId==='character-noto-boil').role,'passenger');
 assert.equal(v.cases.find(s=>s.caseId==='magic-b263-quell-medicine').resultStatus,'reported-and-proposed');
 const graph=json(p+'world-relationships.json').relations.filter(r=>r.claimIds.some(id=>ledger.claimSourceMap.some(c=>c.claimId===id)));assert.equal(graph.length,38);for(const r of graph){const c=ledger.claimSourceMap.find(c=>c.claimId===r.claimIds[0]);assert.equal(r.voice,c.evidenceType);assert.equal(r.visibleFromBook,c.bookGates[0]);}
});
test('Magic case validation rejects role promotion, fabricated completion, power names and numeric rules',()=>{
 const file=p+'magic-use-register.json';
 for(const change of [x=>x.cases.find(s=>s.caseId==='magic-b263-paran-wall').participants[1].role='caster',x=>x.cases.find(s=>s.caseId==='magic-b263-quell-medicine').resultStatus='completed-cure',x=>x.cases[0].power.label='Thyr',x=>x.cases[0].power.attribution='named-in-source',x=>x.cases[0].manaCost=20,x=>x.cases[0].participants[0].repertoireAdmission='granted',x=>x.cases[0].boundary='All spells succeed.'])assert.throws(()=>loadMagicCases(mutate(file,change),data.cards));
});
test('Magic validation rejects source, voice and book leakage and invented actors or knowledge',()=>{
 const file=p+'magic-use-register.json';
 for(const change of [x=>x.cases[0].bookId='tcg',x=>x.cases[0].gameAdmission='approved',x=>x.cases[0].evidenceVoices[0].knowledgeAdmission='granted',x=>x.cases[0].evidenceVoices[0].voice='omniscient fact',x=>x.cases[0].sourcePages.pop(),x=>x.cases[0].worldDossierIds.push('world-unknown'),x=>x.cases[0].participants[0].entityId='character-invented',x=>x.cases[0].participants[0].knowledgeAdmission='granted',x=>x.cases[0].evidenceVoices.pop(),x=>x.cases.shift()])assert.throws(()=>loadMagicCases(mutate(file,change),data.cards));
 for(const change of [c=>c.safeVisibleFromBook='tcg',c=>c.spoilerGate.visibleFromBook='tcg',c=>c.evidenceRefs[0].page++,c=>c.evidenceRefs[0].bookId='tcg',c=>c.evidenceRefs=[],c=>c.claimSummary='Unreviewed replacement'])assert.throws(()=>loadMagicCases(mutate(d+'canon_evidence_index_seed.json',x=>change(x.claims.find(c=>c.claimId===ledger.claimSourceMap[0].claimId))),data.cards));
});
