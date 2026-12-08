import {createHash} from 'node:crypto';
import {LOCAL_PLACE_PACKAGES} from './local-place-packages.mjs';
// Editorial membership follows evidence; disclosure gates are never evidence.
export function resolvePlaceMembership(entries,places,facts,books){
 const ids=new Set(places.map(p=>p.id)),resolved=new Map();
 for(const entry of entries){
  if(!ids.has(entry.placeId)||resolved.has(entry.placeId)||!entry.claimIds?.length)throw Error('Invalid place membership: '+entry.placeId);
  const bindings=new Map((entry.reviewedBindings||[]).map(b=>[b.claimId,b]));
  if(bindings.size!==(entry.reviewedBindings||[]).length||[...bindings.keys()].some(id=>!entry.claimIds.includes(id)))throw Error('Invalid reviewed place bindings');
  for(const id of entry.claimIds){
   const c=facts.get(id),binding=bindings.get(id);
   // A reviewed thematic dossier may describe a distinct place without changing
   // its canonical claim owner or creating duplicate claim records.
   const bound=c&&binding&&binding.placeId===entry.placeId&&binding.entityId===c.entityId&&binding.claimType===c.claimType&&LOCAL_PLACE_PACKAGES.some(p=>p.registry===binding.reviewSource)&&binding.sourceDigest===createHash('sha256').update(JSON.stringify(c)).digest('hex')&&['place','location','institution','peopleCulture'].includes(c.claimType);
   const direct=c&&c.entityId===entry.placeId&&['place','location'].includes(c.claimType);
   if(!c||(!direct&&!bound)||!(c.evidenceRefs||[]).some(e=>books.includes(e.bookId)))throw Error('Unresolved place evidence: '+id);
  }
  resolved.set(entry.placeId,{...entry,sourceBooks:books.filter(b=>entry.claimIds.some(id=>facts.get(id).evidenceRefs.some(e=>e.bookId===b)))});
 }
 return resolved;
}
export function validateEditorialSequences(events,facts){
 const selected=events.filter(e=>e.audit?.status==='editorial-scene-anchors'),ids=new Map(events.map(e=>[e.eventId,e])),orders=new Set();
 if(ids.size!==events.length)throw Error('Duplicate timeline event');
 for(const e of selected){
  const c=e.chronology,key=c?.sequenceId+':'+c?.narrativeOrder;
  if(!c||typeof c.sequenceId!=='string'||!c.sequenceId.trim()||c.calendarYear!==null||!Number.isInteger(c.narrativeOrder)||c.narrativeOrder<1||orders.has(key))throw Error('Invalid editorial chronology: '+e.eventId);
  orders.add(key);
  if(!e.linkedClaimIds?.length||e.linkedClaimIds.some(id=>{const f=facts.get(id);return !f||f.claimType!=='history'||!f.evidenceRefs?.some(r=>r.bookId===e.bookId);}))throw Error('Unresolved event evidence: '+e.eventId);
  if(!Array.isArray(c.chronologicalAfterEventIds))throw Error('Missing chronological dependencies');
  if(new Set(c.chronologicalAfterEventIds).size!==c.chronologicalAfterEventIds.length)throw Error('Duplicate chronological predecessor: '+e.eventId);
  const predecessor=id=>{const p=ids.get(id);if(!p||p===e||p.audit?.status!=='editorial-scene-anchors'||p.bookId!==e.bookId||p.chronology?.sequenceId!==c.sequenceId)throw Error('Invalid event predecessor: '+id);return p;};
  // A later-narrated flashback can be chronologically earlier. Narrative edges
  // alone must point backwards in narration; chronological edges must form a DAG.
  for(const id of c.chronologicalAfterEventIds)predecessor(id);
  if(c.narrativeAfterEventId!==null&&c.narrativeAfterEventId!==undefined){const p=predecessor(c.narrativeAfterEventId);if(p.chronology.narrativeOrder>=c.narrativeOrder)throw Error('Invalid narrative predecessor: '+p.eventId);}
 }
 const states=new Map();
 const visit=e=>{const state=states.get(e.eventId);if(state===1)throw Error('Cyclic chronological predecessor: '+e.eventId);if(state===2)return;states.set(e.eventId,1);for(const id of e.chronology.chronologicalAfterEventIds)visit(ids.get(id));states.set(e.eventId,2);};
 for(const e of selected)visit(e);
 return selected;
}
