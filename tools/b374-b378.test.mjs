import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {gunzipSync} from 'node:zlib';
import {hash,parsePlaces,books} from './bible-core.mjs';
import {resolvePlaceMembership} from './source-membership.mjs';
import {buildReaderPack,digest,claimGate} from './reader-core.mjs';
import {loadDarujhistanLocalReference,loadDarujhistanLocalPackages} from './darujhistan-local.mjs';
const root=new URL('../',import.meta.url),d='work/malazan_design/',p=d+'production/';
const read=f=>fs.readFileSync(new URL(f,root),'utf8'),json=f=>JSON.parse(read(f));
const data=JSON.parse(gunzipSync(Buffer.from(read('catalog/data.js').match(/window.BIBLE_PACKED = "([^"]+)"/)[1],'base64')));
const mutate=(file,fn)=>f=>{if(f!==file)return read(f);const x=json(file);fn(x);return JSON.stringify(x);};
test('Additive Darujhistan package preserves previous places, evidence snapshots and distinct routes',()=>{
 const all=loadDarujhistanLocalPackages(read,data.cards),local=all.find(x=>x.config.snapshot==='B378');
 assert.deepEqual(all.slice(0,2).map(x=>x.registry.package),['B364-B373','B374-B378']);
 assert.equal(local.registry.places.length,5);assert.equal(local.evidence.newClaims.length,14);assert.equal(local.evidence.pages.length,22);
 const places=new Map(parsePlaces(read(d+'places_geography_canon_bible.md')).map(x=>[x.id,x]));
 for(const old of local.evidence.preservedPlaceBodies)assert.equal(hash(places.get(old.id).body),old.bodySha256,old.id);
 for(const old of local.evidence.preservedSnapshots)assert.equal(hash(read(old.path)),old.sha256,old.path);
 for(const group of all)for(const place of group.registry.places){const card=data.cards.find(c=>c.id===place.placeId);assert.ok(card.routes.some(r=>r.path===group.config.route));assert.equal(place.coordinates,null);assert.equal(place.gameAdmission,'not-admitted');}
 assert.throws(()=>loadDarujhistanLocalReference(read,data.cards,'B999'),/Unknown local-place package/);
});
test('A valid digest cannot transfer a place binding into another package or an unreviewed source',()=>{
 const file=p+'place-source-membership.json';
 for(const source of [p+'darujhistan-local-reference-b373.json','unreviewed.json']){
  const changed=mutate(file,x=>{x.entries.find(e=>e.placeId==='place-quip-s-bar').reviewedBindings[0].reviewSource=source;});
  assert.throws(()=>loadDarujhistanLocalReference(changed,data.cards,'B378'),/Local place binding mismatch/);
 }
 const unreviewed=json(file).entries.filter(e=>e.placeId==='place-quip-s-bar');unreviewed[0].reviewedBindings[0].reviewSource='unreviewed.json';
 assert.throws(()=>resolvePlaceMembership(unreviewed,parsePlaces(read(d+'places_geography_canon_bible.md')),new Map(json(d+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c])),books),/Unresolved place evidence/);
 const changed=mutate(p+'darujhistan-local-reference-b378.json',x=>{x.places[0].claimIds.pop();});
 assert.throws(()=>loadDarujhistanLocalReference(changed,data.cards,'B378'),/membership mismatch/);
 const stale=mutate(d+'canon_evidence_index_seed.json',x=>{x.claims.find(c=>c.claimId==='expansion-b377-belfry-arrival-and-misidentification').evidenceRefs[0].page++;});
 assert.throws(()=>loadDarujhistanLocalReference(stale,data.cards,'B378'),/Stale local evidence/);
});
test('Temple states and the later Quip contact obey disclosure boundaries and fresh text reviews',()=>{
 const index=json(d+'canon_evidence_index_seed.json'),review=json(p+'reader-claim-review.json'),rows=review.entries.filter(r=>r.reviewBatch==='B374-B378');
 const visible=book=>new Set(buildReaderPack(index,review,book).cards.map(c=>c.id));
 const gotm=visible('gotm'),moi=visible('moi'),tth=visible('tth'),id=c=>'r-'+digest(c).slice(0,20);
 for(const r of rows){assert.equal(r.sourceDigest,digest(index.claims.find(c=>c.claimId===r.claimId)));assert.ok(tth.has(id(r.claimId)));assert.equal(gotm.has(id(r.claimId)),r.visibleFromBook==='gotm');}
 for(const c of ['expansion-b272-temple-to-bar','expansion-b272-bar-main-floor','expansion-b272-bar-upper-floor','expansion-b272-bar-closure-state'])assert.ok(!gotm.has(id(c)));
 const conversion=index.claims.find(c=>c.claimId==='expansion-b272-temple-to-bar');
 assert.equal(claimGate(conversion),'moi');
 // Inherited canonical evidence is not silently admitted as reviewed reader prose.
 assert.ok(!moi.has(id(conversion.claimId)));assert.ok(!moi.has(id('expansion-b272-bar-upper-floor')));
 assert.throws(()=>buildReaderPack(index,{entries:[{claimId:conversion.claimId,sourceDigest:digest(conversion),visibleFromBook:'gotm',text:conversion.claimSummary}]},'gotm'),/precedes evidence/);
 const late=rows.find(r=>r.claimId==='expansion-b378-temporary-trygalle-contact');
 assert.throws(()=>buildReaderPack(index,{entries:[{...late,visibleFromBook:'gotm'}]},'gotm'),/precedes evidence/);
 const changed=structuredClone(index);changed.claims.find(c=>c.claimId===late.claimId).claimSummary='The bar is a permanent Trygalle office.';
 assert.throws(()=>buildReaderPack(changed,{entries:[late]},'tth'),/Stale reader review/);
});
