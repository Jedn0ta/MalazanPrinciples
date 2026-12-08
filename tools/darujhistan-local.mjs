import {createHash} from 'node:crypto';
import {books,hash} from './bible-core.mjs';
const dir='work/malazan_design/',p=dir+'production/';
const digest=x=>createHash('sha256').update(JSON.stringify(x)).digest('hex');
export function loadDarujhistanLocalReference(read,cards){
 const inputs=new Map(),tracked=f=>{const s=read(f);inputs.set(f,hash(s));return JSON.parse(s);};
 const registry=tracked(p+'darujhistan-local-reference-b373.json');
 const evidence=tracked(p+'b364-b373-evidence-review.json');
 const facts=new Map(tracked(dir+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c]));
 const cardMap=new Map(cards.map(c=>[c.id,c])),seen=new Set();
 if(registry.schemaVersion!==1||registry.package!=='B364-B373')throw Error('Invalid local-place registry');
 for(const r of [...evidence.newClaims,...evidence.inheritedReferences])if(!facts.has(r.claimId)||digest(facts.get(r.claimId))!==r.sourceDigest)throw Error('Stale local evidence: '+r.claimId);
 for(const place of registry.places){
  const card=cardMap.get(place.placeId);
  if(!card||card.kind!=='place'||seen.has(place.placeId)||place.coordinates!==null||place.gameAdmission!=='not-admitted')throw Error('Invalid local place: '+place.placeId);
  seen.add(place.placeId);
  const partition=[...place.newClaimIds,...place.inheritedClaimIds];
  if(new Set(partition).size!==partition.length||JSON.stringify(partition)!==JSON.stringify(place.claimIds))throw Error('Local evidence partition mismatch');
  for(const id of place.claimIds){const c=facts.get(id);if(!c||digest(c)!==registry.claimDigests[id]||!card.body.includes(c.claimSummary))throw Error('Local place evidence mismatch: '+id);if(!books.includes(c.safeVisibleFromBook))throw Error('Missing local disclosure boundary');}
 }
 for(const r of registry.relations){
  if(!cardMap.has(r.from)||!cardMap.has(r.to)||!r.claimIds.length||!r.voice)throw Error('Unresolved local relation');
  const claims=r.claimIds.map(id=>facts.get(id));if(claims.some(c=>!c))throw Error('Missing local relation evidence');
  const gate=books[Math.max(...claims.map(c=>books.indexOf(c.safeVisibleFromBook)))];
  if(r.visibleFromBook!==gate)throw Error('Unsafe local relation gate');
 }
 const linked=new Set(registry.places.flatMap(x=>x.claimIds).concat(registry.relations.flatMap(x=>x.claimIds)));
 if(Object.keys(registry.claimDigests).some(id=>!linked.has(id)&&!evidence.newClaims.some(c=>c.claimId===id&&registry.profileIds.includes(facts.get(id)?.entityId))))throw Error('Unlinked local evidence digest');
 return {registry,evidence,inputs};
}
export function attachDarujhistanLocalRoutes(cards,local){
 const ids=new Set(local.registry.places.map(p=>p.placeId).concat(local.registry.profileIds));
 for(const c of cards)if(ids.has(c.id))(c.routes??=[]).push({label:'Darujhistan local places and residents — B373',path:dir+'whole_bible_expansion_batch_373.md'});
}
