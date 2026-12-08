import {CURRENT} from './current-release.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {gunzipSync} from 'node:zlib';
import {loadMagicSystemAtlas,renderMagicSystemAtlas} from './magic-system-atlas.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),d='work/malazan_design/',p=d+'production/';
const read=f=>fs.readFileSync(path.join(root,f),'utf8'),json=f=>JSON.parse(read(f));
const data=JSON.parse(gunzipSync(Buffer.from(read('catalog/data.js').match(/window.BIBLE_PACKED = "([^"]+)"/)[1],'base64')));
const mutate=(file,fn)=>f=>{if(f!==file)return read(f);const x=json(file);fn(x);return JSON.stringify(x);};
test('Magic atlas integrates nine topics with source voices, all ten evidence books and no double-counted reused claim',()=>{
 const a=loadMagicSystemAtlas(read,data.cards),l=json(p+'b274-b283-evidence-review.json');assert.equal(a.entries.length,35);assert.equal(a.reused.length,1);assert.equal(new Set(a.entries.map(e=>e.dossierId)).size,9);assert.equal(l.pages.length,87);assert.equal(new Set(l.pages.map(p=>p.book)).size,10);
 assert.equal(read(d+'whole_bible_expansion_batch_283.md'),renderMagicSystemAtlas(a));assert.equal(data.manifest.magicSystemEntryCount,35);assert.equal(data.cards.length,CURRENT.counts.cards);
 const admitted=new Set(json(p+'reader-claim-review.json').entries.map(e=>e.claimId));for(const e of a.entries)assert.equal(admitted.has(e.claimId),false);
 for(const id of new Set(a.entries.map(e=>e.dossierId)))assert.ok(data.cards.find(c=>c.id===id).routes.some(r=>r.path===d+'whole_bible_expansion_batch_283.md'));
});
test('Magic atlas rejects upgrading hypotheses or invitations into results, personal skill or shared knowledge',()=>{
 const file=p+'magic-system-atlas.json';for(const change of [x=>x.entries.find(e=>e.result==='hypothesis').result='observed',x=>x.entries[0].knowledgeAdmission='everyone',x=>x.entries[0].repertoireAdmission='mastered',x=>x.entries[0].gameAdmission='approved',x=>x.entries[0].manaCost=10,x=>x.entries[0].bookId='tcg',x=>x.entries.pop(),x=>x.entries.push(x.entries[0]),x=>x.reusedClaimIds.push(x.entries[0].claimId)])assert.throws(()=>loadMagicSystemAtlas(mutate(file,change),data.cards));
});
test('Magic atlas fails closed on changed prose, wrong source pages, weakened gates and altered reused evidence',()=>{
 const id=json(p+'magic-system-atlas.json').entries[0].claimId;
 for(const change of [c=>c.claimSummary='Every mage can use every warren.',c=>c.evidenceRefs[0].page++,c=>c.evidenceRefs[0].bookId='tcg',c=>c.safeVisibleFromBook='dhg',c=>c.spoilerGate.visibleFromBook='dhg',c=>c.entityId='world-invented'])assert.throws(()=>loadMagicSystemAtlas(mutate(d+'canon_evidence_index_seed.json',x=>change(x.claims.find(c=>c.claimId===id))),data.cards));
 assert.throws(()=>loadMagicSystemAtlas(mutate(d+'canon_evidence_index_seed.json',x=>x.claims.find(c=>c.claimId==='expansion-b254-quell-prepared-denul').claimSummary='Quell casts High Denul independently.'),data.cards));
 const a=json(p+'magic-system-atlas.json').entries[0];assert.throws(()=>loadMagicSystemAtlas(f=>f===d+'whole_bible_expansion_batch_274.md'?read(f).replace(a.summary,'Unsupported replacement'):read(f),data.cards));
});
test('B283 coverage retains B273 history and admits each new claim only through its actual source book',()=>{
 const current=json(p+'book-coverage-after-b283.json'),live=buildBookCoverage(read);for(const b of current.books)assert.ok(b.claims.every(c=>live.books.find(n=>n.book===b.book).claims.some(v=>v.id===c.id)));const prior=json(p+'book-coverage-after-b273.json'),l=json(p+'b274-b283-evidence-review.json');assert.deepEqual(current,json(p+'book-coverage-after-b283.json'));assert.equal(current.package,'B274-B283');
 for(const b of current.books){assert.equal(read(p+'coverage-'+b.book+'-after-b283.md'),renderBookCoverage(b,'B283'));const old=prior.books.find(x=>x.book===b.book);assert.ok(old.claims.every(c=>b.claims.some(n=>n.id===c.id)));const added=b.claims.filter(c=>!old.claims.some(n=>n.id===c.id));assert.equal(added.length,l.claimSourceMap.filter(c=>c.bookGates.includes(b.book)).length);assert.equal(read(p+'coverage-'+b.book+'-after-b273.md'),renderBookCoverage(old,'B273'));}
 assert.ok(read('catalog/INDEX.md').includes('coverage-gotm-after-'+CURRENT.snapshot.toLowerCase()+'.md'));
});
test('The approved program advances exactly ten scopes without extending its total or changing the game pilot',()=>{
 const pr=json(p+'b264-b363-program.json'),rows=pr.blocks.flatMap(b=>b.batches),state=json(p+'CONTINUATION_STATE.json'),q=json(p+'expansion-backlog.json');assert.equal(rows.length,100);assert.equal(rows.filter(b=>b.status==='completed-in-declared-scope').length,CURRENT.program.completed);assert.equal(rows.filter(b=>b.status==='planned-not-started').length,CURRENT.program.planned);assert.equal(pr.nextBatch,CURRENT.nextBatch);assert.equal(state.currentBiblePackage,CURRENT.package);assert.equal(state.nextNewBibleBatch,CURRENT.nextBatch);assert.equal(state.wholeBibleComplete,false);assert.equal(state.reservedBatchRange.from,'B206');assert.equal(state.reservedBatchRange.to,'B233');assert.equal(q.knownContinuationPlanComplete,CURRENT.knownContinuationPlanComplete);assert.equal(q.currentPackage,CURRENT.package);
});
