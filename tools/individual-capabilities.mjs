import {books,hash,assertBibleSource} from './bible-core.mjs';
const dir='work/malazan_design/',prod=dir+'production/';
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const unique=a=>Array.isArray(a)&&new Set(a).size===a.length;
const statuses=new Set(['observed-working','observed-limited-result','reported-aftereffect','attributed-capability','observed-assisted-working','observed-countered-working','corrected-inference','reported-condition','disputed-explanation','prepared-defence','observed-with-attribution','attributed-equipment-capability']);
function exactKeys(o,names){if(!o||!same(Object.keys(o).sort(),names.split(' ').sort()))throw Error('Unexpected capability fields');}
export function loadIndividualCapabilities(read,cards){
 const inputs=new Map(),tracked=p=>{assertBibleSource(p);if(!p.startsWith(dir)||p.includes('..')||p.includes('\\'))throw Error('Capability source outside bible');const s=read(p);inputs.set(p,hash(s));return s;},json=p=>JSON.parse(tracked(p));
 const registry=json(prod+'individual-capability-register.json'),ledger=json(prod+'b284-b293-evidence-review.json');
 exactKeys(registry,'schemaVersion package scope gameAdmission subjectLinkMeaning entries');
 if(registry.schemaVersion!==1||registry.package!=='B284-B293'||ledger.package!==registry.package||registry.scope!==ledger.scope||registry.gameAdmission!=='not-admitted'||registry.subjectLinkMeaning!=='Involvement in the exact source record, never blanket ownership of its effects.')throw Error('Invalid capability scope');
 const facts=new Map(json(dir+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c]));
 const world=new Map(json(prod+'world-catalog.json').entries.map(c=>[c.id,c]));
 const sources=new Map(ledger.claimSourceMap.map(c=>[c.claimId,c])),pages=new Map(ledger.pages.map(p=>[p.path,p])),cardMap=new Map(cards.map(c=>[c.id,c]));
 if(sources.size!==ledger.claimSourceMap.length||pages.size!==ledger.pages.length||ledger.reviewedPageCount!==pages.size||!unique(registry.entries.map(e=>e.entryId))||!unique(registry.entries.map(e=>e.claimId)))throw Error('Duplicate capability evidence');
 if(!same(registry.entries,ledger.reviewedIndex)||registry.entries.length!==sources.size)throw Error('Capability register differs from reviewed interpretation');
 const used=new Set();
 for(const pg of pages.values())if(!books.includes(pg.book)||!Number.isInteger(pg.page)||pg.page<1||!/^[a-f0-9]{64}$/.test(pg.sha256))throw Error('Invalid capability page fingerprint');
 for(const e of registry.entries){
  exactKeys(e,'entryId claimId dossierId subjectIds bookId scene status voice summary sourcePages gameAdmission knowledgeAdmission repertoireAdmission');
  const c=facts.get(e.claimId),s=sources.get(e.claimId),w=world.get(e.dossierId);
  if(!c||!s||!w||!e.entryId.startsWith('capability-')||!books.includes(e.bookId)||!e.scene?.trim()||!e.voice?.trim()||!statuses.has(e.status))throw Error('Unresolved capability entry');
  if(!unique(e.subjectIds)||!e.subjectIds.length||e.subjectIds.some(id=>cardMap.get(id)?.kind!=='character'))throw Error('Invalid capability subject');
  if(c.claimType!=='magic'||c.entityId!==e.dossierId||s.entityId!==e.dossierId||w.domain!=='magic'||!w.claimIds.includes(e.claimId)||s.profileSource!==w.source||cardMap.get(e.dossierId)?.kind!=='world')throw Error('Capability dossier mismatch');
  if(c.claimSummary!==e.summary||s.summary!==e.summary||s.evidenceType!==e.voice||!tracked(s.profileSource).includes(e.summary))throw Error('Capability source prose drift');
  if(c.safeVisibleFromBook!==e.bookId||c.firstAppearsBook!==e.bookId||c.spoilerGate?.visibleFromBook!==e.bookId||!same(s.bookGates,[e.bookId]))throw Error('Capability disclosure leak');
  if(e.gameAdmission!=='not-admitted'||e.knowledgeAdmission!=='not-granted'||e.repertoireAdmission!=='not-granted')throw Error('Unreviewed capability grant');
  if(!e.sourcePages.length||!unique(e.sourcePages)||!same(e.sourcePages,s.sourcePages)||!same(e.sourcePages,c.evidenceRefs.map(r=>r.pageTextPath)))throw Error('Capability evidence membership mismatch');
  for(const r of c.evidenceRefs){const pg=pages.get(r.pageTextPath);if(!pg||pg.book!==r.bookId||pg.page!==r.page||r.bookId!==e.bookId||r.sceneContext!==e.scene||r.evidenceSummary!==e.voice)throw Error('Capability source or scene mismatch');used.add(r.pageTextPath);}
 }
 if(used.size!==pages.size)throw Error('Unlinked capability source page');
 return {entries:registry.entries,inputs,facts,world,cardMap,scope:registry.scope};
}
export function attachIndividualCapabilityRoutes(cards,registry){
 for(const e of registry.entries){
  for(const id of [e.dossierId,...e.subjectIds]){const card=cards.find(c=>c.id===id);card.routes??=[];const target=dir+'whole_bible_expansion_batch_293.md#'+e.entryId;if(!card.routes.some(r=>r.path===target))card.routes.push({label:'Capability evidence: '+e.bookId+' / '+e.entryId.replace('capability-',''),path:target});}
 }
}
export function renderIndividualCapabilities(registry){
 let s='# B293 - Individual magical capabilities by book and scene\n\n'+registry.scope+'\n\n**'+registry.entries.length+' newly structured evidence records for '+new Set(registry.entries.flatMap(e=>e.subjectIds)).size+' practitioners.** A subject link means involvement in the exact record, not ownership of all effects described. The disclosure book is not a date of acquiring the skill. No entry grants game access, NPC knowledge or a complete repertoire.\n\n[Evidence review](production/b284-b293-evidence-review.json) · [Machine-readable register](production/individual-capability-register.json) · [Package status](production/STAV_BIBLE_PO_B293.md) · [Magic system atlas](whole_bible_expansion_batch_283.md) · [Earlier magic cases](whole_bible_expansion_batch_263.md).\n\n## Practitioner index\n\n| Practitioner | Evidence by disclosure book |\n| --- | --- |\n';
 for(const id of [...new Set(registry.entries.flatMap(e=>e.subjectIds))].sort()){const card=registry.cardMap.get(id);s+='| '+card.name+' | '+registry.entries.filter(e=>e.subjectIds.includes(id)).map(e=>'['+e.bookId+': '+e.entryId.replace('capability-','')+'](#'+e.entryId+')').join('; ')+' |\n';}
 s+='\n## Evidence states\n\nThe statuses describe this evidence, not a progression ladder or character level. An attributed or disputed explanation is not an observed power. An assisted result does not transfer mastery of the helper\'s power. A successful intervention can still have an incomplete outcome. Prepared and proposed workings remain separate from witnessed activation.\n\n';
 for(const e of registry.entries){const c=registry.facts.get(e.claimId),w=registry.world.get(e.dossierId);s+='### '+e.entryId+'\n\n'+e.summary+'\n\n- **Subjects:** '+e.subjectIds.map(id=>registry.cardMap.get(id).name).join('; ')+'.\n- **Scene:** '+e.scene+'.\n- **Source:** `'+e.bookId+'`, extraction pages '+c.evidenceRefs.map(r=>r.page).join(', ')+'.\n- **Source voice:** '+e.voice+'.\n- **Evidence status:** `'+e.status+'`.\n- **Claim:** `'+e.claimId+'`; [chapter]('+w.source.replace(dir,'')+').\n- **Disclosure:** `'+e.bookId+'`; separate scene and perspective review is required.\n\n';}
 return s+'## Scope remaining open\n\nThis supplement samples seven books. It does not assert that absent characters lack magic or that the selected practitioners have no other abilities. Existing biographies, older dossiers and the full series remain broader sources. New game numbers, spell names, visual rules and invented effects belong to game/. The fixed program continues with B294-B303 regional geography and travel.\n';
}
