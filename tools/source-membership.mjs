// Editorial membership follows evidence; disclosure gates are never evidence.
export function resolvePlaceMembership(entries,places,facts,books){
 const ids=new Set(places.map(p=>p.id)),resolved=new Map();
 for(const entry of entries){
  if(!ids.has(entry.placeId)||resolved.has(entry.placeId)||!entry.claimIds?.length)throw Error('Invalid place membership: '+entry.placeId);
  for(const id of entry.claimIds){const c=facts.get(id);if(!c||c.entityId!==entry.placeId||!['place','location'].includes(c.claimType)||!(c.evidenceRefs||[]).some(e=>books.includes(e.bookId)))throw Error('Unresolved place evidence: '+id);}
  resolved.set(entry.placeId,{...entry,sourceBooks:books.filter(b=>entry.claimIds.some(id=>facts.get(id).evidenceRefs.some(e=>e.bookId===b)))});
 }
 return resolved;
}
export function validateEditorialSequences(events,facts){
 const selected=events.filter(e=>e.audit?.status==='editorial-scene-anchors'),ids=new Map(events.map(e=>[e.eventId,e])),orders=new Set();
 if(ids.size!==events.length)throw Error('Duplicate timeline event');
 for(const e of selected){
  const c=e.chronology,key=c?.sequenceId+':'+c?.narrativeOrder;
  if(!c||c.calendarYear!==null||!Number.isInteger(c.narrativeOrder)||c.narrativeOrder<1||orders.has(key))throw Error('Invalid editorial chronology: '+e.eventId);
  orders.add(key);
  if(!e.linkedClaimIds?.length||e.linkedClaimIds.some(id=>{const f=facts.get(id);return !f||f.claimType!=='history'||!f.evidenceRefs?.some(r=>r.bookId===e.bookId);}))throw Error('Unresolved event evidence: '+e.eventId);
  if(!Array.isArray(c.chronologicalAfterEventIds))throw Error('Missing chronological dependencies');
  for(const id of [...c.chronologicalAfterEventIds,...(c.narrativeAfterEventId?[c.narrativeAfterEventId]:[])]){const p=ids.get(id);if(!p||p.bookId!==e.bookId||p.chronology?.sequenceId!==c.sequenceId||p.chronology.narrativeOrder>=c.narrativeOrder)throw Error('Invalid event predecessor: '+id);}
 }
 return selected;
}
