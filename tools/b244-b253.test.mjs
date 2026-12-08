import {CURRENT} from './current-release.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {gunzipSync} from 'node:zlib';
import {books} from './bible-core.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
import {loadThematicScenes,renderThematicScenes} from './thematic-scenes.mjs';
import {validateEditorialSequences} from './source-membership.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),d='work/malazan_design/',p=d+'production/';
const read=f=>fs.readFileSync(path.join(root,f),'utf8'),json=f=>JSON.parse(read(f));
const packed=read('catalog/data.js').match(/window.BIBLE_PACKED = "([^"]+)"/)[1],data=JSON.parse(gunzipSync(Buffer.from(packed,'base64')));
const ledger=json(p+'b244-b253-evidence-review.json'),facts=new Map(json(d+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c]));
const mutate=(file,fn)=>f=>{if(f!==file)return read(f);const x=json(file);fn(x);return JSON.stringify(x);};
test('B244-B253 has ten completed scopes, 45 individually gated claims and source fingerprints across all ten books',()=>{
 assert.deepEqual(ledger.batches,Array.from({length:10},(_,i)=>'B'+(244+i)));
 assert.equal(ledger.claimSourceMap.length,45);assert.equal(ledger.pages.length,61);assert.equal(ledger.reviewedPageCount,61);
 assert.deepEqual(books.filter(b=>ledger.pages.some(p=>p.book===b)),books);
 const admitted=new Set(json(p+'reader-claim-review.json').entries.map(e=>e.claimId)),world=new Map(json(p+'world-catalog.json').entries.map(e=>[e.id,e]));
 for(const c of ledger.claimSourceMap){const fact=facts.get(c.claimId);assert.ok(fact,c.claimId);assert.equal(fact.entityId,c.entityId);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates[0]);assert.equal(fact.spoilerGate.visibleFromBook,c.bookGates[0]);assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);assert.ok(read(c.profileSource).includes(c.summary));assert.ok(world.get(c.entityId).claimIds.includes(c.claimId));assert.ok(c.sourcePages.every(s=>ledger.pages.some(e=>e.path===s)));assert.deepEqual(new Set(fact.evidenceRefs.map(e=>e.bookId)),new Set(c.bookGates));}
 assert.deepEqual(new Set(ledger.pages.map(p=>p.path)),new Set(ledger.claimSourceMap.flatMap(c=>c.sourcePages)));for(const row of ledger.pages)assert.match(row.sha256,/^[a-f0-9]{64}$/);
 const q=json(p+'expansion-backlog.json');assert.equal(q.wholeBibleComplete,false);assert.equal(q.batches.filter(b=>ledger.batches.includes(b.batch)&&b.status==='completed-in-declared-scope').length,10);assert.equal(q.batches.find(b=>b.batch==='B253').newClaimCount,0);
 const state=json(p+'CONTINUATION_STATE.json');assert.equal(state.currentBiblePackage,q.currentPackage);assert.equal(state.nextNewBibleBatch,CURRENT.nextBatch);assert.equal(state.reservedBatchRange.from,'B206');
});
test('Frozen B253 inventory renders reproducibly and includes every B243 claim without rewriting that historical inventory',()=>{
 const current=json(p+'book-coverage-after-b253.json'),prior=json(p+'book-coverage-after-b243.json');assert.equal(current.package,'B244-B253');
 for(const b of current.books){assert.equal(read(p+'coverage-'+b.book+'-after-b253.md'),renderBookCoverage(b,'B253'));assert.ok(prior.books.find(o=>o.book===b.book).claims.every(c=>b.claims.some(n=>n.id===c.id)));const expected=ledger.claimSourceMap.filter(c=>c.bookGates.includes(b.book));assert.deepEqual(new Set(b.claims.filter(c=>ledger.claimSourceMap.some(s=>s.claimId===c.id)).map(c=>c.id)),new Set(expected.map(c=>c.claimId)));}
 for(const b of prior.books)assert.equal(read(p+'coverage-'+b.book+'-after-b243.md'),renderBookCoverage(b,'B243'));
});
test('B253 joins claims, physical context, participants, events and relationship states without increasing legacy scene counts',()=>{
 const v=loadThematicScenes(read,data.cards);assert.equal(v.scenes.length,23);assert.equal(v.states.length,5);assert.equal(data.manifest.sceneRecordCount,CURRENT.counts.sceneRecordCount);assert.equal(data.manifest.editorialSceneDossierCount,23);assert.equal(data.manifest.relationshipStateCount,5);assert.equal(data.manifest.worldCount,CURRENT.counts.worldCount);assert.equal(data.manifest.worldRelationshipCount,CURRENT.counts.worldRelationshipCount);assert.equal(data.cards.length,CURRENT.counts.cards);
 assert.equal(read(d+'whole_bible_expansion_batch_253.md'),renderThematicScenes(v));
 for(const s of v.scenes)for(const id of [...s.worldDossierIds,...s.participants.map(r=>r.entityId),...s.navigationReferences.map(r=>r.entityId)])assert.ok(data.cards.find(c=>c.id===id).routes.some(r=>r.path===d+'whole_bible_expansion_batch_253.md#'+s.sceneId));
 const stage=v.states.find(s=>s.stateId==='state-b252-torvald-loss');assert.equal(stage.evidenceKind,'private-belief');assert.equal(stage.perspectiveEntityId,'character-karsa-orlong');assert.equal(stage.priorStateId,null);assert.match(stage.boundary,/not.*actual life status/);
 const mapScene=v.scenes.find(s=>s.sceneId==='scene-b253-ancient-instrument');assert.match(mapScene.knowledgeBoundary,/privately remembered/);
 const friendship=v.scenes.find(s=>s.sceneId==='scene-b253-private-friendship');assert.ok(friendship.participants.some(a=>a.entityId==='character-segda-travos'&&a.sceneName==='Seerdomin'));assert.ok(!friendship.participants.some(a=>a.entityId==='character-seerdomin-kahlt'));
 assert.throws(()=>loadThematicScenes(mutate(p+'scene-dossier-register.json',x=>{x.scenes.find(s=>s.sceneId===friendship.sceneId).participants.find(a=>a.sceneName==='Seerdomin').entityId='character-seerdomin-kahlt';}),data.cards),/Wrong named participant identity/);
 const graph=json(p+'world-relationships.json').relations.filter(r=>r.claimIds.some(id=>ledger.claimSourceMap.some(c=>c.claimId===id)));assert.equal(graph.length,45);for(const r of graph){const c=ledger.claimSourceMap.find(c=>c.claimId===r.claimIds[0]);assert.equal(r.voice,c.evidenceType);assert.equal(r.visibleFromBook,c.bookGates[0]);}
});
test('Scene validation rejects later-book leakage, false knowledge grants, invented participants and mismatched source joins',()=>{
 const file=p+'scene-dossier-register.json';
 for(const change of [x=>x.scenes[0].bookId='tcg',x=>x.scenes[0].gameAdmission='approved',x=>x.scenes[0].evidenceVoices[0].knowledgeAdmission='granted',x=>x.scenes[0].evidenceVoices[0].voice='omniscient fact',x=>x.scenes[0].sourcePages.pop(),x=>x.scenes[0].worldDossierIds.push('world-unknown'),x=>x.scenes[0].participants[0].entityId='character-invented',x=>x.scenes[0].navigationReferences[0].editorialNavigationOnly=false,x=>x.scenes[0].linkedEventIds=['event_b251_jail_order'],x=>x.scenes[0].linkedRelationshipStateIds=['state-b252-torvald-loss'],x=>x.scenes.shift()])assert.throws(()=>loadThematicScenes(mutate(file,change),data.cards));
});
test('Relationship states reject backdated knowledge, missing stages and cyclic or cross-book predecessor links',()=>{
 const file=p+'relationship-state-register.json';
 for(const change of [x=>x.states[1].priorStateId=x.states[2].stateId,x=>x.states[1].bookId='gotm',x=>x.states[1].sequenceOrder=1,x=>x.states[0].priorStateId=x.states[2].stateId,x=>x.states[4].priorStateId=x.states[0].stateId,x=>x.states.splice(1,1)])assert.throws(()=>loadThematicScenes(mutate(file,change),data.cards));
});
test('B251 preserves two local sequences and rejects chronology cycles or unsupported absolute dates',()=>{
 const all=json(d+'book_event_timeline_seed.json').timeline,newEvents=all.filter(e=>e.eventId.startsWith('event_b251_'));assert.equal(newEvents.length,7);assert.equal(newEvents.filter(e=>e.bookId==='mt').length,3);assert.equal(newEvents.filter(e=>e.bookId==='dod').length,4);assert.equal(all.length,53);validateEditorialSequences(all,facts);
 for(const fn of [e=>{e[0].chronology.calendarYear=1164;},e=>{e[0].chronology.chronologicalAfterEventIds=[e[1].eventId];},e=>{e[0].chronology.narrativeAfterEventId=e[1].eventId;},e=>{e[0].linkedClaimIds=['expansion-b244-harbour'];}]){const changed=structuredClone(all);fn(changed.filter(e=>e.eventId.startsWith('event_b251_')));assert.throws(()=>validateEditorialSequences(changed,facts));}
});
