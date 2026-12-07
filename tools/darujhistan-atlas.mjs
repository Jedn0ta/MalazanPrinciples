import {hash,books} from './bible-core.mjs';
const d='work/malazan_design/',p=d+'production/';
const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
export function loadDarujhistanAtlas(read,cards){
 const inputs=new Map(),tracked=f=>{const s=read(f);inputs.set(f,hash(s));return JSON.parse(s);};
 const atlas=tracked(p+'darujhistan-textual-atlas.json'),ledger=tracked(p+'b264-b273-evidence-review.json'),index=tracked(d+'canon_evidence_index_seed.json');
 const facts=new Map(index.claims.map(c=>[c.claimId,c])),review=new Map(ledger.claimSourceMap.map(c=>[c.claimId,c]));
 if(atlas.schemaVersion!==1||atlas.package!=='B264-B273'||atlas.gameAdmission!=='not-admitted')throw Error('Invalid atlas scope or admission');
 if(Object.keys(atlas).some(k=>!['schemaVersion','package','sourceScope','gameAdmission','coordinatePolicy','nodes','observations','relations','routes','states','unresolved'].includes(k)))throw Error('Unsupported atlas field');
 for(const field of ['nodes','relations','routes','states','unresolved'])if(!equal(atlas[field],ledger.atlasReview[field]))throw Error('Unreviewed atlas '+field);
 const nodes=new Set(atlas.nodes.map(n=>n.id));
 if(nodes.size!==atlas.nodes.length||atlas.nodes.some(n=>n.coordinates!==null))throw Error('Invalid nodes or invented coordinates');
 if(new Set(atlas.observations.map(o=>o.claimId)).size!==review.size||atlas.observations.length!==review.size)throw Error('Incomplete atlas evidence');
 const ids=new Set(cards.map(c=>c.id));
 for(const o of atlas.observations){
  if(Object.keys(o).sort().join()!==['claimId','dossierId','bookId','summary','gameAdmission'].sort().join())throw Error('Unsupported observation field');
  const c=facts.get(o.claimId),r=review.get(o.claimId);
  if(!c||!r||!ids.has(o.dossierId)||o.gameAdmission!=='not-admitted'||o.summary!==r.summary||o.summary!==c.claimSummary||o.dossierId!==c.entityId||o.dossierId!==r.entityId||o.bookId!==c.safeVisibleFromBook||o.bookId!==c.spoilerGate.visibleFromBook||!equal(r.bookGates,[o.bookId])||!equal(c.evidenceRefs.map(e=>e.pageTextPath),r.sourcePages)||c.evidenceRefs.some(e=>e.bookId!==o.bookId||e.evidenceSummary!==r.evidenceType||!ledger.pages.some(s=>s.book===e.bookId&&s.page===e.page&&s.path===e.pageTextPath)))throw Error('Atlas claim/source/book mismatch: '+o.claimId);
 }
 const relations=new Map();
 for(const r of atlas.relations){
  if(relations.has(r.relationId)||!nodes.has(r.from)||!nodes.has(r.to)||!r.claimIds.length||r.claimIds.some(id=>!review.has(id)))throw Error('Unresolved atlas relation');
  const gate=books[Math.max(...r.claimIds.map(id=>books.indexOf(facts.get(id).safeVisibleFromBook)))];
  if(r.bookId!==gate)throw Error('Premature spatial relation');relations.set(r.relationId,r);
 }
 for(const route of atlas.routes){
  let end;
  for(const id of route.relationIds){const r=relations.get(id);if(!r||r.bookId!==route.bookId||(end&&r.from!==end))throw Error('Broken route or book mismatch');end=r.to;}
 }
 for(const s of atlas.states)if(!nodes.has(s.placeId)||s.claimIds.some(id=>!review.has(id)||facts.get(id).safeVisibleFromBook!==s.bookId))throw Error('Invalid building state');
 return {...atlas,inputs};
}
export function attachDarujhistanRoutes(cards,atlas){
 for(const c of cards)if(c.id==='place-darujhistan'||atlas.observations.some(o=>o.dossierId===c.id))(c.routes??=[]).push({label:'Darujhistan textual atlas and building states',path:d+'whole_bible_expansion_batch_273.md'});
}
export function renderDarujhistanAtlas(a){
 const names=new Map(a.nodes.map(n=>[n.id,n.label])),ref=id=>'[`'+id+'`](canon_evidence_index_seed.json)',obs=new Map(a.observations.map(o=>[o.claimId,o]));
 return '# B273 — Darujhistan textual atlas\n\n'+a.sourceScope+'\n\n[Evidence and fingerprints](production/b264-b273-evidence-review.json) · [Data register](production/darujhistan-textual-atlas.json) · [Approved expansion program](production/B264_B363_PROGRAM.md).\n\n## Reading the atlas\n\nThis is an all-book editorial reference in English. '+a.coordinatePolicy+' Observed local routes are not navigation meshes, public access permissions or knowledge granted to an NPC. Each row has its own book boundary. The first-book city must not inherit the later bar, later interiors or later dock timetable.\n\n## Textual spatial constraints\n\n| From | Relation | To | Book | Evidence and boundary |\n| --- | --- | --- | --- | --- |\n'+a.relations.map(r=>'| '+names.get(r.from)+' | '+r.kind+' | '+names.get(r.to)+' | '+r.bookId+' | '+r.description+' '+r.claimIds.map(ref).join(', ')+' |').join('\n')+'\n\n## Selected traversal sequence\n\n'+a.routes.map(r=>'### '+r.title+'\n\nBook: `'+r.bookId+'`. Actor: '+r.actor+'. '+r.availability+'\n\n'+r.relationIds.map((id,i)=>{const x=a.relations.find(v=>v.relationId===id);return (i+1)+'. '+names.get(x.from)+' → '+names.get(x.to)+': '+x.description;}).join('\n')).join('\n\n')+'\n\n## Building states\n\n| Place | Book | Scene state | Evidence |\n| --- | --- | --- | --- |\n'+a.states.map(s=>'| '+names.get(s.placeId)+' | '+s.bookId+' | '+s.state+' | '+s.claimIds.map(ref).join(', ')+' |').join('\n')+'\n\n## Full evidence observations\n\n'+a.observations.map(o=>'### '+o.claimId+'\n\n'+o.summary+'\n\nBook: `'+o.bookId+'`. '+ref(o.claimId)+'.').join('\n\n')+'\n\n## Explicit limits and exclusions\n\n'+a.unresolved.map(u=>'- **'+u.id+' — '+u.status+':** '+u.description).join('\n')+'\n\n## Counts\n\n'+a.observations.length+' claim-linked observations, '+a.nodes.length+' local place references, '+a.relations.length+' textual spatial relations, '+a.routes.length+' selected route and '+a.states.length+' building-state entries. These overlap: nodes are not newly proven independent buildings, relations are not new claims, and the atlas is not a census of Darujhistan.\n';
}
