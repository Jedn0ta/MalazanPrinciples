import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs';import {gunzipSync} from 'node:zlib';
import {loadCharacterPortraits} from './character-portraits.mjs';import {buildReaderPack,digest} from './reader-core.mjs';
const root=new URL('../',import.meta.url),d='work/malazan_design/',p=d+'production/',read=f=>fs.readFileSync(new URL(f,root),'utf8'),json=f=>JSON.parse(read(f));
const data=JSON.parse(gunzipSync(Buffer.from(read('catalog/data.js').match(/window.BIBLE_PACKED = "([^"]+)"/)[1],'base64')));
test('Character cards select all five richer portraits and correct the omitted Rallick appearance',()=>{
 const x=loadCharacterPortraits(read,data.cards);assert.equal(x.review.profiles.length,5);assert.equal(x.evidence.newClaims.length,23);assert.equal(x.evidence.pages.length,32);assert.equal(x.evidence.visualPdfChecks.length,2);
 const rallick=data.cards.find(c=>c.id==='character-rallick-nom');for(const s of ['dark-skinned','braided black hair','clean-shaven','royal purple','clamshell'])assert.ok(rallick.body.includes(s),s);
 assert.doesNotMatch(rallick.body,/no reliable hair colour|skin tone remain unstated/i);
 const crokus=data.cards.find(c=>c.id==='character-crokus');assert.doesNotMatch(crokus.body,/no unsupported brown-hair variant/i);assert.ok(crokus.issues.some(q=>q.id==='b384-crokus-source-hair-variation'));
 assert.equal(x.review.profiles.reduce((n,r)=>n+r.correctedLegacyFields.length,0),6);
});
test('Crokus hair descriptions retain their separate book gates and later details cannot move backwards',()=>{
 const index=json(d+'canon_evidence_index_seed.json'),review=json(p+'reader-claim-review.json');
 const ids=book=>new Set(buildReaderPack(index,review,book).cards.map(c=>c.id));const gotm=ids('gotm'),dhg=ids('dhg');
 for(const r of review.entries.filter(r=>r.reviewBatch==='B383-B387')){const id='r-'+digest(r.claimId).slice(0,20);assert.equal(gotm.has(id),r.visibleFromBook==='gotm');assert.ok(dhg.has(id));}
 const early=index.claims.find(c=>c.claimId==='expansion-b384-first-book-appearance'),late=index.claims.find(c=>c.claimId==='expansion-b384-second-book-appearance');assert.match(early.claimSummary,/brown/);assert.doesNotMatch(early.claimSummary,/black|Deadhouse/);assert.match(late.claimSummary,/black/);
 const row=review.entries.find(r=>r.claimId===late.claimId);assert.throws(()=>buildReaderPack(index,{entries:[{...row,visibleFromBook:'gotm'}]},'gotm'),/precedes evidence/);
});
test('Portrait validation rejects stale prose and valid claims assigned to another character',()=>{
 const changed=structuredClone(data.cards);changed.find(c=>c.id==='character-rallick-nom').body+=' Invented blue eyes.';assert.throws(()=>loadCharacterPortraits(read,changed),/Stale character portrait/);
 const file=d+'canon_evidence_index_seed.json',mutated=f=>{if(f!==file)return read(f);const x=json(file);x.claims.find(c=>c.claimId==='expansion-b383-visible-portrait').entityId='character-crokus';return JSON.stringify(x);};
 assert.throws(()=>loadCharacterPortraits(mutated,data.cards),/Invalid portrait evidence binding/);
});
