import {buildReaderPack,digest} from './reader-core.mjs';

// Book scope is a ceiling for game authors, not the player's reading progress.
export function buildBookSources(index,review,targetBook){
 const pack=buildReaderPack(index,review,targetBook);
 return {schema:'malaz-game-book-sources/v1',purpose:'source-pool-not-generation-context',targetBook,sceneReviewRequired:true,
  facts:pack.cards.map(c=>({...c,factDigest:digest(c)}))};
}

export function buildGameContext(index,review,request){
 if(!request||typeof request.scene!=='string'||!request.scene.trim()||typeof request.viewpoint!=='string'||!request.viewpoint.trim())throw Error('A concrete scene and viewpoint are required');
 if(!Array.isArray(request.selections)||!request.selections.length)throw Error('Select and review scene facts before generation');
 const pool=buildBookSources(index,review,request.targetBook);
 const allowed=new Map(pool.facts.map(f=>[f.id,f]));
 const seen=new Set(),facts=[];
 for(const selection of request.selections){
  const fact=allowed.get(selection.id),r=selection.sceneReview;
  // Do not resolve global aliases or explain the future contents of a rejected ID.
  if(!fact)throw Error('Selected fact is unavailable within the target book');
  if(seen.has(fact.id))throw Error('Duplicate selection');seen.add(fact.id);
  if(!r||r.factDigest!==fact.factDigest||r.scene!==request.scene||r.viewpoint!==request.viewpoint)throw Error('Scene review is missing, stale or for a different scene/viewpoint');
  if(r.worldState!=='valid-in-scene'||!['known-to-viewpoint','observable-in-scene'].includes(r.knowledge)||!r.reviewedBy?.trim()||!r.reason?.trim())throw Error('World state and viewpoint knowledge must both be reviewed');
  // Only immutable admitted fact text is forwarded. Editorial review notes and
  // caller-supplied aliases, replacements, URLs or full profiles are not inputs.
  facts.push({id:fact.id,category:fact.category,text:fact.text,refs:fact.refs,factDigest:fact.factDigest});
 }
 return {schema:'malaz-game-generation-context/v1',targetBook:request.targetBook,scene:request.scene,viewpoint:request.viewpoint,
  policy:'Use only these reviewed canon facts. Missing details remain unknown; invented game content must be labelled as adaptation. Do not supplement from later books or full editorial profiles.',facts};
}
