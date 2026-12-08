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
test('B121-B130 evidence survives catalog integration without reader admission',()=>{
 const ledger=json(dir+'production/b121-b130-evidence-review.json'),facts=json(dir+'canon_evidence_index_seed.json').claims,admitted=new Set(json(dir+'production/reader-claim-review.json').entries.map(e=>e.claimId));
 assert.equal(ledger.domainSubjects.length,55);assert.equal(ledger.claimSourceMap.length,83);assert.equal(ledger.reviewedPageCount,192);assert.equal(new Set(ledger.pages.map(p=>p.path)).size,192);
 for(const p of ledger.pages){assert.match(p.sha256,/^[a-f0-9]{64}$/);assert.equal(p.verification,'complete-cache-page-read-and-corpus-match');}
 for(const c of ledger.claimSourceMap){const fact=facts.find(f=>f.claimId===c.claimId);assert.ok(fact,c.claimId);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(read(c.profileSource).includes(c.summary));assert.ok(c.sourcePages.every(p=>ledger.pages.some(e=>e.path===p)));assert.deepEqual(c.bookGates,books.filter(b=>fact.evidenceRefs.some(e=>e.bookId===b)));}
 const routes=json(dir+'production/character-body-routes.json').entries.filter(r=>Number(r.batch.slice(1))>=121&&Number(r.batch.slice(1))<=130);assert.equal(routes.length,49);for(const r of routes){assert.equal(card(r.id).bodyKind,'summary');assert.equal(card(r.id).bodySource,r.source);}
 const m=data.manifest;assert.equal(m.characterCount,CURRENT.counts.characterCount);assert.equal(m.readableCharacterViews,CURRENT.counts.readableCharacterViews);assert.equal(m.summaryCharacterViews,CURRENT.counts.summaryCharacterViews);assert.equal(m.substantiveCharacterViews,CURRENT.counts.substantiveCharacterViews);assert.equal(m.boundedCharacterNotes,CURRENT.counts.boundedCharacterNotes);assert.equal(m.worldCount,CURRENT.counts.worldCount);assert.equal(m.worldRelationshipCount,CURRENT.counts.worldRelationshipCount);assert.equal(m.sceneRecordCount,CURRENT.counts.sceneRecordCount);assert.equal(data.cards.length,CURRENT.counts.cards);
});
test('Rath K rul redirect preserves provenance and the existing K rul profile',()=>{
 const census=json(dir+'named_character_census.json'),alias=census.records.find(r=>r.characterId==='rath_k_rul');
 assert.equal(census.records.length,1600);assert.equal(census.summary.verifiedNamedCharacters,1260);assert.equal(census.records.filter(r=>r.disposition==='alias').length,102);assert.equal(alias.disposition,'alias');assert.equal(alias.canonicalCharacterId,'k_rul');assert.equal(alias.preB124Evidence.disposition,'named-character');assert.deepEqual(alias.sourceAnchors,alias.preB124Evidence.sourceAnchors);assert.deepEqual(alias.directContextAnchors,alias.preB124Evidence.directContextAnchors);
 assert.equal(card('character-rath-k-rul'),undefined);assert.ok(card('character-k-rul').retiredCardIds.includes('character-rath-k-rul'));assert.equal(card('character-k-rul').bodyKind,'profile');assert.equal(card('character-k-rul').bodySource,dir+'character_tier2_dossier_batch_13.md');
 const redirect=data.redirects.find(r=>r.from==='character-rath-k-rul');assert.equal(redirect.to,'character-k-rul');assert.equal(redirect.revealBook,'moi');
 for(const id of ['rath-oponn','rath-togg','rath-d-rek','rath-dessembrae','rath-fanderay'])assert.equal(card('character-'+id).bodyKind,'summary');
 const gaps=json(dir+'production/coverage-character-gaps-after-b130.json');assert.equal(gaps.total,144);assert.equal(gaps.records.length,144);assert.equal(gaps.resolved.length,50);assert.equal(gaps.resolved.filter(r=>r.resolution==='bounded-summary').length,49);assert.equal(gaps.resolved.filter(r=>r.resolution==='alias-to-k-rul').length,1);assert.equal(gaps.records.some(r=>gaps.resolved.some(x=>x.characterId===r.characterId)),false);
});
const ledgerForRecovery=()=>json(dir+'production/b121-b130-evidence-review.json');

