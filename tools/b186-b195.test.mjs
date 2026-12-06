import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {books} from './bible-core.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),d='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8'),json=p=>JSON.parse(read(p));
test('B186-B195 keeps all new claims tied to exact source pages, dossier text and conservative gates',()=>{
 const ledger=json(d+'production/b186-b195-evidence-review.json'),facts=new Map(json(d+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c])),world=new Map(json(d+'production/world-catalog.json').entries.map(c=>[c.id,c])),admitted=new Set(json(d+'production/reader-claim-review.json').entries.map(e=>e.claimId));
 assert.deepEqual(ledger.batches,Array.from({length:10},(_,i)=>'B'+(186+i)));assert.equal(ledger.claimSourceMap.length,30);assert.equal(ledger.pages.length,40);
 assert.deepEqual(books.filter(b=>ledger.pages.some(p=>p.book===b)),books);
 for(const c of ledger.claimSourceMap){const fact=facts.get(c.claimId);assert.ok(fact);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(read(c.profileSource).includes(c.summary));assert.ok(world.get(c.entityId).claimIds.includes(c.claimId));assert.ok(c.sourcePages.every(p=>ledger.pages.some(e=>e.path===p)));assert.deepEqual(c.bookGates,books.filter(b=>fact.evidenceRefs.some(e=>e.bookId===b)));}
 assert.deepEqual(new Set(ledger.pages.map(p=>p.path)),new Set(ledger.claimSourceMap.flatMap(c=>c.sourcePages)));
});
test('B195 inventories include each new dossier in its actual source book and preserve B185 as a historical snapshot',()=>{
 const coverage=buildBookCoverage(read),prior=json(d+'production/book-coverage-after-b185.json'),ledger=json(d+'production/b186-b195-evidence-review.json');assert.deepEqual(coverage,json(d+'production/book-coverage-after-b195.json'));assert.equal(coverage.package,'B186-B195');assert.equal(prior.package,'B166-B185');
 for(const b of coverage.books){assert.equal(read(d+'production/coverage-'+b.book+'-after-b195.md'),renderBookCoverage(b,'B195'));const dossiers=b.worldDossiers.filter(w=>ledger.domainSubjects.some(s=>s.id===w.id));assert.equal(dossiers.length,1);const claims=b.claims.filter(c=>ledger.claimSourceMap.some(s=>s.claimId===c.id));assert.equal(claims.length,3);assert.ok(prior.books.find(p=>p.book===b.book).claims.every(c=>b.claims.some(n=>n.id===c.id)));}
 for(const b of prior.books)assert.equal(read(d+'production/coverage-'+b.book+'-after-b185.md'),renderBookCoverage(b,'B185'));
 const q=json(d+'production/expansion-backlog.json');assert.equal(q.currentPackage,'B186-B195');assert.equal(q.wholeBibleComplete,false);assert.equal(q.batches.filter(b=>Number(b.batch.slice(1))>=186&&Number(b.batch.slice(1))<=195&&b.status==='completed-in-declared-scope').length,10);
});
