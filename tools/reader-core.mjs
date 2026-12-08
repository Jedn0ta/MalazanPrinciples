import {createHash} from 'node:crypto';
import {books} from './bible-core.mjs';

export const digest = value => createHash('sha256').update(JSON.stringify(value)).digest('hex');
export function claimGate(claim) {
 const gates=[claim.safeVisibleFromBook,claim.spoilerGate?.visibleFromBook,...(claim.evidenceRefs||[]).map(r=>r.bookId)];
 if(!claim.evidenceRefs?.length || gates.some(b=>!books.includes(b)))return null;
 return books[Math.max(...gates.map(b=>books.indexOf(b)))];
}
const categories={state:'Stav postavy',location:'Geografie',character:'Postavy',institution:'Instituce',history:'Historie',magic:'Magie',identity:'Postavy',alias:'Jména',visual:'Vzhled',speechRegister:'Řeč',relationship:'Vztahy',faction:'Společenství',place:'Místa',language:'Jazyky',item:'Předměty',ecology:'Příroda',speciesRace:'Národy a bytosti',peopleCulture:'Kultura',missionEra:'Dějové souvislosti'};
export function buildReaderPack(index,admissions,book) {
 if(!books.includes(book))throw Error('Unknown target book');
 const claims=new Map(index.claims.map(c=>[c.claimId,c]));
 const cards=[];
 for(const a of admissions.entries){
  const c=claims.get(a.claimId);
  // An editorial change requires renewed review; never silently reuse old permission.
  if(!c||a.sourceDigest!==digest(c))throw Error('Stale reader review: '+a.claimId);
  if(c.confidence!=='scene-audited'||!claimGate(c)||!categories[c.claimType])throw Error('Unreviewed reader claim: '+a.claimId);
  if(!books.includes(a.visibleFromBook)||books.indexOf(a.visibleFromBook)<books.indexOf(claimGate(c)))throw Error('Reader gate precedes evidence: '+a.claimId);
  if(typeof a.text!=='string'||!a.text.trim()||/[<>]|\]\(|https?:\/\//i.test(a.text))throw Error('Reader text must be standalone plain prose: '+a.claimId);
  if(books.indexOf(a.visibleFromBook)>books.indexOf(book))continue;
  const refs=c.evidenceRefs.map(r=>({book:r.bookId,page:r.page}));
  if(refs.some(r=>!Number.isInteger(r.page)||r.page<1))throw Error('Invalid reader locator: '+a.claimId);
  // No canonical entity IDs, aliases, raw routes, future fallbacks or editorial metadata.
  cards.push({id:'r-'+digest(c.claimId).slice(0,20),category:categories[c.claimType],text:a.text,refs:[...new Map(refs.map(r=>[r.book+':'+r.page,r])).values()]});
 }
 if(new Set(cards.map(c=>c.id)).size!==cards.length)throw Error('Duplicate reader ID');
 return {schemaVersion:1,book,cards};
}
