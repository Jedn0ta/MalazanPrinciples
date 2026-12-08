import {CURRENT} from './current-release.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import vm from 'node:vm';
import {gunzipSync} from 'node:zlib';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),dir='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8'),json=p=>JSON.parse(read(p));
const packed={window:{}};vm.runInNewContext(read('catalog/data.js'),packed);const data=JSON.parse(gunzipSync(Buffer.from(packed.window.BIBLE_PACKED,'base64')));
const mutate=(p,fn)=>q=>{if(p!==q)return read(q);const o=json(q);fn(o);return JSON.stringify(o);};
test('B101-B110 delivers fifty bounded summaries and five world dossiers with individual evidence gates',()=>{
 const ledger=json(dir+'production/b101-b110-evidence-review.json'),facts=json(dir+'canon_evidence_index_seed.json').claims,admitted=new Set(json(dir+'production/reader-claim-review.json').entries.map(e=>e.claimId));
 assert.equal(ledger.domainSubjects.length,55);assert.equal(ledger.claimSourceMap.length,116);assert.equal(ledger.reviewedPageCount,152);
 for(const c of ledger.claimSourceMap){const fact=facts.find(f=>f.claimId===c.claimId);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(c.sourcePages.every(p=>ledger.pages.some(e=>e.path===p)));}
 const routes=json(dir+'production/character-body-routes.json').entries.filter(r=>Number(r.batch.slice(1))>=101&&Number(r.batch.slice(1))<=110);assert.equal(routes.length,50);for(const r of routes){const c=data.cards.find(c=>c.id===r.id);assert.equal(c.bodyKind,'summary');assert.equal(c.bodySource,r.source);assert.match(c.body,/\*\*summary:\*\*/);}
 const m=data.manifest;assert.equal(m.characterCount,CURRENT.counts.characterCount);assert.equal(m.readableCharacterViews,CURRENT.counts.readableCharacterViews);assert.equal(m.summaryCharacterViews,CURRENT.counts.summaryCharacterViews);assert.equal(m.substantiveCharacterViews,CURRENT.counts.substantiveCharacterViews);assert.equal(m.boundedCharacterNotes,CURRENT.counts.boundedCharacterNotes);assert.equal(m.worldCount,CURRENT.counts.worldCount);assert.equal(m.worldRelationshipCount,CURRENT.counts.worldRelationshipCount);assert.equal(data.cards.length,CURRENT.counts.cards);
 const gaps=json(dir+'production/coverage-character-gaps-after-b110.json');assert.equal(gaps.total,244);assert.equal(gaps.records.length,244);assert.equal(gaps.resolved.length,50);assert.equal(gaps.records.some(r=>gaps.resolved.some(x=>x.characterId===r.characterId)),false);
});
test('title bearers, direct encounters, noisy names and attributed deaths retain their boundaries',()=>{
 const card=id=>data.cards.find(c=>c.id===id),census=json(dir+'named_character_census.json').records;
 assert.match(card('character-knight-of-death').body,/contextual title record/);assert.match(card('character-knight-of-death').body,/not proof that Dassem/);assert.ok(card('character-knight-of-death').issues.some(i=>i.id==='knight-of-death-contextual-title'));
 assert.deepEqual(census.find(r=>r.characterId==='knight_of_death').locallyAttestedBooks,['gotm','moi','hoc','tth']);
 assert.match(card('character-gallimada').body,/dramatis personae/);assert.ok(card('character-gallimada').issues.some(i=>i.id==='gallimada-narrative-identification'));
 assert.deepEqual(census.find(r=>r.characterId==='jhess').locallyAttestedBooks,['moi','hoc','tcg']);assert.equal(census.find(r=>r.characterId==='jhess').minimumInformation.firstDirectSourceAnchor.bookId,'tcg');
 assert.match(card('character-marble').body,/not evidence that the Capustan priest joined/);assert.match(card('character-manx').body,/not this soldier/);assert.match(card('character-jayviss').body,/death/);
 const f=json(dir+'canon_evidence_index_seed.json').claims;assert.equal(f.find(c=>c.claimId==='expansion-b108-knight-of-death-summary').safeVisibleFromBook,'gotm');assert.equal(f.find(c=>c.claimId==='expansion-b108-knight-of-death-moi-bearer').safeVisibleFromBook,'moi');assert.equal(f.find(c=>c.claimId==='expansion-b108-knight-of-death-later-title-boundary').safeVisibleFromBook,'tth');
});
test('book inventory is reproducible and links records without turning counts into unique entities',()=>{
 const o=json(dir+'production/book-coverage-after-b110.json');assert.equal(o.package,'B101-B110');assert.equal(o.books.length,5); // Frozen historical snapshot; current reproducibility is tested in B111-B120.
 for(const b of o.books){assert.equal(b.counts.length,9);assert.ok(b.gaps.length);assert.equal(read(dir+'production/coverage-'+b.book+'-after-b110.md'),renderBookCoverage(b,'B110'));for(const s of b.scenes)assert.ok(data.cards.some(c=>c.id===s.id&&c.routes.some(r=>r.path===s.route)));assert.ok(b.worldDossiers.some(d=>d.id===b.dossierId));}
 assert.ok(o.books.find(b=>b.book==='hoc').gaps.some(g=>g.id==='hoc-timeline-seed-absent'));
 assert.ok(o.books.find(b=>b.book==='mt').gaps.some(g=>g.id==='mt-timeline-seed-absent'));
});
test('coverage membership uses source evidence rather than spoiler gates and excludes adaptation branches',()=>{
 const o=buildBookCoverage(read),first=o.books[0].claims[0].id;
 const changed=buildBookCoverage(mutate(dir+'canon_evidence_index_seed.json',x=>{x.claims.find(c=>c.claimId===first).safeVisibleFromBook='tcg';}));
 assert.ok(changed.books[0].claims.some(c=>c.id===first&&c.visibleFromBook==='tcg'));assert.deepEqual(changed.books.map(b=>b.claims.map(c=>c.id)),o.books.map(b=>b.claims.map(c=>c.id)));
 for(const [file,array,branch] of [['ecology_life_culture_registry_seed.json','ecologyProfiles','gameAdaptation'],['warren_spell_scene_audit_seed.json','visualFamilies','gameVisualDesign'],['book_event_timeline_seed.json','timeline','gameAdaptation']]){const changed=buildBookCoverage(mutate(dir+file,x=>{for(const r of x[array])r[branch]={secret:'ADAPTATION_CANARY_110'};}));assert.equal(JSON.stringify(changed).includes('ADAPTATION_CANARY_110'),false);}
 const missing=buildBookCoverage(mutate(dir+'ecology_life_culture_registry_seed.json',x=>{x.ecologyProfiles[0].evidenceClaimIds=['absent-claim'];x.ecologyProfiles[0].safeVisibleFromBook='gotm';}));assert.ok(missing.unassigned.profiles.some(p=>p.id==='eco_dhenrabi'&&p.missingClaimIds.includes('absent-claim')));assert.equal(missing.books[0].structuredRecords.some(p=>p.id==='eco_dhenrabi'),false);
});
