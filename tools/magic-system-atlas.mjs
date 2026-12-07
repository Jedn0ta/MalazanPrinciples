import {books,hash} from './bible-core.mjs';
const dir='work/malazan_design/',prod=dir+'production/';
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const unique=a=>Array.isArray(a)&&new Set(a).size===a.length;
function exactKeys(o,names){if(!o||!same(Object.keys(o).sort(),names.split(' ').sort()))throw Error('Unexpected magic atlas fields');}
export function loadMagicSystemAtlas(read,cards){
 const inputs=new Map(),tracked=p=>{const s=read(p);inputs.set(p,hash(s));return s;},json=p=>JSON.parse(tracked(p));
 const atlas=json(prod+'magic-system-atlas.json'),ledger=json(prod+'b274-b283-evidence-review.json');
 exactKeys(atlas,'schemaVersion package scope gameAdmission entries reusedClaimIds');
 if(atlas.schemaVersion!==1||atlas.package!=='B274-B283'||ledger.package!==atlas.package||atlas.scope!==ledger.scope||atlas.gameAdmission!=='not-admitted')throw Error('Invalid magic atlas scope');
 const facts=new Map(json(dir+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c]));
 const world=new Map(json(prod+'world-catalog.json').entries.map(c=>[c.id,c]));
 const sources=new Map(ledger.claimSourceMap.map(c=>[c.claimId,c])),pages=new Map(ledger.pages.map(p=>[p.path,p]));
 if(sources.size!==ledger.claimSourceMap.length||pages.size!==ledger.pages.length||ledger.reviewedPageCount!==pages.size||!unique(atlas.entries.map(e=>e.entryId))||!unique(atlas.entries.map(e=>e.claimId)))throw Error('Duplicate atlas evidence');
 if(!same(atlas.entries,ledger.reviewedIndex)||atlas.entries.length!==sources.size)throw Error('Magic index differs from reviewed source interpretation');
 const used=new Set();
 for(const pg of pages.values())if(!books.includes(pg.book)||!Number.isInteger(pg.page)||pg.page<1||!/^[a-f0-9]{64}$/.test(pg.sha256))throw Error('Invalid atlas page fingerprint');
 for(const e of atlas.entries){
  exactKeys(e,'entryId claimId dossierId bookId tags result voice summary sourcePages gameAdmission knowledgeAdmission repertoireAdmission');
  const c=facts.get(e.claimId),s=sources.get(e.claimId),w=world.get(e.dossierId);
  if(!c||!s||!w||!e.entryId.startsWith('magic-atlas-')||!books.includes(e.bookId)||!unique(e.tags)||!e.tags.length||e.tags.some(t=>typeof t!=='string'||!t.trim())||!e.result||!e.voice)throw Error('Unresolved atlas entry');
  if(c.claimType!=='magic'||c.entityId!==e.dossierId||s.entityId!==e.dossierId||w.domain!=='magic'||!w.claimIds.includes(e.claimId)||s.profileSource!==w.source||!cards.some(c=>c.id===e.dossierId&&c.kind==='world'))throw Error('Atlas dossier mismatch');
  if(c.claimSummary!==e.summary||s.summary!==e.summary||s.evidenceType!==e.voice||!tracked(s.profileSource).includes(e.summary))throw Error('Atlas source prose drift');
  if(c.safeVisibleFromBook!==e.bookId||c.firstAppearsBook!==e.bookId||c.spoilerGate?.visibleFromBook!==e.bookId||!same(s.bookGates,[e.bookId]))throw Error('Atlas disclosure leak');
  if(e.gameAdmission!=='not-admitted'||e.knowledgeAdmission!=='not-granted'||e.repertoireAdmission!=='not-granted')throw Error('Unreviewed knowledge or repertoire grant');
  if(!e.sourcePages.length||!unique(e.sourcePages)||!same(e.sourcePages,s.sourcePages)||!same(e.sourcePages,c.evidenceRefs.map(r=>r.pageTextPath)))throw Error('Atlas evidence membership mismatch');
  for(const r of c.evidenceRefs){const pg=pages.get(r.pageTextPath);if(!pg||pg.book!==r.bookId||pg.page!==r.page||r.bookId!==e.bookId)throw Error('Atlas source page mismatch');used.add(r.pageTextPath);}
 }
 if(!unique(atlas.reusedClaimIds)||!same(atlas.reusedClaimIds,ledger.reusedClaims.map(c=>c.claimId)))throw Error('Invalid reused atlas evidence');
 for(const r of ledger.reusedClaims){const c=facts.get(r.claimId);if(!c||sources.has(r.claimId)||hash(JSON.stringify(c))!==r.claimSha256||r.summary!==c.claimSummary||r.bookId!==c.safeVisibleFromBook||!same(r.sourcePages,c.evidenceRefs.map(e=>e.pageTextPath))||!tracked(r.source).includes(r.summary))throw Error('Reused evidence changed or double-counted');for(const e of c.evidenceRefs){const pg=pages.get(e.pageTextPath);if(!pg||pg.book!==e.bookId||pg.page!==e.page)throw Error('Reused source mismatch');used.add(e.pageTextPath);}}
 if(used.size!==pages.size)throw Error('Unlinked atlas page evidence');
 return {entries:atlas.entries,reused:ledger.reusedClaims,inputs,facts,world,scope:atlas.scope};
}
export function attachMagicSystemRoutes(cards,atlas){
 for(const id of new Set(atlas.entries.map(e=>e.dossierId))){const card=cards.find(c=>c.id===id);card.routes.push({label:'B283 magic systems and exceptions',path:dir+'whole_bible_expansion_batch_283.md'});}
}
export function renderMagicSystemAtlas(atlas){
 const byTag=new Map();for(const e of atlas.entries)for(const tag of e.tags){if(!byTag.has(tag))byTag.set(tag,[]);byTag.get(tag).push(e);}
 let s='# B283 — Magic systems: evidence and exception atlas\n\n'+atlas.scope+'\n\n**'+atlas.entries.length+' newly structured refinements and '+atlas.reused.length+' unchanged earlier record.** This is an all-book editorial reference in English. A book gate is not scene permission, NPC knowledge or a complete personal repertoire.\n\n[Evidence review](production/b274-b283-evidence-review.json) · [Machine-readable atlas](production/magic-system-atlas.json) · [Package status](production/STAV_BIBLE_PO_B283.md) · [Earlier magic cases](whole_bible_expansion_batch_263.md) · [Earlier canon guide](magic_warrens_users_canon_bible.md).\n\n## Topics\n\n| Topic | Source-bound refinements |\n| --- | ---: |\n';
 for(const id of new Set(atlas.entries.map(e=>e.dossierId))){const w=atlas.world.get(id);s+='| ['+w.name+']('+w.source.replace(dir,'')+') | '+atlas.entries.filter(e=>e.dossierId===id).length+' |\n';}
 s+='\n## Powers, mechanisms and exception tags\n\nTags are navigation aids, not an asserted metaphysical hierarchy or rules of equivalence.\n\n| Tag | Exact evidence entries |\n| --- | --- |\n';
 for(const [tag,rows] of [...byTag].sort((a,b)=>a[0].localeCompare(b[0])))s+='| '+tag+' | '+rows.map(e=>'['+e.bookId+': '+e.entryId.replace('magic-atlas-','')+'](#'+e.entryId+')').join('; ')+' |\n';
 s+='\n## Evidence entries\n\n';
 for(const e of atlas.entries){const c=atlas.facts.get(e.claimId),w=atlas.world.get(e.dossierId);s+='### '+e.entryId+'\n\n'+e.summary+'\n\n- **Source:** `'+e.bookId+'`, extraction pages '+c.evidenceRefs.map(r=>r.page).join(', ')+'.\n- **Voice:** '+e.voice+'.\n- **Result status:** `'+e.result+'`.\n- **Claim:** `'+e.claimId+'`; [chapter]('+w.source.replace(dir,'')+').\n- **Disclosure:** `'+e.bookId+'`; game, viewpoint knowledge and repertoire admission are not granted.\n\n';}
 s+='## Reused earlier evidence\n\n';for(const r of atlas.reused)s+='- ['+r.claimId+']('+r.source.replace(dir,'')+') — `'+r.bookId+'`. '+r.summary+' This existing record is not counted again.\n';
 return s+'\n## Outstanding boundaries\n\nThe atlas is not a full list of all warrens or a new certification of every older dossier. Rumour, cosmology, diagnosis, warning and observed action retain their different statuses. OCR spelling in the Path of the Sky passage has not received visual page verification. Further capability histories belong to B284–B293; numerical mechanics and invented effects belong to game/.\n';
}
