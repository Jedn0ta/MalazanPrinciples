import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
export const hash = text => crypto.createHash('sha256').update(text.replace(/\r\n/g,'\n')).digest('hex');
export const slug = s => s.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
export const books = ['gotm','dhg','moi','hoc','mt','bh','rg','tth','dod','tcg'];
export function parseCharacters(text) {
 let tier=''; const rows=[];
 for(const line of text.split('\n')) {
  if(line.startsWith('## tier_')) tier=line.slice(3).replace(/ \(.*$/,'');
  if(!tier || !line.startsWith('| ') || line.startsWith('| Identity') || line.startsWith('| ---')) continue;
  const cells=line.split('|').slice(1,-1).map(s=>s.trim());
  if(cells.length!==5) throw Error('Unexpected catalog row: '+line);
  rows.push({id:'character-'+slug(cells[0]),name:cells[0],kind:'character',tier,type:cells[1],attestedBooks:cells[2],anchor:cells[3],depth:cells[4],source:'work/malazan_design/named_character_information_catalog.md'});
 }return rows;
}
export function parsePlaces(text) {
 return [...text.matchAll(/^### (.+)\r?\n([\s\S]*?)(?=^#{1,3} |$(?![\s\S]))/gm)].map(m=>({id:'place-'+slug(m[1]),name:m[1],kind:'place',tier:'first-pass-location',type:'place-or-grouped-location',attestedBooks:'See source; not a spoiler gate',anchor:'See source',depth:'First-pass inventory; use geography closure and scene catalog for claims.',source:'work/malazan_design/places_geography_canon_bible.md',body:m[2].trim()}));
}
export function sourcePath(root, relative) {
 assertBibleSource(relative);
 const resolved=path.resolve(root,relative); const rel=path.relative(root,resolved);
 if(rel.startsWith('..')||path.isAbsolute(rel))throw Error('Source outside repository');assertBibleSource(rel);return resolved;
}
export function assertBibleSource(relative) {
 const normalized=path.posix.normalize(relative.replaceAll('\\','/')).toLowerCase();
 if(normalized==='game'||normalized.startsWith('game/'))throw Error('Game adaptation cannot be a bible source: '+relative);
}
export function impact(root, briefs, changed=[]) {
 return briefs.map(b=>{
  const reasons=[];
  for(const d of b.dependencies) {
   const file=sourcePath(root,d.path);
   if(changed.includes(d.path)||changed.includes(d.claimId)) reasons.push('changed: '+(d.claimId||d.path));
   if(!fs.existsSync(file))reasons.push('unavailable: '+d.path);
   else if(hash(fs.readFileSync(file,'utf8'))!==d.sha256)reasons.push('fingerprint: '+d.path);
  }
  return {id:b.id,status:reasons.length?'requires-review':b.status,assets:b.assets,reasons};
 });
}
export function validateBrief(b) {
 const errors=[];
 for(const k of ['id','entity','scene','profile','status'])if(!b[k])errors.push('missing '+k);
 const targetBook=b.targetBook??b.readerBook;
 if(!books.includes(targetBook))errors.push('invalid targetBook');
 if(b.targetBook&&b.readerBook&&b.targetBook!==b.readerBook)errors.push('conflicting book boundaries');
 if(!['draft','ready','blocked','created','checked','requires-review'].includes(b.status))errors.push('invalid status');
 if(!['postcard-photoreal','darujhistan-detailed-3d','rpg-bg2-inspired','legacy-pixelart'].includes(b.profile))errors.push('invalid profile');
 for(const k of ['facts','unknowns','choices','requiredElements','dependencies','assets'])if(!Array.isArray(b[k]))errors.push('missing array '+k);
 for(const f of b.facts||[]) {
  if(!books.includes(f.book)||books.indexOf(f.book)>books.indexOf(targetBook))errors.push('unsafe book '+f.id);
  if(!f.source||!f.locator||!f.evidenceType||!f.perspective)errors.push('incomplete evidence '+f.id);
  if(!['direct-scene-review','existing-audit'].includes(f.verification))errors.push('invalid verification '+f.id);
  if(!(b.dependencies||[]).some(d=>d.path===f.source))errors.push('untracked source '+f.id);
 }
 for(const u of b.unknowns||[])if(!['not-reviewed','not-found-in-reviewed-scenes','conflicting','source-unavailable','unknown-after-scoped-audit'].includes(u.status)||!u.scope)errors.push('unscoped unknown');
 for(const c of b.choices||[])if(!['production-proposal','user-approved-direction','scope-definition'].includes(c.status)||!c.text)errors.push('invalid production choice');
 if(!(b.requiredElements||[]).length)errors.push('no acceptance criteria');
 if(b.status==='ready'&&(b.unknowns||[]).some(u=>u.blocking))errors.push('blocking unknown marked ready');
 if(!(b.dependencies||[]).length)errors.push('no dependencies');
 for(const d of b.dependencies||[])if(!/^[a-f0-9]{64}$/.test(d.sha256||''))errors.push('invalid fingerprint');
 return errors;
}
