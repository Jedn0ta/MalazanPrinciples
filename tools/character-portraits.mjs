import {hash} from './bible-core.mjs';
import {digest,claimGate} from './reader-core.mjs';
const d='work/malazan_design/',p=d+'production/';
export function loadCharacterPortraits(read,cards){
 const inputs=new Map(),tracked=f=>{const s=read(f);inputs.set(f,hash(s));return JSON.parse(s);};
 const evidence=tracked(p+'b383-b387-evidence-review.json'),review=tracked(p+'b383-b387-profile-review.json');
 const facts=new Map(tracked(d+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c]));
 tracked(p+'b383-b387-plan.json');
 const seen=new Set(),covered=new Set();
 for(const profile of review.profiles){
  const c=cards.find(c=>c.id===profile.id);
  if(!c||c.kind!=='character'||seen.has(c.id)||c.bodySource!==profile.newSource||hash(c.body)!==profile.newBodySha256)throw Error('Stale character portrait: '+profile.id);
  seen.add(c.id);
  for(const id of profile.claimIds){
   const fact=facts.get(id),binding=evidence.newClaims.find(r=>r.claimId===id);
   if(covered.has(id)||!fact||fact.entityId!==profile.id||!binding||binding.sourceDigest!==digest(fact)||binding.book!==claimGate(fact)||!c.body.includes(fact.claimSummary))throw Error('Invalid portrait evidence binding: '+id);
   covered.add(id);
  }
 }
 if(evidence.newClaims.length!==covered.size||evidence.profiles.length!==review.profiles.length||review.profiles.some(r=>JSON.stringify(r)!==JSON.stringify(evidence.profiles.find(e=>e.id===r.id))))throw Error('Portrait review partition mismatch');
 return {inputs,review,evidence};
}
