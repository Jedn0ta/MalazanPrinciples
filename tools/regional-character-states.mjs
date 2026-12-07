import {books,hash,assertBibleSource} from './bible-core.mjs';
const dir='work/malazan_design/',prod=dir+'production/';
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const unique=a=>Array.isArray(a)&&new Set(a).size===a.length;
const texts=a=>unique(a)&&a.every(s=>typeof s==='string'&&s.trim());
const config={geography:{file:'regional-geography-register.json',batch:303,domain:'geography',claimType:'location',prefix:'regional-'},'character-state':{file:'character-state-register.json',batch:313,domain:'character-states',claimType:'state',prefix:'state-'}};
function exactKeys(o,names){if(!o||!same(Object.keys(o).sort(),names.split(' ').sort()))throw Error('Unexpected regional/state fields');}
export function loadRegionalCharacterStates(read,cards){
 const inputs=new Map(),tracked=p=>{assertBibleSource(p);if(!p.startsWith(dir)||p.includes('..')||p.includes('\\'))throw Error('Register source outside bible');const s=read(p);inputs.set(p,hash(s));return s;},json=p=>JSON.parse(tracked(p));
 const ledger=json(prod+'b294-b313-evidence-review.json'),registries=Object.entries(config).map(([kind,cfg])=>{const r=json(prod+cfg.file);exactKeys(r,'schemaVersion package kind scope gameAdmission entries');if(r.schemaVersion!==1||r.package!=='B294-B313'||r.package!==ledger.package||r.kind!==kind||r.scope!==ledger.scope||r.gameAdmission!=='not-admitted')throw Error('Invalid regional/state scope');return r;});
 const entries=registries.flatMap(r=>r.entries),facts=new Map(json(dir+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c])),world=new Map(json(prod+'world-catalog.json').entries.map(c=>[c.id,c])),cardMap=new Map(cards.map(c=>[c.id,c]));
 const sources=new Map(ledger.claimSourceMap.map(c=>[c.claimId,c])),pages=new Map(ledger.pages.map(p=>[p.path,p]));
 if(!same(entries,ledger.reviewedIndex)||entries.length!==sources.size||sources.size!==ledger.claimSourceMap.length||pages.size!==ledger.pages.length||ledger.reviewedPageCount!==pages.size||!unique(entries.map(e=>e.entryId))||!unique(entries.map(e=>e.claimId)))throw Error('Register differs from reviewed interpretation');
 const used=new Set();
 for(const pg of pages.values())if(!books.includes(pg.book)||!Number.isInteger(pg.page)||pg.page<1||!/^[a-f0-9]{64}$/.test(pg.sha256)||!pg.path.startsWith('work/source_cache/malazan_text_pages/')||pg.path.includes('..'))throw Error('Invalid regional/state page fingerprint');
 for(const r of registries)for(const e of r.entries){
  exactKeys(e,'entryId kind claimId dossierId subjectIds bookId scene status voice summary sourcePages detail gameAdmission knowledgeAdmission');
  const cfg=config[e.kind],c=facts.get(e.claimId),s=sources.get(e.claimId),w=world.get(e.dossierId);
  if(e.kind!==r.kind||!cfg||!c||!s||!w||!e.entryId.startsWith(cfg.prefix)||!/^[a-z0-9-]+$/.test(e.entryId)||!books.includes(e.bookId)||![e.scene,e.voice,e.status,e.summary].every(v=>typeof v==='string'&&v.trim()))throw Error('Unresolved regional/state entry');
  if(!unique(e.subjectIds)||e.subjectIds.some(id=>cardMap.get(id)?.kind!=='character')||(e.kind==='character-state'&&!e.subjectIds.length)||(e.kind==='geography'&&e.subjectIds.length))throw Error('Invalid regional/state subjects');
  if(c.claimType!==cfg.claimType||c.entityId!==e.dossierId||s.entityId!==e.dossierId||w.domain!==cfg.domain||s.domain!==cfg.domain||!w.claimIds.includes(e.claimId)||s.profileSource!==w.source||cardMap.get(e.dossierId)?.kind!=='world')throw Error('Regional/state dossier mismatch');
  if(c.claimSummary!==e.summary||s.summary!==e.summary||s.evidenceType!==e.voice||!tracked(s.profileSource).includes(e.summary))throw Error('Regional/state source prose drift');
  if(c.safeVisibleFromBook!==e.bookId||c.firstAppearsBook!==e.bookId||c.spoilerGate?.visibleFromBook!==e.bookId||!same(s.bookGates,[e.bookId]))throw Error('Regional/state disclosure leak');
  if(e.gameAdmission!=='not-admitted'||e.knowledgeAdmission!=='not-granted')throw Error('Unreviewed regional/state grant');
  if(!e.sourcePages.length||!unique(e.sourcePages)||!same(e.sourcePages,s.sourcePages)||!same(e.sourcePages,c.evidenceRefs.map(r=>r.pageTextPath)))throw Error('Regional/state evidence membership mismatch');
  for(const ref of c.evidenceRefs){const pg=pages.get(ref.pageTextPath);if(!pg||pg.book!==ref.bookId||pg.page!==ref.page||ref.bookId!==e.bookId||ref.sceneContext!==e.scene||ref.evidenceSummary!==e.voice||ref.sourcePath!=='work/malazan_corpus/'+e.bookId+'_pages.jsonl')throw Error('Regional/state source or scene mismatch');used.add(ref.pageTextPath);}
  if(e.kind==='geography'){
   exactKeys(e.detail,'locations orderedStops travelMode measurements obstacles geometry');const x=e.detail;
   if(!texts(x.locations)||!x.locations.length||!texts(x.orderedStops)||!texts(x.obstacles)||x.geometry!=='not-established'||(x.travelMode!==null&&(typeof x.travelMode!=='string'||!x.travelMode.trim()))||!Array.isArray(x.measurements))throw Error('Invalid regional interpretation');
   for(const m of x.measurements){exactKeys(m,'text status');if(!m.text?.trim()||!m.status?.trim())throw Error('Unattributed measurement');}
  }else{exactKeys(e.detail,'aspects validity identityMerge');if(!texts(e.detail.aspects)||!e.detail.aspects.length||e.detail.validity!=='cited-scene-only'||e.detail.identityMerge!=='not-performed')throw Error('Unbounded character state');}
 }
 if(used.size!==pages.size)throw Error('Unlinked regional/state source page');
 return {entries,registries,inputs,facts,world,cardMap,scope:ledger.scope};
}
export function attachRegionalCharacterRoutes(cards,registry){
 for(const e of registry.entries)for(const id of [e.dossierId,...e.subjectIds]){const card=cards.find(c=>c.id===id);card.routes??=[];const target=dir+'whole_bible_expansion_batch_'+config[e.kind].batch+'.md#'+e.entryId;if(!card.routes.some(r=>r.path===target))card.routes.push({label:(e.kind==='geography'?'Regional evidence: ':'Character state: ')+e.bookId+' / '+e.entryId,path:target});}
}
export function renderRegionalCharacterStates(registry,kind){
 const cfg=config[kind];if(!cfg)throw Error('Unknown register kind');const entries=registry.entries.filter(e=>e.kind===kind),geo=kind==='geography';
 let s='# B'+cfg.batch+' - '+(geo?'Regional geography and route evidence':'Character states by book and scene')+'\n\n'+registry.scope+'\n\n**'+entries.length+' evidence records'+(geo?'':' for '+new Set(entries.flatMap(e=>e.subjectIds)).size+' characters')+'.** '+(geo?'Named sequences are textual route evidence, not map coordinates. A planned destination is not proof of arrival; journey times retain their stated source and scope.':'Appearance, equipment, injury, office and identity disclosures are valid in the cited scenes. Publication order is not story chronology; a subject link means involvement, not ownership of every attribute.')+' No entry grants game access or NPC knowledge.\n\n[Evidence review](production/b294-b313-evidence-review.json) · [Machine-readable register](production/'+cfg.file+') · [Package status](production/STAV_BIBLE_PO_B313.md) · [Companion register](whole_bible_expansion_batch_'+(geo?313:303)+'.md).\n\n## '+(geo?'Region':'Character')+' index\n\n| '+(geo?'Region':'Character')+' | Evidence by disclosure book |\n| --- | --- |\n';
 const ids=[...new Set(entries.flatMap(e=>geo?[e.dossierId]:e.subjectIds))].sort();for(const id of ids)s+='| '+registry.cardMap.get(id).name+' | '+entries.filter(e=>geo?e.dossierId===id:e.subjectIds.includes(id)).map(e=>'['+e.bookId+': '+e.entryId.replace(cfg.prefix,'')+'](#'+e.entryId+')').join('; ')+' |\n';
 s+='\n## Evidence records\n\n';
 for(const e of entries){const c=registry.facts.get(e.claimId),w=registry.world.get(e.dossierId);s+='### '+e.entryId+'\n\n'+e.summary+'\n\n';
 if(geo){s+='- **Locations:** '+e.detail.locations.join('; ')+'.\n';if(e.detail.orderedStops.length)s+='- **Textual sequence:** '+e.detail.orderedStops.join(' → ')+'. This sequence retains the evidence status below.\n';if(e.detail.travelMode)s+='- **Mode:** '+e.detail.travelMode+'.\n';for(const m of e.detail.measurements)s+='- **Measure:** '+m.text+' — '+m.status+'.\n';if(e.detail.obstacles.length)s+='- **Constraints:** '+e.detail.obstacles.join('; ')+'.\n';}
 else s+='- **Subjects:** '+e.subjectIds.map(id=>registry.cardMap.get(id).name).join('; ')+'.\n- **Aspects:** '+e.detail.aspects.join('; ')+'.\n';
 s+='- **Scene:** '+e.scene+'.\n- **Source:** `'+e.bookId+'`, extraction pages '+c.evidenceRefs.map(r=>r.page).join(', ')+'.\n- **Source voice:** '+e.voice+'.\n- **Evidence status:** `'+e.status+'`.\n- **Claim:** `'+e.claimId+'`; [chapter]('+w.source.replace(dir,'')+').\n- **Disclosure:** `'+e.bookId+'`; separate scene and perspective review is required.\n\n';}
 return s+'## Scope remaining open\n\nThese selected records do not exhaust the regions, routes or personal histories of the series. Older dossiers retain their own evidence boundaries. No new coordinates, speed constants, damage values, identity merges or permanent states are inferred. The fixed program continues with B314-B323 chronology, relationships and knowledge.\n';
}
