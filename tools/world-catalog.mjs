import {books,hash,assertBibleSource} from './bible-core.mjs';
const dir='work/malazan_design/';
export const headingAnchor=s=>s.toLowerCase().replace(/[^\p{L}\p{N}\p{M}_\-\s]/gu,'').replace(/\s/g,'-');
export function loadWorldCatalog(read,baseCards){
 const inputs=new Map();
 const tracked=p=>{assertBibleSource(p);if(!p.startsWith(dir)||p.includes('..')||p.includes('\\'))throw Error('World source outside explicit bible domain: '+p);const text=read(p);inputs.set(p,hash(text));return text;};
 const registry=JSON.parse(tracked(dir+'production/world-catalog.json'));
 const index=JSON.parse(tracked(dir+'canon_evidence_index_seed.json'));
 const facts=new Map(index.claims.map(c=>[c.claimId,c]));
 const cards=[],ids=new Set(baseCards.map(c=>c.id));
 if(registry.schemaVersion!==1||!Array.isArray(registry.entries))throw Error('Invalid world registry');
 for(const entry of registry.entries){
  if(!/^[a-z][a-z0-9-]+$/.test(entry.id)||ids.has(entry.id))throw Error('Duplicate or invalid world ID: '+entry.id);
  if(!entry.name||!entry.domain||!Array.isArray(entry.aliases)||!entry.claimIds?.length)throw Error('Incomplete world entry: '+entry.id);
  ids.add(entry.id);
  const sections=[...tracked(entry.source).matchAll(/^## (.+)\r?\n([\s\S]*?)(?=^## |$(?![\s\S]))/gm)].filter(m=>m[1]===entry.heading);
  if(sections.length!==1)throw Error('Missing or ambiguous world section: '+entry.id);
  const body=sections[0][2].trim();
  const claims=entry.claimIds.map(id=>{const c=facts.get(id);if(!c||c.entityId!==entry.id||!books.includes(c.safeVisibleFromBook)||!c.evidenceRefs?.length)throw Error('Unresolved world evidence: '+id);if(!body.includes(c.claimSummary))throw Error('World section and evidence differ: '+id);return c;});
  const attested=books.filter(b=>claims.some(c=>c.evidenceRefs.some(r=>r.bookId===b)));
  cards.push({id:entry.id,name:entry.name,kind:'world',domain:entry.domain,type:entry.domain,tier:'scene-bounded-world-dossier',aliases:entry.aliases,attestedBooks:attested.join(', ')+'; individual claims retain book gates',anchor:claims[0].evidenceRefs[0].bookId+' p.'+claims[0].evidenceRefs[0].page,depth:'World dossier with attributed evidence. All-book editorial view; separate scene and perspective admission required for game use.',source:entry.source,bodySource:entry.source,body,claimIds:entry.claimIds,routes:[{label:'Dossier: '+entry.name,path:entry.source+'#'+headingAnchor(entry.heading),heading:entry.heading}]});
 }
 const graph=JSON.parse(tracked(dir+'production/world-relationships.json'));
 if(graph.schemaVersion!==1||!Array.isArray(graph.relations))throw Error('Invalid world relationships');
 const relations=graph.relations.map(r=>{
  if(!ids.has(r.from)||!ids.has(r.to)||!r.label||!r.voice||!r.claimIds?.length)throw Error('Unresolved world relationship');
  const claims=r.claimIds.map(id=>{const c=facts.get(id);if(!c)throw Error('Missing relationship claim: '+id);return c;});
  const gate=books[Math.max(...claims.map(c=>books.indexOf(c.safeVisibleFromBook)))];
  if(r.visibleFromBook!==gate||!books.includes(gate))throw Error('Unsafe relationship book boundary');
  return {...r};
 });
 return {cards,inputs,relations};
}
export function attachWorldRelationships(cards,relations){
 const map=new Map(cards.map(c=>[c.id,c]));
 for(const r of relations){const from=map.get(r.from),to=map.get(r.to);if(!from||!to)throw Error('Unknown relationship endpoint');(from.relationships??=[]).push({...r,target:to.id,targetName:to.name,direction:'outgoing'});(to.relationships??=[]).push({...r,target:from.id,targetName:from.name,direction:'incoming'});}
}
