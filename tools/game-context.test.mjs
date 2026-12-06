import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {buildBookSources,buildGameContext} from './game-context.mjs';
import {validateBrief,books} from './bible-core.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const read=p=>JSON.parse(fs.readFileSync(path.join(root,p),'utf8'));
const index=read('work/malazan_design/canon_evidence_index_seed.json'),review=read('work/malazan_design/production/reader-claim-review.json');
const pool=buildBookSources(index,review,'gotm');
// Synthetic review records exercise mechanics; they do not audit an actual new game scene.
function request(){const fact=pool.facts[0];return {targetBook:'gotm',scene:'test scene',viewpoint:'test viewpoint',selections:[{id:fact.id,sceneReview:{factDigest:fact.factDigest,scene:'test scene',viewpoint:'test viewpoint',worldState:'valid-in-scene',knowledge:'observable-in-scene',reviewedBy:'test fixture',reason:'Synthetic scene-check fixture'}}]};}

test('game source pools are book-limited candidates, never a scene-ready context',()=>{
 for(const book of books){const actual=read('catalog/book-sources/'+book+'.json');assert.deepEqual(actual,buildBookSources(index,review,book));assert.equal(actual.sceneReviewRequired,true);assert.equal(actual.purpose,'source-pool-not-generation-context');}
 assert.throws(()=>buildBookSources(index,review,undefined),/Unknown target book/);
 assert.ok(pool.facts.every(f=>f.refs.every(r=>r.book==='gotm')));
});

test('a late-book fact or canonical alias cannot be relabelled for the first-book game',()=>{
 const r=request(),late=buildBookSources(index,review,'tcg').facts.find(f=>f.text.includes('Korabas is the Eye'));
 r.selections[0].id=late.id;r.selections[0].book='gotm';assert.throws(()=>buildGameContext(index,review,r),/unavailable/);
 r.selections[0].id='character-turudal-brizad';assert.throws(()=>buildGameContext(index,review,r),/unavailable/);
});

test('book eligibility alone does not permit a fact in the scene or NPC knowledge',()=>{
 const r=request();delete r.selections[0].sceneReview;assert.throws(()=>buildGameContext(index,review,r),/review/);
 for(const change of [{worldState:'not-yet-valid'},{knowledge:'unknown-to-viewpoint'},{scene:'other scene'},{viewpoint:'other NPC'},{factDigest:'stale'},{reason:''}]){
  const r=request();Object.assign(r.selections[0].sceneReview,change);assert.throws(()=>buildGameContext(index,review,r));
 }
});

test('generation receives only selected immutable facts, not editor metadata or review notes',()=>{
 const r=request();r.selections[0].text='Injected future identity';r.selections[0].aliases=['Future identity'];r.selections[0].sceneReview.reason='Editorial spoiler must not reach generation';r.fullProfile='All-book dossier';
 const out=buildGameContext(index,review,r),text=JSON.stringify(out);
 assert.equal(out.facts.length,1);assert.equal(out.facts[0].text,pool.facts[0].text);assert.equal(out.targetBook,'gotm');
 assert.doesNotMatch(text,/Injected|Future identity|Editorial spoiler|All-book dossier/);
});

test('missing scene or book, no selection and duplicate selection cannot generate context',()=>{
 for(const field of ['targetBook','scene','viewpoint']){const r=request();delete r[field];assert.throws(()=>buildGameContext(index,review,r));}
 const empty=request();empty.selections=[];assert.throws(()=>buildGameContext(index,review,empty));
 const duplicate=request();duplicate.selections.push(duplicate.selections[0]);assert.throws(()=>buildGameContext(index,review,duplicate),/Duplicate/);
});

test('production briefs use targetBook; legacy boundaries cannot override or conflict',()=>{
 const briefs=read('work/malazan_design/production/briefs.json');
 for(const b of briefs){assert.equal(b.targetBook,'gotm');assert.equal(b.readerBook,undefined);assert.deepEqual(validateBrief(b),[]);}
 const b=structuredClone(briefs[0]);b.readerBook='tcg';assert.ok(validateBrief(b).includes('conflicting book boundaries'));
 delete b.readerBook;b.facts[0].book='moi';assert.ok(validateBrief(b).some(e=>e.startsWith('unsafe book')));
 delete b.targetBook;assert.ok(validateBrief(b).includes('invalid targetBook'));
});
