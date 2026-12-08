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
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),dir='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8'),json=p=>JSON.parse(read(p));
const packed={window:{}};vm.runInNewContext(read('catalog/data.js'),packed);const data=JSON.parse(gunzipSync(Buffer.from(packed.window.BIBLE_PACKED,'base64'))),card=id=>data.cards.find(c=>c.id===id);
test('B141-B150 evidence routes preserve attribution and keep new facts outside approved reader pools',()=>{
 const ledger=json(dir+'production/b141-b150-evidence-review.json'),facts=json(dir+'canon_evidence_index_seed.json').claims,admitted=new Set(json(dir+'production/reader-claim-review.json').entries.map(e=>e.claimId));
 assert.equal(ledger.domainSubjects.length,55);assert.equal(ledger.claimSourceMap.length,79);assert.equal(ledger.pages.length,224);assert.equal(new Set(ledger.pages.map(p=>p.path)).size,224);
 for(const c of ledger.claimSourceMap){const fact=facts.find(f=>f.claimId===c.claimId);assert.ok(fact,c.claimId);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(read(c.profileSource).includes(c.summary));assert.ok(c.sourcePages.every(p=>ledger.pages.some(e=>e.path===p)));assert.deepEqual(c.bookGates,books.filter(b=>fact.evidenceRefs.some(e=>e.bookId===b)));}
 const routes=json(dir+'production/character-body-routes.json').entries.filter(r=>/^B14[2468]$|^B150$/.test(r.batch));assert.equal(routes.length,49);for(const r of routes){assert.equal(card(r.id).bodyKind,'summary');assert.equal(card(r.id).bodySource,r.source);}
 assert.equal(data.manifest.characterCount,CURRENT.counts.characterCount);assert.equal(data.manifest.readableCharacterViews,CURRENT.counts.readableCharacterViews);assert.equal(data.manifest.summaryCharacterViews,CURRENT.counts.summaryCharacterViews);assert.equal(data.manifest.worldCount,CURRENT.counts.worldCount);assert.equal(data.manifest.worldRelationshipCount,CURRENT.counts.worldRelationshipCount);assert.equal(data.cards.length,CURRENT.counts.cards);
});
test('former-name reconciliation preserves provenance and does not reverse the existing Queen of Dreams alias',()=>{
 const census=json(dir+'named_character_census.json');assert.equal(census.records.length,1600);assert.equal(census.summary.identityAliasesLinked,102);
 const a=census.records.find(r=>r.characterId==='tenag_ilbaie');assert.equal(a.disposition,'alias');assert.equal(a.canonicalCharacterId,'haran_alle');assert.equal(a.preB141Evidence.disposition,'named-character');assert.deepEqual(a.sourceAnchors,a.preB141Evidence.sourceAnchors);assert.deepEqual(a.directContextAnchors,a.preB141Evidence.directContextAnchors);
 assert.equal(card('character-tenag-ilbaie'),undefined);const r=data.redirects.find(r=>r.from==='character-tenag-ilbaie');assert.equal(r.to,'character-haran-alle');assert.equal(r.revealBook,'hoc');assert.equal(card(r.to).bodySource,dir+'character_tier4_summary_batch_43.md');
 assert.equal(census.records.find(r=>r.characterId==='queen_of_dreams').canonicalCharacterId,'t_riss');assert.equal(census.records.find(r=>r.characterId==='t_riss').disposition,'named-character');assert.ok(card('character-t-riss').body);assert.ok(card('character-halad-the-giant'));
});
test('common-word search matches and unseen individual outcomes do not become false biography',()=>{
 const census=json(dir+'named_character_census.json').records;
 for(const [id,book] of [['straw','moi'],['stump','moi'],['stumpy','moi'],['sty','moi'],['the_captain','tth'],['the_unwelcome','dhg'],['thews','dod']])assert.deepEqual(census.find(r=>r.characterId===id).locallyAttestedBooks,[book]);
 assert.match(card('character-sturtho').body,/without directly showing an individual killing/);assert.match(card('character-trissin').body,/illusion work/);assert.match(card('character-trissin').body,/distinct|conflate/);
 assert.match(card('character-torahaval-delat').body,/not completed healing/);assert.match(card('character-thyrss').body,/does not show her later recovery/);
 assert.match(card('character-t-ber-tendara').body,/as his two brothers/);assert.match(card('character-t-ber-tendara').body,/sister; she is not Han/);
 assert.equal(census.find(r=>r.characterId==='tharav_the_hidden').entityType,'named-commercial-list-persona');assert.ok(card('character-tharav-the-hidden').issues.some(i=>i.id==='tharav-hidden-list-persona'));
 assert.match(card('world-ragstopper-malaz-arrival').body,/do not narrate the final sinking/);assert.match(card('world-caravan-ford-local-route').body,/does not name the river/);assert.match(card('world-tehol-collapse-execution').body,/not that all reforms are implemented/);
});
test('dated historical precedent and contemporary ambush remain separately evidenced events',()=>{
 const registry=json(dir+'production/historical-event-register.json'),old=registry.events.find(e=>e.eventId==='historical-dassem-night-raids-1147'),later=registry.events.find(e=>e.eventId==='tavore-night-ambush-marines');
 assert.equal(registry.events.length,4);assert.equal(old.chronology.calendarYear,1147);assert.equal(later.chronology.calendarYear,null);assert.equal(old.chronology.contextsAreSeparateEvents,true);assert.equal(later.chronology.contextsAreSeparateEvents,true);assert.equal(old.claimIds.some(id=>later.claimIds.includes(id)),false);
 const coverage=buildBookCoverage(read);for(const e of [old,later]){assert.ok(coverage.books.find(b=>b.book==='hoc').structuredRecords.some(r=>r.id===e.eventId));assert.equal(coverage.books.filter(b=>b.structuredRecords.some(r=>r.id===e.eventId)).length,1);}
 const bad=structuredClone(registry);bad.events[1].bookId='gotm';assert.throws(()=>buildBookCoverage(p=>p===dir+'production/historical-event-register.json'?JSON.stringify(bad):read(p)),/Unresolved historical event evidence/);
});
test('B150 inventory reproduces all books and queues exactly the 44 remaining summary gaps',()=>{
 const o=json(dir+'production/book-coverage-after-b150.json'); // Frozen historical snapshot.
assert.equal(o.package,'B141-B150');assert.deepEqual(o.books.map(b=>b.book),books);for(const b of o.books)assert.equal(read(dir+'production/coverage-'+b.book+'-after-b150.md'),renderBookCoverage(b,'B150'));
 const gaps=json(dir+'production/coverage-character-gaps-after-b150.json');assert.equal(gaps.total,44);assert.equal(gaps.resolved.length,50);assert.equal(gaps.newSummaries,49);assert.equal(gaps.identityMerges,1);assert.equal(gaps.records.some(r=>gaps.resolved.some(x=>x.characterId===r.characterId)),false);
 const backlog=json(dir+'production/expansion-backlog.json');assert.equal(backlog.nextPackage,CURRENT.nextPackage);assert.equal(backlog.wholeBibleComplete,false);assert.equal(backlog.worldFollowups.length,0);const next=backlog.batches.filter(b=>Number(b.batch.slice(1))>=151&&Number(b.batch.slice(1))<=160);assert.equal(next.length,10);assert.deepEqual(next.flatMap(b=>b.characterIds||[]),gaps.records.map(r=>r.characterId));assert.equal(new Set(next.flatMap(b=>b.characterIds||[])).size,44);
});
