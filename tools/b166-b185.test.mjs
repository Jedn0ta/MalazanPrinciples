import {CURRENT} from './current-release.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {books,parsePlaces} from './bible-core.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
import {resolvePlaceMembership,validateEditorialSequences} from './source-membership.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),d='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8'),json=p=>JSON.parse(read(p)),facts=new Map(json(d+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c]));
test('B166-B185 supplies twenty declared batches with source-bound claims and no automatic admission',()=>{
 const ledger=json(d+'production/b166-b185-evidence-review.json'),plan=json(d+'production/b166-b185-plan.json'),admitted=new Set(json(d+'production/reader-claim-review.json').entries.map(e=>e.claimId));
 assert.equal(plan.batches.length,20);assert.deepEqual(plan.batches.map(b=>b.batch),Array.from({length:20},(_,i)=>'B'+(166+i)));assert.ok(plan.batches.every(b=>b.status==='completed-in-declared-scope'));assert.equal(ledger.claimSourceMap.length,58);assert.equal(ledger.pages.length,120);assert.equal(ledger.domainSubjects.filter(t=>!t.integrationOnly).length,19);
 for(const c of ledger.claimSourceMap){const fact=facts.get(c.claimId);assert.ok(fact);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(read(c.profileSource).includes(c.summary));assert.ok(c.sourcePages.every(p=>ledger.pages.some(e=>e.path===p)));assert.deepEqual(c.bookGates,books.filter(b=>fact.evidenceRefs.some(e=>e.bookId===b)));}
});
test('five event sequences retain narrative order separately from proven chronological dependencies',()=>{
 const all=json(d+'book_event_timeline_seed.json').timeline,events=validateEditorialSequences(all,facts).filter(e=>/^sequence-b17[0-4]$/.test(e.chronology.sequenceId));assert.equal(events.length,15);
 for(const b of ['mt','rg','tth','dod','tcg'])assert.equal(events.filter(e=>e.bookId===b).length,3);
 for(const e of events)assert.deepEqual(e.gameAdaptation,{status:'not-authored',unlocks:[],locked:[]});
 assert.deepEqual(events.find(e=>e.eventId==='event_b171_spirit_death').chronology.chronologicalAfterEventIds,[]);assert.deepEqual(events.find(e=>e.eventId==='event_b172_gate').chronology.chronologicalAfterEventIds,[]);
 assert.deepEqual(events.find(e=>e.eventId==='event_b173_shore').chronology.chronologicalAfterEventIds,['event_b173_city']);
 const cyclic=structuredClone(all);cyclic.find(e=>e.eventId==='event_b173_departure').chronology.chronologicalAfterEventIds=['event_b173_shore'];assert.throws(()=>validateEditorialSequences(cyclic,facts),/predecessor/);
 const wrongBook=structuredClone(all);wrongBook.find(e=>e.eventId==='event_b174_plan').bookId='gotm';assert.throws(()=>validateEditorialSequences(wrongBook,facts),/event evidence/);
});
test('place membership requires exact subject and evidence book, not a visibility gate',()=>{
 const entries=json(d+'production/place-source-membership.json').entries,places=parsePlaces(read(d+'places_geography_canon_bible.md')),resolved=resolvePlaceMembership(entries,places,facts,books);assert.equal(resolved.size,entries.length);assert.equal(entries.filter(e=>!e.reviewedBindings).length,14);assert.deepEqual(resolved.get('place-assail-north-assail').sourceBooks,['moi']);assert.match(resolved.get('place-assail-north-assail').scope,/North Assail.*unverified/);
 const wrong=structuredClone(entries);wrong[0].claimIds=[entries[1].claimIds[0]];assert.throws(()=>resolvePlaceMembership(wrong,places,facts,books),/place evidence/);
 const noSource=new Map(facts),first=entries[0].claimIds[0];noSource.set(first,{...facts.get(first),evidenceRefs:[],safeVisibleFromBook:'gotm'});assert.throws(()=>resolvePlaceMembership(entries,places,noSource,books),/place evidence/);
});
test('seven culture profiles disclose exactly the newly reviewed supplements',()=>{
 const ps=json(d+'ecology_life_culture_registry_seed.json').peopleCultureProfiles.filter(p=>p.evidenceScope),coverage=buildBookCoverage(read);assert.equal(ps.length,7);
 for(const p of ps){assert.equal(p.evidenceClaimIds.length,3);assert.deepEqual(p.bookLore.reviewedSupplement.map(s=>s.claimId),p.evidenceClaimIds);assert.match(p.evidenceScope.scope,/not re-certified/);const records=coverage.books.flatMap(b=>b.structuredRecords).filter(r=>r.id===p.profileId);assert.ok(records.length);assert.ok(records.every(r=>r.summary===p.bookLore.reviewedSupplement.map(s=>s.summary).join(' ')));}
});
test('B185 inventories are reproducible and close the declared integration gaps without claiming novel-wide completeness',()=>{
 const coverage=json(d+'production/book-coverage-after-b185.json'); // Frozen historical snapshot.
assert.equal(coverage.package,'B166-B185');assert.equal(coverage.unassigned.profiles.length,0);assert.equal(coverage.unassigned.places.length,0);
 for(const b of coverage.books){assert.equal(read(d+'production/coverage-'+b.book+'-after-b185.md'),renderBookCoverage(b));assert.equal(b.gaps.filter(g=>/timeline-seed-absent|unassigned-profile-anchors/.test(g.id)).length,0);}
 const q=json(d+'production/expansion-backlog.json');assert.equal(q.nextPackage,CURRENT.nextPackage);assert.equal(q.wholeBibleComplete,false);assert.equal(q.batches.filter(b=>/^B1(?:6[6-9]|[78]\d)$/.test(b.batch)&&+b.batch.slice(1)<=185&&b.status==='completed-in-declared-scope').length,20);
});
