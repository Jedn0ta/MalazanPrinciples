import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {gunzipSync} from 'node:zlib';
import {hash,parsePlaces,books} from './bible-core.mjs';
import {resolvePlaceMembership} from './source-membership.mjs';
import {buildReaderPack,digest} from './reader-core.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
import {loadDarujhistanLocalReference} from './darujhistan-local.mjs';
import {CURRENT} from './current-release.mjs';
const root=new URL('../',import.meta.url),d='work/malazan_design/',p=d+'production/';
const read=f=>fs.readFileSync(new URL(f,root),'utf8'),json=f=>JSON.parse(read(f));
const data=JSON.parse(gunzipSync(Buffer.from(read('catalog/data.js').match(/window.BIBLE_PACKED = "([^"]+)"/)[1],'base64')));
const mutate=(file,fn)=>f=>{if(f!==file)return read(f);const x=json(file);fn(x);return JSON.stringify(x);};
test('Darujhistan continuation resolves nine distinct places and preserves prior place bodies',()=>{
 const local=loadDarujhistanLocalReference(read,data.cards),ledger=local.evidence;
 assert.equal(local.registry.places.length,9);assert.equal(ledger.newClaims.length,31);assert.equal(ledger.pages.length,32);assert.equal(ledger.inheritedReferences.length,11);
 assert.equal(data.cards.filter(c=>c.id==='place-phoenix-inn').length,1);
 const places=new Map(parsePlaces(read(d+'places_geography_canon_bible.md')).map(x=>[x.id,x]));
 assert.equal(places.size,CURRENT.counts.placeCount);
 for(const old of ledger.preservedPlaceBodies)assert.equal(hash(places.get(old.id).body),old.bodySha256,old.id);
 for(const c of local.registry.places){assert.ok(c.claimIds.length);assert.equal(c.coordinates,null);assert.equal(c.gameAdmission,'not-admitted');}
 assert.equal(json(p+'b364-b373-plan.json').batches.length,10);
});
test('Local reference rejects changed evidence, invented coordinates and weakened relation gates',()=>{
 const ledger=json(p+'b364-b373-evidence-review.json'),id=ledger.newClaims[0].claimId;
 for(const edit of [c=>c.claimSummary='Invented room',c=>c.evidenceRefs[0].page++,c=>c.safeVisibleFromBook='tcg'])assert.throws(()=>loadDarujhistanLocalReference(mutate(d+'canon_evidence_index_seed.json',x=>edit(x.claims.find(c=>c.claimId===id))),data.cards),/Stale local evidence/);
 for(const edit of [x=>x.places[0].coordinates=[1,2],x=>x.places[0].gameAdmission='admitted',x=>x.places.push(x.places[0]),x=>x.places[0].newClaimIds.pop(),x=>x.relations[0].visibleFromBook='tth'])assert.throws(()=>loadDarujhistanLocalReference(mutate(p+'darujhistan-local-reference-b373.json',edit),data.cards));
});
test('Every new reader text has a valid review and later premises remain unavailable in GotM',()=>{
 const index=json(d+'canon_evidence_index_seed.json'),review=json(p+'reader-claim-review.json'),added=review.entries.filter(x=>x.reviewBatch==='B364-B373');assert.equal(added.length,31);
 const early=buildReaderPack(index,review,'gotm'),late=buildReaderPack(index,review,'tth');
 const ids=new Set(early.cards.map(c=>c.id??c.claimId));
 for(const r of added){const c=index.claims.find(c=>c.claimId===r.claimId);assert.equal(r.sourceDigest,digest(c));assert.ok(late.cards.some(x=>x.id==='r-'+digest(r.claimId).slice(0,20)));if(r.visibleFromBook==='tth'){assert.ok(!ids.has('r-'+digest(r.claimId).slice(0,20)));assert.throws(()=>buildReaderPack(index,{entries:[{...r,visibleFromBook:'gotm'}]},'gotm'),/precedes evidence/);}}
 const r=added.find(x=>x.claimId==='expansion-b371-rear-kitchen-alley'),changed=structuredClone(index);changed.claims.find(c=>c.claimId===r.claimId).claimSummary+=' changed';assert.throws(()=>buildReaderPack(changed,{entries:[r]},'tth'),/Stale reader review/);
});
test('Thematic evidence binds only to its separately reviewed place without duplicating claims',()=>{
 const entries=json(p+'place-source-membership.json').entries,places=parsePlaces(read(d+'places_geography_canon_bible.md')),facts=new Map(json(d+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c]));
 const selected=entries.filter(e=>e.reviewedBindings?.some(b=>b.reviewSource===p+'darujhistan-local-reference-b373.json'));assert.equal(selected.length,9);
 const resolved=resolvePlaceMembership(selected,places,facts,books);assert.deepEqual(resolved.get('place-phoenix-inn').sourceBooks,['gotm','tth']);
 assert.deepEqual(resolved.get('place-guild-of-blacksmiths-office').sourceBooks,['tth']);
 for(const change of [e=>e.placeId='place-darujhistan',e=>e.reviewedBindings[0].entityId='invented',e=>e.reviewedBindings[0].sourceDigest='bad',e=>e.reviewedBindings.pop()]){const changed=structuredClone(selected);change(changed[0]);assert.throws(()=>resolvePlaceMembership(changed,places,facts,books));}
});
test('Berrute expansion preserves the former summary and does not change census identity',()=>{
 const review=json(p+'b364-b373-profile-review.json'),entry=review.profiles[0],card=data.cards.find(c=>c.id===entry.id);
 assert.equal(review.censusChanged,false);assert.deepEqual(review.identityChanges,[]);assert.equal(card.bodyKind,'profile');assert.equal(card.bodySource,entry.newSource);
 const previous=[...read(entry.previousSource).matchAll(/^## (.+)\r?\n([\s\S]*?)(?=^## |$(?![\s\S]))/gm)].find(m=>m[1]===entry.previousRoute.heading)[2].trim();
 assert.equal(hash(previous),entry.previousBodySha256);assert.ok(card.body.includes(previous));
 for(const id of entry.claimIds)assert.ok(card.body.includes(id));
 assert.equal(data.manifest.characterCount,1260);
});
test('B373 inventory is reproducible and frozen B363 sources remain unchanged',()=>{
 const ledger=json(p+'b364-b373-evidence-review.json');for(const r of ledger.preservedSnapshots)assert.equal(hash(read(r.path)),r.sha256,r.path);
 const current=buildBookCoverage(read),snapshot=CURRENT.snapshot.toLowerCase();assert.deepEqual(current,json(p+'book-coverage-after-'+snapshot+'.json'));assert.equal(current.package,CURRENT.package);
 const prior=json(p+'book-coverage-after-b363.json');for(const b of current.books){assert.equal(read(p+'coverage-'+b.book+'-after-'+snapshot+'.md'),renderBookCoverage(b,CURRENT.snapshot));const old=prior.books.find(x=>x.book===b.book);assert.ok(old.claims.every(o=>b.claims.some(n=>n.id===o.id)));}
 assert.equal(data.cards.length,CURRENT.counts.cards);
});
