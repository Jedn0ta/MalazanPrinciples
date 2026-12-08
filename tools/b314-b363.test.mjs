import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs';import {gunzipSync} from 'node:zlib';
import {loadCuratedReferences,renderCuratedReference} from './curated-reference.mjs';
import {CURRENT,renderCurrentStatus} from './current-release.mjs';
import {buildReaderPack,digest} from './reader-core.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
const root=new URL('../',import.meta.url),d='work/malazan_design/',p=d+'production/',read=f=>fs.readFileSync(new URL(f,root),'utf8'),json=f=>JSON.parse(read(f));
const data=JSON.parse(gunzipSync(Buffer.from(read('catalog/data.js').match(/window.BIBLE_PACKED = "([^"]+)"/)[1],'base64'))),index=json(d+'canon_evidence_index_seed.json'),review=json(p+'reader-claim-review.json');
const mutate=(file,fn)=>f=>{if(f!==file)return read(f);const o=json(file);fn(o);return JSON.stringify(o);};
test('Fifty reference scopes resolve primary and inherited evidence without recertifying old claims',()=>{
 const r=loadCuratedReferences(read);assert.equal(r.registry.entries.length,50);assert.equal(r.ledger.newClaims.length,34);assert.equal(r.ledger.pages.length,50);assert.equal(r.references.size,338);assert.equal([...r.references.values()].filter(x=>x.review==='inherited-scene-review').length,304);
 assert.deepEqual(r.registry.entries.map(e=>e.batch),Array.from({length:50},(_,i)=>'B'+(314+i)));
 for(const e of r.registry.entries)assert.equal(read(e.source),renderCuratedReference(r,e));
 assert.equal(r.links.chronology.length,35);assert.equal(r.links.knowledge.length,20);assert.equal(r.links.chains.length,10);assert.equal(r.links.relationships.length,5);
});
test('Reference review rejects altered prose, weakened disclosure, changed membership and invented knowledge grants',()=>{
 const ref=json(p+'b314-b363-evidence-review.json').references[0];
 for(const change of [c=>c.claimSummary='Invented replacement',c=>c.evidenceRefs[0].page++,c=>c.safeVisibleFromBook='tcg',c=>c.entityId='invented'])assert.throws(()=>loadCuratedReferences(mutate(d+'canon_evidence_index_seed.json',x=>change(x.claims.find(c=>c.claimId===ref.claimId)))));
 for(const change of [x=>x.entries[0].claimIds.pop(),x=>x.entries[0].reading='Everyone knows everything',x=>x.entries.reverse(),x=>x.gameAdmission='approved'])assert.throws(()=>loadCuratedReferences(mutate(p+'curated-reference-register.json',change)));
 for(const change of [x=>x.knowledge[0].knowledgeAdmission='everyone',x=>x.knowledge[0].book='dhg',x=>x.chains[0].calendarYear=1164,x=>x.chains[0].claimIds.reverse(),x=>x.chronology[0].chronology.chronologicalAfterEventIds=['invented']]){const original=json(p+'chronology-knowledge-register.json');change(original);assert.throws(()=>loadCuratedReferences(f=>f===p+'chronology-knowledge-register.json'?JSON.stringify(original):read(f)));}
 assert.throws(()=>loadCuratedReferences(mutate(p+'b314-b363-evidence-review.json',x=>x.pages[0].sha256='broken')));
});
test('Narrative order stays independent from chronology and cross-book state chains do not grant knowledge',()=>{
 const r=loadCuratedReferences(read),after=r.links.chronology.find(e=>e.eventId==='event_b196_aftermath');assert.equal(after.chronology.narrativeOrder,1);assert.ok(after.chronology.chronologicalAfterEventIds.length>0);
 const trull=r.links.chains.find(c=>c.id==='chain-trull');assert.match(trull.boundary,/publication order/);
 const rallick=r.links.chains.find(c=>c.id==='chain-rallick');assert.match(rallick.boundary,/does not assert/);assert.equal(rallick.knowledgeAdmission,'not-granted');
 assert.ok(r.links.knowledge.find(k=>k.id==='knowledge-hoc-abandonment').withheld.includes('Tavore'));
});
test('Eighty-eight individually written source texts respect book gates and reject stale reviews',()=>{
 const added=review.entries.filter(e=>e.reviewBatch==='B314-B363');assert.equal(added.length,88);assert.equal(review.entries.length,CURRENT.counts.readerClaims);
 for(const e of added){const c=index.claims.find(c=>c.claimId===e.claimId);assert.equal(e.sourceDigest,digest(c));assert.ok(e.text.trim());}
 const early=buildReaderPack(index,review,'dhg');assert.ok(early.cards.some(c=>c.text.includes('Nawahl Ebur')));assert.ok(!early.cards.some(c=>c.text.includes('At the burned wagon Pearl')));
 assert.ok(buildReaderPack(index,review,'hoc').cards.some(c=>c.text.includes('At the burned wagon Pearl')));
 const late=added.find(e=>e.claimId==='expansion-b317-gryllen-wagon-identification');assert.throws(()=>buildReaderPack(index,{entries:[{...late,visibleFromBook:'dhg'}]},'dhg'),/precedes evidence/);
 const changed=structuredClone(index);changed.claims.find(c=>c.claimId===late.claimId).claimSummary+=' changed';assert.throws(()=>buildReaderPack(changed,{entries:[late]},'hoc'),/Stale reader review/);
 for(const type of ['state','location','character','institution','history']){const c=index.claims.find(c=>c.claimType===type&&c.confidence==='scene-audited');assert.equal(buildReaderPack({claims:[c]},{entries:[{claimId:c.claimId,sourceDigest:digest(c),visibleFromBook:'tcg',text:'Individually reviewed test text.'}]},'tcg').cards.length,1);}
});
test('Four profile changes retain former source bodies and do not change accepted identities',()=>{
 const pr=json(p+'b314-b363-profile-review.json');assert.equal(pr.profiles.length,4);assert.deepEqual(pr.identityChanges,[]);assert.equal(pr.censusChanged,false);
 for(const e of pr.profiles){const c=data.cards.find(c=>c.id===e.id);assert.equal(c.bodyKind,'profile');assert.equal(c.bodySource,e.newSource);assert.ok(e.claimIds.every(id=>c.body.includes(id)));assert.ok(read(e.previousSource).includes(e.previousRoute.heading));assert.equal(e.previousRoute.bodySha256,e.previousBodySha256);}
 assert.equal(data.manifest.substantiveCharacterViews,CURRENT.counts.substantiveCharacterViews);assert.equal(data.manifest.summaryCharacterViews,CURRENT.counts.summaryCharacterViews);
});
test('Six investigated questions preserve uncertainty and disclose the bounded persona association only in HoC',()=>{
 const q=json(p+'b314-b363-semantic-review.json'),queue=json(p+'semantic-review-queue.json');assert.equal(q.entries.length,6);assert.equal(q.entries.filter(e=>e.status==='open').length,5);assert.equal(q.preservedDocumentedAmbiguities.length,14);assert.equal(q.censusMerge,false);
 const r=q.identityAssociation;assert.equal(r.visibleFromBook,'hoc');assert.deepEqual(r.claimIds,['expansion-b315-nawahl-clam-porter','expansion-b317-gryllen-wagon-identification']);assert.equal(queue.find(q=>q.id==='nawahl-persona-identity').status,'resolved-bounded-contextual-link');assert.equal(queue.filter(q=>q.status==='open').length,CURRENT.counts.openQuestions);
 assert.ok(data.cards.find(c=>c.id==='character-nawahl-ebur').relationships.some(e=>e.to==='character-gryllen'&&e.visibleFromBook==='hoc'));
});
test('B363 historical inventories remain reproducible and preserved in live coverage',()=>{
 const c=json(p+'book-coverage-after-b363.json'),prior=json(p+'book-coverage-after-b313.json'),live=buildBookCoverage(read);assert.equal(c.package,'B314-B363');for(const b of c.books)assert.ok(b.claims.every(o=>live.books.find(n=>n.book===b.book).claims.some(n=>n.id===o.id)));
 for(const b of c.books){assert.equal(read(p+'coverage-'+b.book+'-after-b363.md'),renderBookCoverage(b,'B363'));const old=prior.books.find(x=>x.book===b.book);assert.ok(old.claims.every(o=>b.claims.some(n=>n.id===o.id)));assert.equal(read(p+'coverage-'+b.book+'-after-b313.md'),renderBookCoverage(old,'B313'));}
});
test('One current release declaration agrees with actual counts and closes only the fixed program',()=>{
 assert.equal(data.cards.length,CURRENT.counts.cards);assert.equal(index.claims.length,CURRENT.counts.claims);assert.equal(index.claims.filter(c=>c.claimType==='magic').length,CURRENT.counts.magicClaims);
 for(const k of ['characterCount','placeCount','worldCount','worldRelationshipCount','sceneRecordCount','substantiveCharacterViews','summaryCharacterViews','boundedCharacterNotes'])assert.equal(data.manifest[k],CURRENT.counts[k]);
 const rows=json(p+'b264-b363-program.json').blocks.flatMap(b=>b.batches),state=json(p+'CONTINUATION_STATE.json');assert.equal(rows.length,100);assert.ok(rows.every(r=>r.status==='completed-in-declared-scope'));assert.equal(state.nextNewBibleBatch,null);assert.equal(state.wholeBibleComplete,false);assert.equal(state.reservedBatchRange.from,'B206');assert.equal(read(p+'CURRENT_STATUS.md'),renderCurrentStatus(CURRENT));
});
