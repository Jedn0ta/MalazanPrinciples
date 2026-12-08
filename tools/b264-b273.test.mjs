import {CURRENT} from './current-release.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {gunzipSync} from 'node:zlib';
import {loadDarujhistanAtlas,renderDarujhistanAtlas} from './darujhistan-atlas.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),d='work/malazan_design/',p=d+'production/';
const read=f=>fs.readFileSync(path.join(root,f),'utf8'),json=f=>JSON.parse(read(f));
const data=JSON.parse(gunzipSync(Buffer.from(read('catalog/data.js').match(/window.BIBLE_PACKED = "([^"]+)"/)[1],'base64')));
const mutate=(file,fn)=>f=>{if(f!==file)return read(f);const x=json(file);fn(x);return JSON.stringify(x);};
test('Darujhistan atlas retains source and book boundaries and an actual connected local escape',()=>{
 const a=loadDarujhistanAtlas(read,data.cards),l=json(p+'b264-b273-evidence-review.json');
 assert.equal(a.observations.length,46);assert.equal(l.pages.length,50);assert.equal(l.contextExclusions.length,1);assert.equal(a.relations.length,29);assert.equal(a.nodes.length,44);
 assert.equal(read(d+'whole_bible_expansion_batch_273.md'),renderDarujhistanAtlas(a));
 assert.deepEqual(a.states.map(s=>s.bookId),['gotm','moi','tth','tth']);
 assert.equal(a.routes[0].relationIds.length,7);
 const admitted=new Set(json(p+'reader-claim-review.json').entries.map(e=>e.claimId));for(const o of a.observations)assert.equal(admitted.has(o.claimId),false);
 for(const id of ['place-darujhistan',...new Set(a.observations.map(o=>o.dossierId))])assert.ok(data.cards.find(c=>c.id===id).routes.some(r=>r.path===d+'whole_bible_expansion_batch_273.md'));
});
test('Darujhistan validation rejects invented coordinates, altered topology, route discontinuity and state leakage',()=>{
 const file=p+'darujhistan-textual-atlas.json';
 for(const change of [x=>x.nodes[0].coordinates=[0,0],x=>x.relations[0].to='daru-invented',x=>x.relations[6].bookId='gotm',x=>x.routes[0].relationIds.reverse(),x=>x.states[2].bookId='gotm',x=>x.gameAdmission='approved',x=>x.observations[0].summary='A surveyed rectangular city.',x=>x.observations.pop(),x=>x.tileSize=5,x=>x.observations[0].knowledgeAdmission='everyone'])assert.throws(()=>loadDarujhistanAtlas(mutate(file,change),data.cards));
});
test('Darujhistan evidence cannot drift independently of reviewed prose, page, or book',()=>{
 const id=json(p+'b264-b273-evidence-review.json').claimSourceMap[0].claimId;
 for(const change of [c=>c.evidenceRefs[0].page++,c=>c.evidenceRefs[0].bookId='tth',c=>c.safeVisibleFromBook='tth',c=>c.claimSummary='Unreviewed replacement',c=>c.evidenceRefs.pop()])assert.throws(()=>loadDarujhistanAtlas(mutate(d+'canon_evidence_index_seed.json',x=>change(x.claims.find(c=>c.claimId===id))),data.cards));
});
test('B273 historical inventory retains frozen earlier snapshots and accounts for new content only in its three books',()=>{
 const current=json(p+'book-coverage-after-b273.json'),live=buildBookCoverage(read);assert.equal(current.package,'B264-B273');for(const b of current.books)assert.ok(b.claims.every(c=>live.books.find(n=>n.book===b.book).claims.some(v=>v.id===c.id)));
 const prior=json(p+'book-coverage-after-b263.json'),ledger=json(p+'b264-b273-evidence-review.json');
 for(const b of current.books){assert.equal(read(p+'coverage-'+b.book+'-after-b273.md'),renderBookCoverage(b,'B273'));const old=prior.books.find(x=>x.book===b.book);assert.ok(old.claims.every(c=>b.claims.some(n=>n.id===c.id)));const added=b.claims.filter(c=>!old.claims.some(v=>v.id===c.id));assert.equal(added.length,ledger.claimSourceMap.filter(c=>c.bookGates.includes(b.book)).length);}
 for(const b of prior.books)assert.equal(read(p+'coverage-'+b.book+'-after-b263.md'),renderBookCoverage(b,'B263'));
});
test('Approved program keeps Darujhistan first, fifty scopes unstarted, and game-pilot numbering reserved',()=>{
 const pr=json(p+'b264-b363-program.json'),rows=pr.blocks.flatMap(b=>b.batches),q=json(p+'expansion-backlog.json'),state=json(p+'CONTINUATION_STATE.json');
 assert.equal(rows.length,100);assert.deepEqual(rows.map(b=>b.batch),Array.from({length:100},(_,i)=>'B'+(264+i)));assert.equal(rows.filter(b=>b.status==='planned-not-started').length,CURRENT.program.planned);assert.equal(pr.completedBatches,CURRENT.program.completed);assert.equal(pr.nextBatch,CURRENT.nextBatch);assert.equal(q.knownContinuationPlanComplete,CURRENT.knownContinuationPlanComplete);assert.equal(state.wholeBibleComplete,false);assert.equal(state.currentBiblePackage,CURRENT.package);assert.equal(state.reservedBatchRange.to,'B233');
});
