import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {books} from './bible-core.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
import {validateEditorialSequences} from './source-membership.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),d='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8'),json=p=>JSON.parse(read(p));
const facts=new Map(json(d+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c])),all=json(d+'book_event_timeline_seed.json').timeline;
test('B196-B205 claims retain source pages, attribution, dossier identity and conservative gates',()=>{
 const ledger=json(d+'production/b196-b205-evidence-review.json'),world=new Map(json(d+'production/world-catalog.json').entries.map(c=>[c.id,c])),admitted=new Set(json(d+'production/reader-claim-review.json').entries.map(e=>e.claimId));
 assert.deepEqual(ledger.batches,Array.from({length:10},(_,i)=>'B'+(196+i)));assert.equal(ledger.claimSourceMap.length,35);assert.equal(ledger.pages.length,45);
 assert.deepEqual(books.filter(b=>ledger.pages.some(p=>p.book===b)),['gotm','dhg','moi','hoc','mt','bh','tth']);
 for(const c of ledger.claimSourceMap){const fact=facts.get(c.claimId);assert.ok(fact);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(read(c.profileSource).includes(c.summary));assert.ok(world.get(c.entityId).claimIds.includes(c.claimId));assert.ok(c.sourcePages.every(p=>ledger.pages.some(e=>e.path===p)));assert.deepEqual(c.bookGates,books.filter(b=>fact.evidenceRefs.some(e=>e.bookId===b)));}
 assert.deepEqual(new Set(ledger.pages.map(p=>p.path)),new Set(ledger.claimSourceMap.flatMap(c=>c.sourcePages)));
});
test('selected Pale and Raraku flashbacks separate narration from chronological precedence',()=>{
 const selected=validateEditorialSequences(all,facts),current=selected.filter(e=>/^sequence-b(?:19[6-9]|200)$/.test(e.chronology.sequenceId));assert.equal(current.length,20);assert.equal(all.length,46);
 for(const b of ['gotm','dhg','moi','hoc','bh'])assert.equal(current.filter(e=>e.bookId===b).length,4);
 for(const e of current){assert.deepEqual(e.gameAdaptation,{status:'not-authored',unlocks:[],locked:[]});assert.equal(e.chronology.calendarYear,null);assert.equal(e.bookLore.summary,facts.get(e.linkedClaimIds[0]).claimSummary);}
 const event=id=>current.find(e=>e.eventId===id);
 assert.equal(event('event_b196_aftermath').chronology.narrativeOrder,1);assert.deepEqual(event('event_b196_aftermath').chronology.chronologicalAfterEventIds,['event_b196_withdrawal']);
 assert.deepEqual(event('event_b199_abandonment').chronology.chronologicalAfterEventIds,['event_b199_night_battle']);assert.equal(event('event_b199_night_battle').chronology.narrativeOrder,3);
});
test('chronological validation rejects cycles, self edges, duplicates and foreign sequence links',()=>{
 const invalid=(id,change,pattern)=>{const copy=structuredClone(all);change(copy.find(e=>e.eventId===id).chronology);assert.throws(()=>validateEditorialSequences(copy,facts),pattern);};
 invalid('event_b196_briefing',c=>c.chronologicalAfterEventIds=['event_b196_aftermath'],/Cyclic chronological predecessor/);
 invalid('event_b196_briefing',c=>c.chronologicalAfterEventIds=['event_b196_briefing'],/Invalid event predecessor/);
 invalid('event_b196_withdrawal',c=>c.chronologicalAfterEventIds=['event_b196_combat','event_b196_combat'],/Duplicate chronological predecessor/);
 invalid('event_b196_briefing',c=>c.chronologicalAfterEventIds=['event_b197_arrival'],/Invalid event predecessor/);
 invalid('event_b196_aftermath',c=>c.narrativeAfterEventId='event_b196_withdrawal',/Invalid narrative predecessor/);
 invalid('event_b196_briefing',c=>c.sequenceId='',/Invalid editorial chronology/);
});
test('B205 current inventory uses explicit snapshot labels and preserves dated inventories',()=>{
 const coverage=buildBookCoverage(read),prior=json(d+'production/book-coverage-after-b195.json'),ledger=json(d+'production/b196-b205-evidence-review.json');assert.deepEqual(coverage,json(d+'production/book-coverage-after-b205.json'));assert.equal(coverage.package,'B196-B205');
 for(const b of coverage.books){const text=renderBookCoverage(b,'B205');assert.equal(read(d+'production/coverage-'+b.book+'-after-b205.md'),text);assert.match(text,/Stav inventury B205/);assert.match(text,new RegExp('Tematický odkaz pochází z '+b.batch));assert.doesNotMatch(text,/\[Nová kapitola\]/);const expected=ledger.claimSourceMap.filter(c=>c.bookGates.includes(b.book));assert.deepEqual(new Set(b.claims.filter(c=>ledger.claimSourceMap.some(s=>s.claimId===c.id)).map(c=>c.id)),new Set(expected.map(c=>c.claimId)));assert.ok(prior.books.find(p=>p.book===b.book).claims.every(c=>b.claims.some(n=>n.id===c.id)));}
 for(const b of prior.books)assert.equal(read(d+'production/coverage-'+b.book+'-after-b195.md'),renderBookCoverage(b,'B195'));
 const q=json(d+'production/expansion-backlog.json');assert.equal(q.currentPackage,'B196-B205');assert.equal(q.wholeBibleComplete,false);assert.equal(q.batches.filter(b=>+b.batch.slice(1)>=196&&+b.batch.slice(1)<=205&&b.status==='completed-in-declared-scope').length,10);
});
