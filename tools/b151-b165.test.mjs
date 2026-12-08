import {CURRENT} from './current-release.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import vm from 'node:vm';
import {gunzipSync} from 'node:zlib';
import {books} from './bible-core.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),d='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8'),json=p=>JSON.parse(read(p));
const packed={window:{}};vm.runInNewContext(read('catalog/data.js'),packed);const data=JSON.parse(gunzipSync(Buffer.from(packed.window.BIBLE_PACKED,'base64'))),card=id=>data.cards.find(c=>c.id===id);
test('B151-B165 closes every previously missing accepted record without admitting editorial claims into game pools',()=>{
 const ledger=json(d+'production/b151-b165-evidence-review.json'),facts=json(d+'canon_evidence_index_seed.json').claims,admitted=new Set(json(d+'production/reader-claim-review.json').entries.map(e=>e.claimId));
 assert.equal(ledger.domainSubjects.length,54);assert.equal(ledger.claimSourceMap.length,72);assert.equal(ledger.pages.length,200);
 for(const c of ledger.claimSourceMap){const fact=facts.find(f=>f.claimId===c.claimId);assert.ok(fact,c.claimId);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(read(c.profileSource).includes(c.summary));assert.ok(c.sourcePages.every(p=>ledger.pages.some(e=>e.path===p)));assert.deepEqual(c.bookGates,books.filter(b=>fact.evidenceRefs.some(e=>e.bookId===b)));}
 const before=json(d+'production/coverage-character-gaps-after-b150.json').records,after=json(d+'production/coverage-character-gaps-after-b165.json');assert.equal(after.total,0);assert.equal(after.newSummaries,41);assert.equal(after.identityMerges,3);assert.deepEqual(new Set(after.resolved.map(r=>r.characterId)),new Set(before.map(r=>r.characterId)));
 assert.equal(data.manifest.characterCount,CURRENT.counts.characterCount);assert.equal(data.manifest.readableCharacterViews,CURRENT.counts.readableCharacterViews);assert.equal(data.manifest.summaryCharacterViews,CURRENT.counts.summaryCharacterViews);assert.equal(data.manifest.worldCount,CURRENT.counts.worldCount);assert.equal(data.manifest.worldRelationshipCount,CURRENT.counts.worldRelationshipCount);assert.equal(data.cards.length,CURRENT.counts.cards);
 assert.ok(data.cards.filter(c=>c.kind==='character').every(c=>c.body));
});
test('three continuous identity chains retain the original evidence and canonical bodies',()=>{
 const census=json(d+'named_character_census.json');assert.equal(census.records.length,1600);assert.equal(census.summary.identityAliasesLinked,102);
 for(const [a,b,gate] of [['uruth_sengar','uruth','mt'],['dead_ash_tree','ber_ok','hoc'],['twit','sunrise','dod']]){const alias=census.records.find(r=>r.characterId===a),canonical=census.records.find(r=>r.characterId===b);assert.equal(alias.disposition,'alias');assert.equal(alias.canonicalCharacterId,b);assert.equal(alias.preB151Evidence.disposition,'named-character');assert.deepEqual(alias.sourceAnchors,alias.preB151Evidence.sourceAnchors);assert.deepEqual(alias.directContextAnchors,alias.preB151Evidence.directContextAnchors);const redirect=data.redirects.find(r=>r.name===alias.displayName);assert.ok(redirect);assert.equal(redirect.revealBook,gate);assert.equal(card(redirect.from),undefined);assert.equal(card(redirect.to).name,canonical.displayName);assert.ok(card(redirect.to).body);}
});
test('proven outcomes do not turn hypotheses, jokes or imagined actions into facts',()=>{
 assert.match(card('character-white-haired-empress').body,/withdraws.*Cockroach Kings/);assert.match(card('character-yelk').body,/hypothetical plan/);assert.match(card('character-zechan-throw').body,/illusion/);assert.match(card('character-ventrala').body,/spares him/);assert.match(card('character-yedin').body,/kills Yedin/);
 assert.match(card('world-nemil-resupply-catal-crossing').body,/begun but interrupted/);assert.match(card('world-ragstopper-drowned-rat-continuity').body,/going down/);assert.match(card('world-ragstopper-drowned-rat-continuity').body,/does not establish salvage/);assert.match(card('world-shake-postbattle-offices').body,/does not establish a permanent refugee settlement/);assert.match(card('world-tehol-government-concrete-changes').body,/not support a blanket claim/);
 const census=json(d+'named_character_census.json').records;assert.deepEqual(census.find(r=>r.characterId==='turble').locallyAttestedBooks,['mt']);assert.deepEqual(census.find(r=>r.characterId==='coop').locallyAttestedBooks,['bh']);assert.equal(census.find(r=>r.characterId==='zorala_snicker').entityType,'in-world-literary-persona');
});
test('the historical-register continuation uses its real source book, not its queue label',()=>{
 const e=json(d+'production/historical-event-register.json').events.find(e=>e.eventId==='historical-bayen-eckar');assert.equal(e.bookId,'bh');assert.equal(e.chronology.calendarYear,null);const coverage=buildBookCoverage(read);assert.deepEqual(coverage.books.filter(b=>b.structuredRecords.some(r=>r.id===e.eventId)).map(b=>b.book),['bh']);
});
test('B165 inventories are reproducible and no new batch is silently queued after the authorized package',()=>{
 const o=json(d+'production/book-coverage-after-b165.json'); // Frozen historical snapshot.
assert.equal(o.package,'B151-B165');assert.deepEqual(o.books.map(b=>b.book),books);for(const b of o.books)assert.equal(read(d+'production/coverage-'+b.book+'-after-b165.md'),renderBookCoverage(b,'B165'));
 const q=json(d+'production/expansion-backlog.json');assert.equal(q.nextPackage,CURRENT.nextPackage);assert.equal(q.worldFollowups.length,0);assert.equal(q.knownContinuationPlanComplete,CURRENT.knownContinuationPlanComplete);assert.equal(q.wholeBibleComplete,false);assert.equal(q.completedWorldFollowups.length,10);assert.equal(q.batches.filter(b=>['next','queued'].includes(b.status)).length,0);assert.equal(q.batches.filter(b=>Number(b.batch.slice(1))>=151&&Number(b.batch.slice(1))<=165&&b.status==='completed-in-declared-scope').length,15);
});
