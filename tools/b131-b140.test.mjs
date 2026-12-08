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
test('B131-B140 claims preserve their exact evidence and remain outside approved game sources',()=>{
 const ledger=json(dir+'production/b131-b140-evidence-review.json'),facts=json(dir+'canon_evidence_index_seed.json').claims,admitted=new Set(json(dir+'production/reader-claim-review.json').entries.map(e=>e.claimId));
 assert.equal(ledger.domainSubjects.length,55);assert.equal(ledger.claimSourceMap.length,86);assert.equal(ledger.pages.length,197);assert.equal(new Set(ledger.pages.map(p=>p.path)).size,197);
 for(const c of ledger.claimSourceMap){const fact=facts.find(f=>f.claimId===c.claimId);assert.ok(fact,c.claimId);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(read(c.profileSource).includes(c.summary));assert.ok(c.sourcePages.every(p=>ledger.pages.some(e=>e.path===p)));assert.deepEqual(c.bookGates,books.filter(b=>fact.evidenceRefs.some(e=>e.bookId===b)));}
 const routes=json(dir+'production/character-body-routes.json').entries.filter(r=>/^B13[2468]$|^B140$/.test(r.batch));assert.equal(routes.length,47);for(const r of routes){assert.equal(card(r.id).bodyKind,'summary');assert.equal(card(r.id).bodySource,r.source);}
 assert.equal(data.manifest.characterCount,CURRENT.counts.characterCount);assert.equal(data.manifest.readableCharacterViews,CURRENT.counts.readableCharacterViews);assert.equal(data.manifest.summaryCharacterViews,CURRENT.counts.summaryCharacterViews);assert.equal(data.manifest.worldCount,CURRENT.counts.worldCount);assert.equal(data.manifest.worldRelationshipCount,CURRENT.counts.worldRelationshipCount);assert.equal(data.cards.length,CURRENT.counts.cards);
});
test('three identity reconciliations retain original rows and canonical bodies with later reveal gates',()=>{
 const census=json(dir+'named_character_census.json');assert.equal(census.records.length,1600);assert.equal(census.summary.identityAliasesLinked,102);
 for(const [id,target,from,to,gate,bodySource] of [
 ['serkanos','rynthan','serkanos','rynthan','rg','whole_bible_expansion_batch_128.md'],
 ['sin_b_alle','siballe_the_unfound','sin-b-alle','siballe-the-unfound','hoc','character_tier4_summary_batch_01.md'],
 ['stayandi','setoc','stayandi','setoc','dod','character_tier2_dossier_batch_11.md']
 ]){const a=census.records.find(r=>r.characterId===id);assert.equal(a.disposition,'alias');assert.equal(a.canonicalCharacterId,target);assert.equal(a.preB131Evidence.disposition,'named-character');assert.deepEqual(a.sourceAnchors,a.preB131Evidence.sourceAnchors);assert.deepEqual(a.directContextAnchors,a.preB131Evidence.directContextAnchors);assert.equal(card('character-'+from),undefined);const r=data.redirects.find(r=>r.from==='character-'+from);assert.equal(r.to,'character-'+to);assert.equal(r.revealBook,gate);assert.ok(card(r.to).body);if(id!=='stayandi')assert.equal(card(r.to).bodySource,dir+bodySource);}
 assert.ok(card('character-sarkanos'));assert.equal(data.redirects.some(r=>r.from==='character-sarkanos'),false);
 const facts=json(dir+'canon_evidence_index_seed.json').claims;assert.equal(facts.find(c=>c.claimId==='expansion-b140-stayandi-earlier-life').safeVisibleFromBook,'rg');assert.equal(facts.find(c=>c.claimId==='expansion-b140-stayandi-identity').safeVisibleFromBook,'dod');
 const selal=census.records.find(r=>r.characterId==='selal');assert.ok(selal.preB131SearchAliases.includes('Two young girls'));assert.equal(selal.searchAliases.includes('Two young girls'),false);
});
test('new summaries preserve identity, outcome and narrator qualifications',()=>{
 assert.match(card('character-sharl').body,/original brothers had died of hunger years earlier/);assert.match(card('character-sharl').body,/not proof of recovery/);
 assert.match(card('character-sever').body,/do not name which injured figure is Sever/);
 assert.match(card('character-sirinth').body,/collar command/);assert.match(card('character-simtal').body,/Neither its existence, location nor a particular child identity is confirmed/);
 assert.match(card('character-stoople-rott').body,/not individually authenticated/);assert.match(card('character-sorido').body,/Do not silently attach/);
 assert.match(card('world-binding-release-cases').body,/retracts the invented Cockroach Kings/);
 assert.match(card('world-first-shore-relief').body,/not a census of every refugee/);
 assert.match(card('world-wastelands-intelligence-decisions').body,/not a completed meeting/);
 assert.match(card('world-adventure-alley-operations').body,/does not individually trace/);
});
test('B140 historical inventory renders and its planned ten batches remain recorded',()=>{
 const o=json(dir+'production/book-coverage-after-b140.json'); // Frozen snapshot; B150 checks current generation.
 assert.equal(o.package,'B131-B140');assert.deepEqual(o.books.map(b=>b.book),books);for(const b of o.books)assert.equal(read(dir+'production/coverage-'+b.book+'-after-b140.md'),renderBookCoverage(b,'B140'));
 const gaps=json(dir+'production/coverage-character-gaps-after-b140.json');assert.equal(gaps.total,94);assert.equal(gaps.resolved.length,50);assert.equal(gaps.newSummaries,47);assert.equal(gaps.identityMerges,3);assert.equal(gaps.records.some(r=>gaps.resolved.some(x=>x.characterId===r.characterId)),false);
 const backlog=json(dir+'production/expansion-backlog.json');assert.equal(backlog.nextPackage,CURRENT.nextPackage);assert.equal(backlog.wholeBibleComplete,false);assert.equal(backlog.worldFollowups.length,0);const next=backlog.batches.filter(b=>Number(b.batch.slice(1))>=141&&Number(b.batch.slice(1))<=150);assert.equal(next.length,10);assert.equal(new Set(next.flatMap(b=>b.characterIds||[])).size,50);
});
