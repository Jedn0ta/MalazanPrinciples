import {assertBibleSource,hash} from './bible-core.mjs';
import {headingAnchor} from './world-catalog.mjs';
const dir='work/malazan_design/';
export function attachCharacterBodies(read,characters){
 const inputs=new Map(),cache=new Map();
 const tracked=p=>{assertBibleSource(p);if(!p.startsWith(dir)||p.includes('..')||p.includes('\\'))throw Error('Character body source outside bible: '+p);if(!cache.has(p)){const s=read(p);inputs.set(p,hash(s));cache.set(p,s);}return cache.get(p);};
 const registry=JSON.parse(tracked(dir+'production/character-body-routes.json'));
 if(registry.schemaVersion!==1||!Array.isArray(registry.entries))throw Error('Invalid character body registry');
 const seen=new Set(),map=new Map(characters.map(c=>[c.id,c]));
 for(const r of registry.entries){
  const c=map.get(r.id);
  if(!c||seen.has(r.id)||!['profile','summary','bounded-note'].includes(r.mode)||!r.scopeNote)throw Error('Invalid or duplicate character route: '+r.id);
  seen.add(r.id);
  if(c.body)throw Error('Explicit fallback would overwrite selected profile: '+r.id);
  if(r.mode==='summary'&&(r.heading!==c.name||c.tier!=='tier_4_incidental_or_mentioned'))throw Error('Summary identity or tier mismatch: '+r.id);
  const sections=[...tracked(r.source).matchAll(/^## (.+)\r?\n([\s\S]*?)(?=^## |$(?![\s\S]))/gm)].filter(m=>m[1]===r.heading);
  if(sections.length!==1)throw Error('Missing or ambiguous character body: '+r.id);
  let body=sections[0][2].trim();
  if(r.mode==='bounded-note'){
   if(r.linePrefix!=='- '+c.name+':')throw Error('Invalid bounded note selector: '+r.id);
   const lines=body.split(/\r?\n/).filter(s=>s.startsWith(r.linePrefix));
   if(lines.length!==1)throw Error('Missing or ambiguous bounded note: '+r.id);
   body=lines[0];
  }else if(r.mode==='summary'&&!/\*\*summary:\*\*/.test(body))throw Error('Missing summary: '+r.id);
  else if(r.mode==='profile'&&!/\*\*(identity|identity_and_belonging|first_read):\*\*/.test(body))throw Error('Missing profile: '+r.id);
  if(hash(body)!==r.bodySha256)throw Error('Stale character body route: '+r.id);
  Object.assign(c,{body,bodySource:r.source,bodyKind:r.mode,bodyScope:r.scopeNote});
  (c.routes??=[]).push({label:r.batch+' — '+r.mode,path:r.source+'#'+headingAnchor(r.heading),heading:r.heading});
 }
 return {inputs,routed:seen.size};
}
