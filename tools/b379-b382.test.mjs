import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {gunzipSync} from 'node:zlib';
import {hash,parsePlaces} from './bible-core.mjs';
import {buildReaderPack,digest} from './reader-core.mjs';
import {loadDarujhistanLocalReference} from './darujhistan-local.mjs';
const root=new URL('../',import.meta.url),d='work/malazan_design/',p=d+'production/';
const read=f=>fs.readFileSync(new URL(f,root),'utf8'),json=f=>JSON.parse(read(f));
const data=JSON.parse(gunzipSync(Buffer.from(read('catalog/data.js').match(/window.BIBLE_PACKED = "([^"]+)"/)[1],'base64')));
test('Trade and civic-service package preserves prior places and evidence snapshots',()=>{
 const local=loadDarujhistanLocalReference(read,data.cards,'B382');
 assert.equal(local.registry.places.length,4);assert.equal(local.evidence.newClaims.length,12);assert.equal(local.evidence.pages.length,26);
 const places=new Map(parsePlaces(read(d+'places_geography_canon_bible.md')).map(x=>[x.id,x]));
 for(const old of local.evidence.preservedPlaceBodies)assert.equal(hash(places.get(old.id).body),old.bodySha256,old.id);
 for(const old of local.evidence.preservedSnapshots)assert.equal(hash(read(old.path)),old.sha256,old.path);
 assert.ok(local.evidence.preservedSnapshots.some(s=>s.path===p+'darujhistan-local-reference-b378.json'));
 for(const place of local.registry.places){const card=data.cards.find(c=>c.id===place.placeId);assert.ok(card.routes.some(r=>r.path===local.config.route));assert.equal(place.coordinates,null);assert.equal(place.gameAdmission,'not-admitted');}
 assert.equal(local.registry.relations.length,0,'No ordinary route is inferred from a circuitous journey or a collapsed wall');
});
test('Lakefront evidence is visible in GotM while the school, harbour enforcement and gaol remain in TtH',()=>{
 const index=json(d+'canon_evidence_index_seed.json'),review=json(p+'reader-claim-review.json');
 const rows=review.entries.filter(r=>r.reviewBatch==='B379-B382');assert.equal(rows.length,12);
 const ids=book=>new Set(buildReaderPack(index,review,book).cards.map(c=>c.id)),gotm=ids('gotm'),rg=ids('rg'),tth=ids('tth');
 for(const row of rows){const key='r-'+digest(row.claimId).slice(0,20);assert.equal(row.sourceDigest,digest(index.claims.find(c=>c.claimId===row.claimId)));assert.ok(tth.has(key));assert.equal(gotm.has(key),row.visibleFromBook==='gotm');assert.equal(rg.has(key),row.visibleFromBook==='gotm');}
 const prison=rows.find(r=>r.claimId==='expansion-b382-gaol-fabric-and-breach');
 assert.throws(()=>buildReaderPack(index,{entries:[{...prison,visibleFromBook:'gotm'}]},'gotm'),/precedes evidence/);
 const changed=structuredClone(index);changed.claims.find(c=>c.claimId===prison.claimId).claimSummary='The gaol always had a usable rear exit.';
 assert.throws(()=>buildReaderPack(changed,{entries:[prison]},'tth'),/Stale reader review/);
});
test('Valid claim hashes cannot move new place bindings into an earlier package',()=>{
 const file=p+'place-source-membership.json';
 const local=json(p+'darujhistan-local-reference-b382.json');
 const changed=f=>{if(f!==file)return read(f);const x=json(file);x.entries.find(e=>e.placeId===local.places[0].placeId).reviewedBindings[0].reviewSource=p+'darujhistan-local-reference-b378.json';return JSON.stringify(x);};
 assert.throws(()=>loadDarujhistanLocalReference(changed,data.cards,'B382'),/Local place binding mismatch/);
});