test('qualified identities and separate actors remain visible in editorial cards',()=>{
 const census=json(dir+'named_character_census.json').records;
 assert.equal(census.find(r=>r.characterId==='puryst_rott').entityType,'named-commercial-list-persona');assert.ok(card('character-puryst-rott').issues.some(i=>i.id==='puryst-rott-list-persona'));
 assert.equal(census.find(r=>r.characterId==='pomolo_paltry_the_sly').entityType,'named-in-world-literary-character');
 assert.deepEqual(census.find(r=>r.characterId==='prince_k_azz_d_avore').locallyAttestedBooks,['gotm','dhg','moi','rg','tth']);
 assert.ok(card('character-ravyd-lim').issues.some(i=>i.id==='ravyd-lim-uncertain-victim'));
 assert.match(card('character-rath-togg').body,/gasps when Coll stands in K'rul's path/);assert.doesNotMatch(card('character-rath-togg').body,/responds to the discussion of the Mhybe as Knight/);assert.ok(ledgerForRecovery().claimSourceMap.find(c=>c.claimId==='expansion-b126-rath-togg-summary').sourcePages.some(p=>p.endsWith('/p1045.txt')));assert.match(card('character-pralit-peff').body,/local entries were real/);
 assert.match(card('character-s-ren-tahl').body,/former owner, not simply its name/);assert.match(card('character-reborid').body,/to Heboric's house/);
 assert.match(card('character-rethal').body,/Badar who throws the spear/);assert.match(card('character-saur-bathrada').body,/Trull then kills Saur/);
 assert.match(card('character-scamper').body,/does not settle whether he survives/);assert.match(card('character-sagant').body,/do not individually identify Sagant's corpse/);
 assert.match(card('character-rynthan').body,/Beak's stated equivalence/);assert.equal(card('character-serkanos'),undefined);assert.equal(data.redirects.find(r=>r.from==='character-serkanos').to,'character-rynthan');assert.ok(card('character-sarkanos'));assert.equal(data.redirects.some(r=>r.from==='character-sarkanos'),false);
});
test('Ibilar event keeps separate contexts and rejects unsupported evidence membership',()=>{
 const registry=json(dir+'production/historical-event-register.json'),e=registry.events.find(e=>e.eventId==='historical-ibilar-engagement');
 assert.equal(e.chronology.calendarYear,null);assert.deepEqual(e.chronology.orderedContexts,['historical-ibilar-engagement','tavore-childhood-reconstruction','shaik-raraku-planning']);assert.equal(e.chronology.contextsAreSeparateEvents,true);assert.match(e.priorEvidenceSource,/batch_107/);
 const o=buildBookCoverage(read),entry=o.books.find(b=>b.book==='hoc').structuredRecords.find(r=>r.id===e.eventId);assert.deepEqual(entry.chronology,e.chronology);assert.deepEqual(entry.claimIds,e.claimIds);assert.equal(o.books.filter(b=>b.structuredRecords.some(r=>r.id===e.eventId)).length,1);
 const broken=structuredClone(registry);broken.events[0].bookId='gotm';assert.throws(()=>buildBookCoverage(p=>p===dir+'production/historical-event-register.json'?JSON.stringify(broken):read(p)),/Unresolved historical event evidence/);
 const missing=structuredClone(registry);missing.events[0].claimIds=['nonexistent'];assert.throws(()=>buildBookCoverage(p=>p===dir+'production/historical-event-register.json'?JSON.stringify(missing):read(p)),/Unresolved historical event evidence/);
});
test('B130 historical inventories render all ten books and retain bounded continuation work',()=>{
 const o=json(dir+'production/book-coverage-after-b130.json'); // Frozen historical snapshot; current generation tested in B141-B150.
 assert.equal(o.package,'B121-B130');assert.deepEqual(o.books.map(b=>b.book),books);
 for(const b of o.books){assert.equal(b.counts.length,9);assert.ok(b.gaps.length);assert.equal(read(dir+'production/coverage-'+b.book+'-after-b130.md'),renderBookCoverage(b,'B130'));assert.ok(b.worldDossiers.some(d=>d.id===b.dossierId));}
 assert.ok(o.books.find(b=>b.book==='moi').followups.some(f=>/precise identity/.test(f.description)));
 const backlog=json(dir+'production/expansion-backlog.json');assert.equal(backlog.nextPackage,CURRENT.nextPackage);assert.equal(backlog.wholeBibleComplete,false);assert.equal(backlog.batches.filter(b=>Number(b.batch.slice(1))>=121&&Number(b.batch.slice(1))<=130).every(b=>b.status==='completed-in-declared-scope'),true);assert.equal(backlog.worldFollowups.length,0);
 assert.match(card('world-ragstopper-pirate-command').body,/Salk Elan kills the remaining bodyguard/);assert.match(card('world-letherii-share-outcomes').body,/hold another twenty/);assert.match(card('world-fete-duel-outcome').body,/does not show the act of suicide/);
});
