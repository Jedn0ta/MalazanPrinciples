import {assertBibleSource,hash} from './bible-core.mjs';
import {headingAnchor} from './world-catalog.mjs';
const dir='work/malazan_design/';
export function loadSceneCatalogs(read,baseCards=[]){
 const inputs=new Map(),cards=[],ids=new Set(baseCards.map(c=>c.id)),domains=new Set();
 const tracked=p=>{assertBibleSource(p);if(!p.startsWith(dir)||p.includes('..')||p.includes('\\'))throw Error('Scene source outside bible: '+p);const s=read(p);inputs.set(p,hash(s));return s;};
 const registry=JSON.parse(tracked(dir+'production/scene-catalogs.json'));
 if(registry.schemaVersion!==1||!Array.isArray(registry.catalogs))throw Error('Invalid scene registry');
 for(const r of registry.catalogs){
  if(!/^[a-z][a-z-]+$/.test(r.domain)||domains.has(r.domain)||!r.label||!r.batch)throw Error('Invalid scene domain');domains.add(r.domain);
  const text=tracked(r.source),anchors=new Map(),usedAnchors=new Set(),records=[];
  // Count every heading, including preceding levels, to preserve GitHub duplicate anchors.
  for(const m of text.matchAll(/^(#{1,6}) (.+)\r?\n([\s\S]*?)(?=^#{1,6} |$(?![\s\S]))/gm)){
   const base=headingAnchor(m[2]);let n=anchors.get(base)||0;
   while(usedAnchors.has(base+(n?'-'+n:'')))n++;
   anchors.set(base,n+1);usedAnchors.add(base+(n?'-'+n:''));
   if(m[1]!=='###')continue;
   const body=m[3].trim(),fields=new Map([...body.matchAll(/^- \*\*([^*]+):\*\* (.+)$/gm)].map(x=>[x[1],x[2].trim()]));
   const catalogId=fields.get('Catalog ID')?.replace(/^`|`$/g,''),gate=fields.get('Book gate'),state=fields.get('Evidence state')?.replace(/^`|`$/g,''),claim=fields.get('Book-supported claim'),locator=fields.get('Locator');
   if(!/^[a-z0-9][a-z0-9-]+$/.test(catalogId||'')||!gate||!state||!claim||!locator)throw Error('Incomplete scene record: '+r.source+' '+m[2]);
   const id='scene-'+r.domain+'-'+catalogId;if(ids.has(id))throw Error('Duplicate scene ID: '+id);ids.add(id);
   const pageTextPaths=[...new Set([...body.matchAll(/\.\.\/source_cache\/[^)\s]+/g)].map(x=>'work/'+x[0].slice(3)))];
   if(!pageTextPaths.length||pageTextPaths.some(p=>!/^work\/source_cache\/malazan_text_pages\/[^/]+\/p\d+\.txt$/.test(p)))throw Error('Invalid scene evidence locator: '+id);
   const observer=[...fields].filter(([k])=>/observer|perspective|evidence type|speaker|actors|owner/i.test(k)).map(([k,v])=>k+': '+v).join('\n');
   records.push({id,catalogId,name:m[2],kind:'scene',domain:r.domain,domainLabel:r.label,type:r.label,tier:'existing-scene-record',attestedBooks:gate,anchor:locator.replace(/;.*$/,''),depth:'Existující scénový záznam; není samostatnou entitou ani novým obsahovým auditem. Hranice knih, hlas svědectví a původní omezení zůstávají v textu.',source:r.source,bodySource:r.source,body,bodyKind:'scene',sourceGroup:text.slice(0,m.index).match(/^## .+$/gm)?.at(-1)?.slice(3)||'',claim,observer,evidenceState:state,pageTextPaths,routes:[{label:r.label+' — '+catalogId,path:r.source+'#'+base+(n?'-'+n:''),heading:m[2]}]});
  }
  if(records.length!==r.expectedRecords)throw Error('Scene inventory changed: '+r.domain);
  cards.push(...records);
 }
 return {cards,inputs,counts:Object.fromEntries(registry.catalogs.map(r=>[r.domain,cards.filter(c=>c.domain===r.domain).length]))};
}
