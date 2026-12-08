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
test('B111-B120 evidence agrees with prose and central claims without reader admission',()=>{
 const ledger=json(dir+'production/b111-b120-evidence-review.json'),facts=json(dir+'canon_evidence_index_seed.json').claims,admitted=new Set(json(dir+'production/reader-claim-review.json').entries.map(e=>e.claimId));
 assert.equal(ledger.domainSubjects.length,55);assert.equal(ledger.claimSourceMap.length,83);assert.equal(ledger.reviewedPageCount,155);assert.equal(ledger.pages.length,155);assert.equal(new Set(ledger.pages.map(p=>p.path)).size,155);
 for(const p of ledger.pages){assert.match(p.sha256,/^[a-f0-9]{64}$/);assert.equal(p.verification,'complete-cache-page-read-and-corpus-match');}
 for(const c of ledger.claimSourceMap){const fact=facts.find(f=>f.claimId===c.claimId);assert.ok(fact,c.claimId);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(read(c.profileSource).includes(c.summary));assert.ok(c.sourcePages.every(p=>ledger.pages.some(e=>e.path===p)));assert.deepEqual(c.bookGates,books.filter(b=>fact.evidenceRefs.some(e=>e.bookId===b)));}
 const routes=json(dir+'production/character-body-routes.json').entries.filter(r=>Number(r.batch.slice(1))>=111&&Number(r.batch.slice(1))<=120);assert.equal(routes.length,49);for(const r of routes){assert.equal(card(r.id).bodyKind,'summary');assert.equal(card(r.id).bodySource,r.source);assert.match(card(r.id).body,/\*\*summary:\*\*/);}
 const m=data.manifest;assert.equal(m.characterCount,CURRENT.counts.characterCount);assert.equal(m.readableCharacterViews,CURRENT.counts.readableCharacterViews);assert.equal(m.summaryCharacterViews,CURRENT.counts.summaryCharacterViews);assert.equal(m.substantiveCharacterViews,CURRENT.counts.substantiveCharacterViews);assert.equal(m.boundedCharacterNotes,CURRENT.counts.boundedCharacterNotes);assert.equal(m.worldCount,CURRENT.counts.worldCount);assert.equal(m.worldRelationshipCount,CURRENT.counts.worldRelationshipCount);assert.equal(m.sceneRecordCount,CURRENT.counts.sceneRecordCount);assert.equal(data.cards.length,CURRENT.counts.cards);
});
test('Otataral Dragon reconciliation retains the original ledger record and Korabas profile',()=>{
 const census=json(dir+'named_character_census.json'),alias=census.records.find(r=>r.characterId==='otataral_dragon'),canonical=census.records.find(r=>r.characterId==='korabas');
 assert.equal(census.records.length,1600);assert.equal(census.summary.verifiedNamedCharacters,1260);assert.equal(census.records.filter(r=>r.disposition==='alias').length,102);assert.equal(alias.disposition,'alias');assert.equal(alias.canonicalCharacterId,canonical.characterId);assert.equal(alias.preB118Evidence.disposition,'named-character');assert.deepEqual(alias.sourceAnchors,alias.preB118Evidence.sourceAnchors);assert.deepEqual(alias.directContextAnchors,alias.preB118Evidence.directContextAnchors);
 assert.equal(card('character-otataral-dragon'),undefined);assert.ok(card('character-korabas').retiredCardIds.includes('character-otataral-dragon'));assert.equal(card('character-korabas').bodyKind,'profile');assert.equal(card('character-korabas').bodySource,dir+'character_tier3_profile_batch_37.md');
 const redirect=data.redirects.find(r=>r.from==='character-otataral-dragon');assert.equal(redirect.to,'character-korabas');assert.equal(redirect.revealBook,'tcg');
 const facts=json(dir+'canon_evidence_index_seed.json').claims;assert.equal(facts.find(c=>c.claimId==='expansion-b118-otataral-dragon-summary').safeVisibleFromBook,'hoc');assert.equal(facts.find(c=>c.claimId==='expansion-b118-otataral-dragon-identity').safeVisibleFromBook,'tcg');
 const gaps=json(dir+'production/coverage-character-gaps-after-b120.json');assert.equal(gaps.total,194);assert.equal(gaps.records.length,194);assert.equal(gaps.resolved.length,50);assert.equal(gaps.resolved.filter(r=>r.resolution==='bounded-summary').length,49);assert.equal(gaps.resolved.filter(r=>r.resolution==='alias-to-korabas').length,1);assert.equal(gaps.records.some(r=>gaps.resolved.some(x=>x.characterId===r.characterId)),false);
});
test('shared names, fiction, paratext and retracted narration retain distinct boundaries',()=>{
 const census=json(dir+'named_character_census.json').records;
 assert.match(card('character-oruth').body,/must not be merged into one continuous life/);assert.ok(card('character-oruth').issues.some(i=>i.id==='oruth-shared-name-boundary'));
 assert.equal(census.find(r=>r.characterId==='pamby_doughty').entityType,'named-in-world-literary-character');assert.match(card('character-pamby-doughty').body,/do not establish historical actions/);assert.deepEqual(census.find(r=>r.characterId==='pamby_doughty').locallyAttestedBooks,['rg','tth']);
 assert.match(card('character-placid').body,/paratextual entry/);assert.ok(card('character-placid').issues.some(i=>i.id==='placid-narrative-identification'));
 assert.deepEqual(census.find(r=>r.characterId==='orto_setral').locallyAttestedBooks,['dhg','hoc']);assert.match(card('character-olar-shayn').body,/consciousness has ceased/);
 assert.match(card('world-household-pest-geas').body,/explicitly withdraws/);assert.equal(data.cards.some(c=>/cockroach kings/i.test(c.name)),false);
 assert.match(card('world-first-shore-childrens-guard').body,/individual final fates are not settled/);
});
test('B120 inventory remains a reproducible historical rendering',()=>{
 const o=json(dir+'production/book-coverage-after-b120.json'); // Frozen historical snapshot; current reproducibility is tested in B121-B130.assert.equal(o.package,'B111-B120');assert.deepEqual(o.books.map(b=>b.book),books);
 const historical=json(dir+'production/book-coverage-after-b110.json');assert.equal(historical.package,'B101-B110');assert.equal(historical.books.length,5);
 for(const b of o.books){assert.equal(b.counts.length,9);assert.ok(b.gaps.length);assert.equal(read(dir+'production/coverage-'+b.book+'-after-b120.md'),renderBookCoverage(b,'B120'));for(const s of b.scenes)assert.ok(data.cards.some(c=>c.id===s.id&&c.routes.some(r=>r.path===s.route)));assert.ok(b.worldDossiers.some(d=>d.id===b.dossierId));}
 assert.ok(o.books.find(b=>b.book==='bh').claims.some(c=>c.id==='expansion-b111-northern-maps-lake-country-and-sepik-reports-terrain'&&c.domain==='geography'));
 assert.ok(o.books.find(b=>b.book==='tth').claims.some(c=>c.id==='expansion-b115-household-pest-control-geas-in-darujhistan-binding'&&c.domain==='magic'));
 assert.ok(o.books.find(b=>b.book==='tcg').claims.some(c=>c.id==='expansion-b119-children-s-guard-and-refuge-at-the-first-shore-defenders'&&c.domain==='organizations'));
 const backlog=json(dir+'production/expansion-backlog.json');assert.equal(backlog.nextPackage,CURRENT.nextPackage);assert.equal(backlog.wholeBibleComplete,false);assert.equal(backlog.batches.filter(b=>Number(b.batch.slice(1))>=111&&Number(b.batch.slice(1))<=120).every(b=>b.status==='completed-in-declared-scope'),true);
});
