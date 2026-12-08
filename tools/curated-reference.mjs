import {createHash} from 'node:crypto';
import {books,hash,assertBibleSource} from './bible-core.mjs';
import {claimGate} from './reader-core.mjs';
const d='work/malazan_design/',p=d+'production/';
const digest=x=>createHash('sha256').update(JSON.stringify(x)).digest('hex');
const unique=a=>Array.isArray(a)&&new Set(a).size===a.length;
export function loadCuratedReferences(read){
 const inputs=new Map(),tracked=f=>{assertBibleSource(f);if(!f.startsWith(d)||f.includes('..')||f.includes('\\'))throw Error('Invalid curated source');const s=read(f);inputs.set(f,hash(s));return s;},json=f=>JSON.parse(tracked(f));
 const registry=json(p+'curated-reference-register.json'),links=json(p+'chronology-knowledge-register.json'),ledger=json(p+'b314-b363-evidence-review.json'),facts=new Map(json(d+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c]));
 if(registry.schemaVersion!==1||links.schemaVersion!==1||registry.package!=='B314-B363'||links.package!==registry.package||ledger.package!==registry.package||registry.gameAdmission!=='not-admitted')throw Error('Invalid curated package');
 for(const [f,h] of Object.entries(ledger.interpretationDigests))if(digest(json(f))!==h)throw Error('Unreviewed reference interpretation: '+f);
 if(!unique(ledger.references.map(r=>r.claimId)))throw Error('Duplicate curated claim');
 const references=new Map(ledger.references.map(r=>[r.claimId,r]));
 for(const r of references.values()){const c=facts.get(r.claimId);if(!c||c.confidence!=='scene-audited'||digest(c)!==r.sourceDigest||claimGate(c)!==r.visibleFromBook||!['new-primary-review','inherited-scene-review'].includes(r.review))throw Error('Stale curated claim '+r.claimId);if(!tracked(r.source).includes(c.claimSummary))throw Error('Curated source prose mismatch '+r.claimId);}
 if(registry.entries.length!==50||!unique(registry.entries.map(e=>e.batch)))throw Error('Fixed fifty scopes missing or duplicated');
 for(let i=0;i<50;i++){const e=registry.entries[i],batch=314+i;if(e.batch!=='B'+batch||e.source!==d+'whole_bible_expansion_batch_'+batch+'.md'||e.gameAdmission!=='not-admitted')throw Error('Invalid scope numbering or admission');if(e.kind==='curated-reference'&&(!unique(e.claimIds)||!e.claimIds.length||!e.reading||!e.limit||e.claimIds.some(id=>!references.has(id))))throw Error('Incomplete curated chapter');if(e.kind==='book-integration'&&e.book!==books[batch-354])throw Error('Invalid book integration');}
 const timeline=new Map(json(d+'book_event_timeline_seed.json').timeline.map(e=>[e.eventId,e]));
 for(const e of links.chronology){const old=timeline.get(e.eventId);if(!old||digest(old)!==e.sourceDigest||JSON.stringify(old.chronology)!==JSON.stringify(e.chronology)||JSON.stringify(old.linkedClaimIds)!==JSON.stringify(e.claimIds)||old.bookId!==e.book)throw Error('Chronology changed or promoted');}
 const states=new Map(json(p+'relationship-state-register.json').states.map(e=>[e.stateId,e]));
 for(const e of links.relationships)if(digest(states.get(e.stateId))!==e.sourceDigest)throw Error('Stale relationship reference');
 for(const e of [...links.knowledge,...links.chains]){if(!unique(e.claimIds)||!e.claimIds.length||e.claimIds.some(id=>!references.has(id))||e.knowledgeAdmission!=='not-granted'||e.gameAdmission!=='not-admitted')throw Error('Unsafe knowledge or state link');}
 for(const e of links.knowledge)if(!books.includes(e.book)||!e.available||!e.withheld||!e.perspective||e.claimIds.some(id=>books.indexOf(claimGate(facts.get(id)))>books.indexOf(e.book)))throw Error('Knowledge disclosure leak');
 for(const e of links.chains)if(!e.subjectId.startsWith('character-')||e.calendarYear!==null||!e.boundary||!e.transitionKind)throw Error('Unbounded state chain');
 const pages=new Map(ledger.pages.map(pg=>[pg.path,pg]));if(pages.size!==ledger.reviewedPageCount||pages.size!==ledger.pages.length)throw Error('Duplicate primary page');
 const used=new Set();for(const r of ledger.newClaims){const c=facts.get(r.claimId);if(!c||digest(c)!==r.sourceDigest||references.get(r.claimId)?.review!=='new-primary-review')throw Error('Stale primary review');for(const ref of c.evidenceRefs){const pg=pages.get(ref.pageTextPath);if(!pg||pg.book!==ref.bookId||pg.page!==ref.page||!/^[a-f0-9]{64}$/.test(pg.sha256)||ref.sourcePath!=='work/malazan_corpus/'+pg.book+'_pages.jsonl'||pg.path.includes('..'))throw Error('Invalid primary evidence page');used.add(pg.path);}}
 if(used.size!==pages.size)throw Error('Unused primary page');
 return {registry,links,ledger,facts,references,inputs,relationshipStates:states};
}
const sourceLink=s=>s.replace(d,'');
const claimLine=(r,id)=>{const c=r.facts.get(id),ref=r.references.get(id);return '`'+id+'` — disclosure `'+claimGate(c)+'`; '+c.evidenceRefs.map(x=>x.bookId+' p.'+x.page).join(', ')+'; '+ref.review+'; [source]('+sourceLink(ref.source)+').';};
export function renderCuratedReference(r,entry){
 const batch=Number(entry.batch.slice(1));let s='# '+entry.batch+' — '+entry.title+'\n\nAll-book editorial reference. '+r.registry.scope+'\n\n[Evidence review](production/b314-b363-evidence-review.json) · [Current status](production/STAV_BIBLE_PO_B363.md) · [Reference register](production/curated-reference-register.json) · [Chronology and knowledge](production/chronology-knowledge-register.json).\n\n';
 if(entry.kind==='curated-reference'){
  s+='## Reading the evidence\n\n'+entry.reading+'\n\n## Evidence\n\n';
  for(const id of entry.claimIds){const c=r.facts.get(id);s+='### '+id+'\n\n'+c.claimSummary+'\n\n'+claimLine(r,id)+'\n\n**Source voice:** '+[...new Set(c.evidenceRefs.map(x=>x.evidenceSummary))].join('; ')+'.\n\n';}
  if(batch<=323){const book=books[batch-314],cases=r.links.knowledge.filter(k=>k.book===book),events=r.links.chronology.filter(e=>e.book===book);s+='## Local chronology\n\nNarrative order and chronological dependencies are separate fields. Missing dependency means unestablished, not simultaneous.\n\n| Event | Narrative order | Chronologically after |\n| --- | ---: | --- |\n'+events.map(e=>'| `'+e.eventId+'` | '+e.chronology.narrativeOrder+' | '+(e.chronology.chronologicalAfterEventIds.join(', ')||'No dependency supplied')+' |').join('\n')+'\n\n';for(const e of events)s+='- `'+e.eventId+'`: '+e.chronology.relativeDescription+'\n';s+='\n## Perspective limits\n\n';for(const k of cases)s+='### '+k.id+'\n\n**Perspective:** '+k.perspective+'; '+k.evidenceKind+'.\n\n'+k.available+'\n\n**Not granted:** '+k.withheld+'\n\n'+k.claimIds.map(id=>claimLine(r,id)).join('\n')+'\n\n';
   s+='## Linked state chains\n\n';for(const chain of r.links.chains.filter(c=>c.claimIds.some(id=>r.facts.get(id).evidenceRefs.some(x=>x.bookId===book))))s+='### '+chain.id+'\n\n`'+chain.subjectId+'`; '+chain.transitionKind+'. '+chain.boundary+'\n\n'+chain.claimIds.map(id=>'- '+claimLine(r,id)).join('\n')+'\n\n';
   const rs=[...r.relationshipStates.values()].filter(e=>e.bookId===book);if(rs.length){s+='## Relationship stages\n\n';for(const e of rs)s+='- `'+e.stateId+'`: '+e.boundary+' Prior stage: '+(e.priorStateId||'none supplied')+'.\n';s+='\n';}
  }
  return s+'## Source limit\n\n'+entry.limit+' No reference grants game admission, NPC knowledge or universal mechanics.\n';
 }
 const range=entry.kind==='material-index'?[334,342]:entry.kind==='art-writing-index'?[344,352]:[314,352];
 const rows=r.registry.entries.filter(e=>e.kind==='curated-reference'&&Number(e.batch.slice(1))>=range[0]&&Number(e.batch.slice(1))<=range[1]);
 s+='## Linked reference scopes\n\n';for(const row of rows){const ids=entry.book?row.claimIds.filter(id=>r.facts.get(id).evidenceRefs.some(x=>x.bookId===entry.book)):row.claimIds;if(!ids.length)continue;s+='### '+row.batch+' — '+row.title+'\n\n[Chapter]('+sourceLink(row.source)+'). '+row.reading+'\n\n'+ids.map(id=>'- '+claimLine(r,id)).join('\n')+'\n\n**Limit:** '+row.limit+'\n\n';}
 if(entry.kind==='art-writing-index')s+='## English art and writing handoff\n\nSelect a target book, exact scene and viewpoint before drafting. For appearance, distinguish visible clothing, carried objects and bodily state from private motives. For setting, keep observed construction, light and route constraints at their cited location. For speech, retain speaker, listener, register and stated uncertainty. Omit unsupported colours, measurements, alphabets and whole-culture stereotypes. Any invented design or dialogue is adaptation and belongs outside the canonical evidence layer.\n\nA source eligible at a book boundary still needs individual scene-validity and viewpoint review through the existing game-context export. This document contains no generated canonical dialogue or automatic prompt admission.\n\n';
 if(entry.book){s+='## Book integration boundary\n\nMembership here requires an evidence reference in `'+entry.book+'`, not merely a first-appearance or disclosure gate. A composite claim retains its later disclosure gate. This is an editorial index with all-book spoilers, not a filtered source pack. [Complete selected-source inventory](production/coverage-'+entry.book+'-after-b363.md).\n\n';s+='## Perspective and state navigation\n\n[Local chronology and perspective cases](whole_bible_expansion_batch_'+(314+books.indexOf(entry.book))+'.md). Character-state chains in that chapter retain gaps, attributed explanations and scene scope.\n\n';}
 if(batch===363)s+='## Fixed program closure\n\nThe approved B264–B363 list contains 100 scopes. Every listed scope now has an integrated reference or an explicit source limit. This closes that fixed program only. It does not declare the entire Malazan bible exhaustive, resolve every remaining semantic question, recertify every older paragraph, or complete the separate B206–B233 game pilot.\n';
 return s;
}
export function attachCuratedRoutes(cards,r){
 const map=new Map(cards.map(c=>[c.id,c]));
 for(const e of r.registry.entries.filter(e=>e.claimIds)){const ids=new Set(e.subjectIds||[]);for(const id of e.claimIds){const owner=r.facts.get(id).entityId;ids.add(map.has(owner)?owner:'character-'+owner.replaceAll('_','-'));}for(const id of ids){const card=map.get(id);if(card){card.routes??=[];if(!card.routes.some(x=>x.path===e.source))card.routes.push({label:e.batch+' — '+e.title,path:e.source});}}}
 for(const chain of r.links.chains){if(!map.has(chain.subjectId))throw Error('Missing chain subject '+chain.subjectId);const card=map.get(chain.subjectId);card.routes??=[];for(const book of new Set(chain.claimIds.flatMap(id=>r.facts.get(id).evidenceRefs.map(x=>x.bookId)))){const target=d+'whole_bible_expansion_batch_'+(314+books.indexOf(book))+'.md#'+chain.id;if(!card.routes.some(x=>x.path===target))card.routes.push({label:'State chain: '+book+' / '+chain.id,path:target});}}
}
