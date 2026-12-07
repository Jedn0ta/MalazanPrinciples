import {books,hash} from './bible-core.mjs';
const dir='work/malazan_design/',prod=dir+'production/';
const same=(a,b)=>a.length===b.length&&new Set(a).size===a.length&&a.every(x=>b.includes(x));
const required=(v,label)=>{if(typeof v!=='string'||!v.trim())throw Error('Missing '+label);};
export function loadThematicScenes(read,cards){
 const inputs=new Map(),tracked=p=>{const s=read(p);inputs.set(p,hash(s));return JSON.parse(s);};
 const registry=tracked(prod+'scene-dossier-register.json'),states=tracked(prod+'relationship-state-register.json'),ledger=tracked(prod+'b244-b253-evidence-review.json');
 const facts=new Map(tracked(dir+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c]));
 const events=new Map(tracked(dir+'book_event_timeline_seed.json').timeline.map(e=>[e.eventId,e]));
 const world=new Map(tracked(prod+'world-catalog.json').entries.map(e=>[e.id,e]));
 const entities=new Map(cards.map(c=>[c.id,c])),sources=new Map(ledger.claimSourceMap.map(c=>[c.claimId,c]));
 if(registry.schemaVersion!==1||states.schemaVersion!==1||!Array.isArray(registry.scenes)||!Array.isArray(states.states))throw Error('Invalid thematic registry');
 const sceneIds=new Set(),stateIds=new Map(),orders=new Set();
 for(const s of states.states){
  if(stateIds.has(s.stateId)||!s.stateId?.startsWith('state-')||!books.includes(s.bookId)||s.gameAdmission!=='not-admitted')throw Error('Invalid relationship state');
  if(!entities.has(s.perspectiveEntityId)||!entities.has(s.otherEntityId))throw Error('Unknown relationship party');
  required(s.sequenceId,'state sequence');required(s.boundary,'state boundary');required(s.evidenceKind,'state evidence kind');
  const key=s.sequenceId+':'+s.sequenceOrder;
  if(!Number.isInteger(s.sequenceOrder)||s.sequenceOrder<1||orders.has(key))throw Error('Invalid state order');
  orders.add(key);stateIds.set(s.stateId,s);
  if(!s.claimIds?.length||s.claimIds.some(id=>!sources.has(id)||facts.get(id)?.safeVisibleFromBook!==s.bookId||!facts.get(id)?.evidenceRefs.some(e=>e.bookId===s.bookId)))throw Error('Unresolved state evidence');
 }
 for(const s of states.states){
  const prev=stateIds.get(s.priorStateId);
  if(s.sequenceOrder===1?s.priorStateId!==null:(!prev||prev.sequenceId!==s.sequenceId||prev.bookId!==s.bookId||prev.sequenceOrder!==s.sequenceOrder-1))throw Error('Invalid state predecessor');
 }
 const usedClaims=new Set(),usedStates=new Set(),usedEvents=new Set();
 for(const s of registry.scenes){
  if(!s.sceneId?.startsWith('scene-')||sceneIds.has(s.sceneId)||!books.includes(s.bookId)||s.gameAdmission!=='not-admitted'||s.recordKind!=='editorial-scene-dossier')throw Error('Invalid scene dossier');
  sceneIds.add(s.sceneId);required(s.title,'scene title');required(s.knowledgeBoundary,'knowledge boundary');required(s.materialContext,'material context');
  if(!s.claimIds?.length||new Set(s.claimIds).size!==s.claimIds.length)throw Error('Missing or duplicate scene claims');
  const cc=s.claimIds.map(id=>{const c=facts.get(id),l=sources.get(id);if(!c||!l||c.claimSummary!==l.summary||c.safeVisibleFromBook!==s.bookId||c.evidenceRefs.some(e=>e.bookId!==s.bookId))throw Error('Unsafe or unresolved scene claim: '+id);usedClaims.add(id);return c;});
  if(!same(s.sourcePages,[...new Set(cc.flatMap(c=>c.evidenceRefs.map(e=>e.pageTextPath)))]))throw Error('Scene source mismatch');
  if(!same(s.worldDossierIds,[...new Set(cc.map(c=>c.entityId))])||cc.some(c=>!world.get(c.entityId)?.claimIds.includes(c.claimId)))throw Error('Scene dossier mismatch');
  if(!s.participants?.length||new Set(s.participants.map(p=>p.entityId)).size!==s.participants.length||s.participants.some(p=>entities.get(p.entityId)?.kind!=='character'||!p.role))throw Error('Unknown scene participant');
  if(!Array.isArray(s.navigationReferences)||s.navigationReferences.some(r=>!entities.has(r.entityId)||r.editorialNavigationOnly!==true))throw Error('Unsafe navigation reference');
  if(!same(s.evidenceVoices.map(v=>v.claimId),s.claimIds)||s.evidenceVoices.some(v=>v.voice!==sources.get(v.claimId)?.evidenceType||v.sourceBook!==s.bookId||v.knowledgeAdmission!=='not-granted'))throw Error('Unsafe evidence voice');
  if(!Array.isArray(s.linkedEventIds)||new Set(s.linkedEventIds).size!==s.linkedEventIds.length)throw Error('Invalid scene event links');
  for(const id of s.linkedEventIds){const e=events.get(id);if(!e||e.bookId!==s.bookId||!e.linkedClaimIds?.some(c=>s.claimIds.includes(c)))throw Error('Unresolved scene event');usedEvents.add(id);}
  if(!Array.isArray(s.linkedRelationshipStateIds)||new Set(s.linkedRelationshipStateIds).size!==s.linkedRelationshipStateIds.length)throw Error('Invalid scene state links');
  for(const id of s.linkedRelationshipStateIds){const st=stateIds.get(id);if(!st||st.bookId!==s.bookId||st.claimIds.some(c=>!s.claimIds.includes(c)))throw Error('Unresolved scene relationship state');usedStates.add(id);}
 }
 if([...sources.keys()].some(id=>!usedClaims.has(id)))throw Error('Unlinked package claim');
 if([...stateIds.keys()].some(id=>!usedStates.has(id)))throw Error('Unlinked relationship state');
 for(const e of events.values())if(e.linkedClaimIds?.some(id=>sources.has(id))&&!usedEvents.has(e.eventId))throw Error('Unlinked package event');
 for(const r of ledger.identityRoutingReviews||[]){
  if(!entities.has(r.entityId)||!entities.has(r.excludedEntityId)||r.entityId===r.excludedEntityId||!r.pages?.length)throw Error('Invalid identity routing review');
  for(const s of registry.scenes)for(const a of s.participants)if(a.sceneName===r.surfaceName&&a.entityId!==r.entityId)throw Error('Wrong named participant identity');
 }
 return {scenes:registry.scenes,states:states.states,inputs,facts,entities};
}
export function attachThematicRoutes(cards,data){
 const map=new Map(cards.map(c=>[c.id,c]));
 for(const s of data.scenes){
  const ids=new Set([...s.participants.map(p=>p.entityId),...s.worldDossierIds,...s.navigationReferences.map(r=>r.entityId)]);
  for(const id of ids){const c=map.get(id);c.routes.push({label:'B253 scene: '+s.title,path:dir+'whole_bible_expansion_batch_253.md#'+s.sceneId,heading:s.sceneId});}
 }
}
export function renderThematicScenes(data){
 const names=ids=>ids.map(id=>'['+data.entities.get(id).name+'](../../catalog/editor.html#'+id+')').join(', ');
 const participants=rows=>rows.map(r=>'['+(r.sceneName||data.entities.get(r.entityId).name)+'](../../catalog/editor.html#'+r.entityId+')').join(', ');
 return '# B253 — Propojené scénové podklady\n\nDokončeno: '+data.scenes.length+' redakčních přehledů, '+data.states.length+' stavů vztahů. Jde o propojení 45 tvrzení z B244–B252, nikoli dalších 45 tvrzení ani nové schválení herního kontextu. Přehled obsahuje spoilery všech knih. Názvy osob a cílové profily jsou pouze redakční navigace; do scény se nepřebírají jejich pozdější aliasy ani znalosti.\n\n[Strojový registr scén](production/scene-dossier-register.json) · [Stavy vztahů](production/relationship-state-register.json) · [Audit zdrojů](production/b244-b253-evidence-review.json).\n\n'+
 data.scenes.map(s=>'## '+s.sceneId+'\n\n**'+s.title+'** — kniha `'+s.bookId+'`.\n\nÚčastníci / perspektiva: '+participants(s.participants)+'.\n\nKapitoly: '+names(s.worldDossierIds)+'.'+(s.navigationReferences.length?'\n\nSouvisející místa a starší kapitoly (pouze navigace): '+names(s.navigationReferences.map(r=>r.entityId))+'.':'')+'\n\n**Materiální kontext:** '+s.materialContext+'\n\n**Hranice znalostí:** '+s.knowledgeBoundary+'\n\n| Tvrzení | Výpověď a doklad |\n| --- | --- |\n'+s.evidenceVoices.map(v=>{const c=data.facts.get(v.claimId);return '| `'+v.claimId+'` | '+c.claimSummary+' **Hlas:** '+v.voice+'. **Strany extrakce:** '+c.evidenceRefs.map(e=>e.page).join(', ')+'. |';}).join('\n')+(s.linkedEventIds.length?'\n\nČasové kotvy v [časové ose](book_event_timeline_seed.json): '+s.linkedEventIds.map(x=>'`'+x+'`').join(', ')+'.':'')+(s.linkedRelationshipStateIds.length?'\n\nStavy vztahů:\n\n'+s.linkedRelationshipStateIds.map(id=>{const st=data.states.find(x=>x.stateId===id);return '- `'+id+'` — krok '+st.sequenceOrder+', '+st.evidenceKind+': '+st.boundary;}).join('\n'):'')).join('\n\n')+'\n';
}
