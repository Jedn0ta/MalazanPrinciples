import {hash} from './bible-core.mjs';

export function attachReviewCandidates(cards,screen,read){
 if(!screen.sourceFingerprints||!Array.isArray(screen.rows))throw Error('Missing review-screen provenance');
 for(const [source,fingerprint] of Object.entries(screen.sourceFingerprints))if(hash(read(source))!==fingerprint)throw Error('Stale profile screen: '+source);
 const allowed=new Set(['unknowns-without-explicit-review-scope','outcome-may-stop-at-first-extract']);
 for(const row of screen.rows){
  if(!screen.sourceFingerprints[row.source]||!row.signals?.length||row.signals.some(s=>!allowed.has(s)))throw Error('Invalid review-screen candidate');
 }
 for(const card of cards)card.reviewCandidates=screen.rows.filter(row=>row.name.toLowerCase()===card.name.toLowerCase()&&card.routes.some(r=>r.path===row.source)).map(row=>({source:row.source,signals:row.signals,appliesToSelectedBody:card.bodySource===row.source}));
 return {sectionsScreened:screen.sectionsScreened,flaggedSections:screen.flaggedSections,flaggedDeclaredClosed:screen.flaggedDeclaredClosed,cardsWithCandidates:cards.filter(c=>c.reviewCandidates.length).length,meaning:'Wording candidates for reading, not confirmed factual errors or completeness scores.'};
}
