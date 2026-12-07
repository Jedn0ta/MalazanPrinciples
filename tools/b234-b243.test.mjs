import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {books} from './bible-core.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),d='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8'),json=p=>JSON.parse(read(p));
const ledger=json(d+'production/b234-b243-evidence-review.json'),facts=new Map(json(d+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c]));
test('B234-B243 binds every published statement to its exact dossier and source pages',()=>{
 assert.deepEqual(ledger.batches,Array.from({length:10},(_,i)=>'B'+(234+i)));assert.equal(ledger.claimSourceMap.length,31);assert.equal(ledger.pages.length,34);assert.equal(ledger.reviewedPageCount,ledger.pages.length);
 assert.deepEqual(books.filter(b=>ledger.pages.some(p=>p.book===b)),books);
 const world=new Map(json(d+'production/world-catalog.json').entries.map(e=>[e.id,e])),admitted=new Set(json(d+'production/reader-claim-review.json').entries.map(e=>e.claimId));
 for(const c of ledger.claimSourceMap){const fact=facts.get(c.claimId);assert.ok(fact,c.claimId);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(read(c.profileSource).includes(c.summary));assert.ok(world.get(c.entityId).claimIds.includes(c.claimId));assert.ok(c.sourcePages.every(p=>ledger.pages.some(e=>e.path===p)));assert.deepEqual(c.bookGates,books.filter(b=>fact.evidenceRefs.some(e=>e.bookId===b)));}
 assert.deepEqual(new Set(ledger.pages.map(p=>p.path)),new Set(ledger.claimSourceMap.flatMap(c=>c.sourcePages)));
 for(const p of ledger.pages)assert.match(p.sha256,/^[a-f0-9]{64}$/);
});
test('B243 inventories include old evidence and resolve the current thematic dossier for each book',()=>{
 const current=buildBookCoverage(read),prior=json(d+'production/book-coverage-after-b205.json'),world=new Map(json(d+'production/world-catalog.json').entries.map(e=>[e.id,e]));
 assert.deepEqual(current,json(d+'production/book-coverage-after-b243.json'));assert.equal(current.package,'B234-B243');assert.equal(current.asOf,'2026-12-07');
 for(const b of current.books){assert.equal(read(d+'production/coverage-'+b.book+'-after-b243.md'),renderBookCoverage(b,'B243'));assert.equal(world.get(b.dossierId).source,b.dossierSource);assert.ok(prior.books.find(p=>p.book===b.book).claims.every(c=>b.claims.some(n=>n.id===c.id)));const expected=ledger.claimSourceMap.filter(c=>c.bookGates.includes(b.book));assert.deepEqual(new Set(b.claims.filter(c=>ledger.claimSourceMap.some(s=>s.claimId===c.id)).map(c=>c.id)),new Set(expected.map(c=>c.claimId)));}
 for(const b of prior.books)assert.equal(read(d+'production/coverage-'+b.book+'-after-b205.md'),renderBookCoverage(b,'B205'));
});
test('B243 relationships retain evidence voice and do not imply completion of the separate game pilot',()=>{
 const graph=json(d+'production/world-relationships.json').relations,worldIds=new Set(ledger.claimSourceMap.map(c=>c.entityId));
 const relations=graph.filter(r=>worldIds.has(r.from));assert.equal(relations.length,10);
 for(const r of relations){const claims=r.claimIds.map(id=>facts.get(id));assert.ok(claims.every(c=>c.entityId===r.from));assert.equal(r.visibleFromBook,books[Math.max(...claims.map(c=>books.indexOf(c.safeVisibleFromBook)))]);assert.equal(r.voice,ledger.claimSourceMap.find(c=>c.claimId===r.claimIds[0]).evidenceType);}
 const q=json(d+'production/expansion-backlog.json');assert.equal(q.currentPackage,'B234-B243');assert.equal(q.wholeBibleComplete,false);assert.equal(q.batches.filter(b=>ledger.batches.includes(b.batch)&&b.status==='completed-in-declared-scope').length,10);assert.match(q.numberingNote,/B206-B233/);assert.match(q.numberingNote,/does not assert their completion or publication/);
});
