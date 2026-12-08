import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import vm from 'node:vm';
import {books} from './bible-core.mjs';
import {claimGate,digest,buildReaderPack} from './reader-core.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const index=JSON.parse(read('work/malazan_design/canon_evidence_index_seed.json'));
const admissions=JSON.parse(read('work/malazan_design/production/reader-claim-review.json'));
const pack=book=>{const c={window:{}};vm.runInNewContext(read('catalog/reader/'+book+'.js'),c);return JSON.parse(JSON.stringify(c.window.MALAZ_READER_PACK));};

test('every book pack contains exactly its approved claims and no editorial fields',()=>{
 let previous=[];
 for(const book of books){
  const actual=pack(book);assert.deepEqual(actual,buildReaderPack(index,admissions,book));
  assert.ok(previous.every(id=>actual.cards.some(c=>c.id===id)));
  for(const c of actual.cards){
   assert.deepEqual(Object.keys(c).sort(),['category','id','refs','text']);
   assert.match(c.id,/^r-[a-f0-9]{20}$/);
   assert.ok(c.refs.every(r=>books.indexOf(r.book)<=books.indexOf(book)));
   assert.doesNotMatch(c.text,/\]\(|https?:\/\//);
  }
  previous=actual.cards.map(c=>c.id);
 }
});

test('all central composite gates follow their latest evidence, not first appearance',()=>{
 for(const c of index.claims){assert.equal(c.safeVisibleFromBook,claimGate(c),c.claimId);assert.equal(c.spoilerGate.visibleFromBook,claimGate(c),c.claimId);}
 const c=index.claims.find(c=>c.claimId==='claim_geography_closure_place_time_power_layers');
 assert.equal(c.firstAppearsBook,'gotm');assert.equal(c.safeVisibleFromBook,'rg');
 assert.ok(!pack('gotm').cards.some(x=>x.text.includes('Letheras changes through surrender')));
});

test('real late identities and outcomes cannot enter early prose, search or identifiers',()=>{
 const early=JSON.stringify(pack('gotm'));
 assert.doesNotMatch(early,/Turudal|Errastas|Ulfas|Ulshun|Unn:|Rucket|Rake's burial|Coral consequences/i);
 // Ordinary prose may discuss prediction; editorial metadata must still be absent.
 assert.doesNotMatch(early,/"(?:future|alias|bodySource|retiredCardIds)"\s*:/i);
 const mt=pack('mt').cards.filter(c=>c.text.startsWith('Unn:'));
 assert.equal(mt.length,1);assert.match(mt[0].text,/harbour-front/);assert.doesNotMatch(mt[0].text,/Gerun|Rucket|killed/);
 assert.ok(pack('rg').cards.some(c=>c.text.startsWith('Unn:')&&c.text.includes('Rucket names Unn')));
 assert.ok(!pack('gotm').cards.some(c=>c.text.includes('Rake to his knees')));
 assert.ok(pack('tth').cards.some(c=>c.text.includes('Rake to his knees')));
});

test('new or changed content fails closed and explicit future gates cannot be weakened',()=>{
 const sample={claimId:'future_identity',claimType:'identity',confidence:'scene-audited',claimSummary:'The late identity.',safeVisibleFromBook:'gotm',spoilerGate:{visibleFromBook:'gotm'},evidenceRefs:[{bookId:'tcg',page:4}]};
 const admission={claimId:sample.claimId,sourceDigest:digest(sample),visibleFromBook:'gotm',text:'Approved prose.'};
 assert.throws(()=>buildReaderPack({claims:[sample]},{entries:[admission]},'gotm'),/precedes evidence/);
 admission.visibleFromBook='tcg';assert.equal(buildReaderPack({claims:[sample]},{entries:[admission]},'gotm').cards.length,0);
 sample.claimSummary='Changed';assert.throws(()=>buildReaderPack({claims:[sample]},{entries:[admission]},'tcg'),/Stale reader review/);
 assert.equal(buildReaderPack({claims:[sample]},{entries:[]},'tcg').cards.length,0);
 sample.evidenceRefs[0].bookId='unknown';assert.equal(claimGate(sample),null);
});

function browser(){
 class Element {constructor(){this.children=[];this.value='';this.textContent='';this.hidden=false;this.selectedOptions=[{textContent:'Test book'}];}append(...n){this.children.push(...n);}replaceChildren(...n){this.children=n;}remove(){this.removed=true;}removeAttribute(name){delete this[name];}}
 const ids=Object.fromEntries(['book','load','status','workspace','search','count','list','detail','source-export'].map(k=>[k,new Element()]));ids.workspace.hidden=true;
 const head=new Element(),events={},context={window:{addEventListener:(name,fn)=>events[name]=fn},location:{hash:''},document:{getElementById:id=>ids[id],createElement:()=>new Element(),head}};
 vm.createContext(context);vm.runInContext(read('catalog/reader.js'),context);
 const finish=(script,book)=>{vm.runInContext(read('catalog/reader/'+book+'.js'),context);script.onload();};
 return {ids,head,events,context,finish};
}

test('reader starts empty; unknown hashes and search never resolve global aliases',()=>{
 const {ids,head,events,context,finish}=browser();assert.equal(head.children.length,0);
 ids.load.onclick();assert.equal(head.children.length,0);
 ids.book.value='gotm';ids.load.onclick();finish(head.children.at(-1),'gotm');
 assert.equal(ids.workspace.hidden,false);assert.equal(ids.list.children.length,pack('gotm').cards.length);
 assert.equal(ids['source-export'].href,'book-sources/gotm.json');assert.equal(ids['source-export'].hidden,false);
 context.location.hash='#character-turudal-brizad';events.hashchange();
 assert.equal(ids.detail.children.length,1);assert.match(ids.detail.children[0].textContent,/Vyberte/);
 ids.search.value='Rucket';ids.search.oninput();assert.equal(ids.list.children.length,0);
 context.location.hash='#%invalid';events.hashchange();assert.equal(ids.detail.children.length,1);
});

test('downgrade clears details, counts and search immediately; stale loads cannot restore spoilers',()=>{
 const {ids,head,events,context,finish}=browser();
 ids.book.value='tcg';ids.load.onclick();finish(head.children.at(-1),'tcg');
 const late=pack('tcg').cards.find(c=>c.text.includes('Korabas is the Eye'));
 context.location.hash='#'+late.id;events.hashchange();assert.ok(ids.detail.children.some(n=>n.textContent.includes('Eye of Abnegation')));
 ids.search.value='Korabas';ids.book.value='gotm';ids.book.onchange();
 assert.equal(ids.workspace.hidden,true);assert.equal(ids.detail.children.length,0);assert.equal(ids.count.textContent,'');assert.equal(ids.search.value,'');
 assert.equal(ids['source-export'].hidden,true);assert.equal(ids['source-export'].href,undefined);
 ids.book.value='tcg';ids.load.onclick();const stale=head.children.at(-1);
 ids.book.value='gotm';ids.load.onclick();const current=head.children.at(-1);
 finish(current,'gotm');finish(stale,'tcg');
 assert.equal(ids.list.children.length,pack('gotm').cards.length);assert.equal(context.window.MALAZ_READER_PACK,undefined);
 assert.ok(!ids.detail.children.some(n=>n.textContent.includes('Eye of Abnegation')));
 events.pageshow({persisted:true});assert.equal(ids.workspace.hidden,true);assert.equal(ids.book.value,'');
});

test('failed reader load stays empty and default HTML never imports full editorial data',()=>{
 const {ids,head}=browser();ids.book.value='tcg';ids.load.onclick();head.children.at(-1).onerror();assert.equal(ids.workspace.hidden,true);assert.equal(ids.list.children.length,0);
 const html=read('catalog/index.html');assert.doesNotMatch(html,/<script[^>]+(?:data|loader|app)\.js/);
 assert.match(html,/reader\.js/);assert.match(html,/editor\.html/);
 assert.match(read('catalog/editor.html'),/data\.js/);
});
