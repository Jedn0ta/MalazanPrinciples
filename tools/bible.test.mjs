import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import vm from 'node:vm';
import {gunzipSync} from 'node:zlib';
import {hash,parseCharacters,parsePlaces,impact,validateBrief,sourcePath} from './bible-core.mjs';
import {attachReviewCandidates} from './profile-review.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const briefs=JSON.parse(fs.readFileSync(path.join(root,'work/malazan_design/production/briefs.json')));
test('real scene carries correct participants and does not quietly include Sorry',()=>{
 const b=briefs.find(x=>x.id==='street-repairs');assert.equal(b.status,'ready');
 for(const name of ['Whiskeyjack','Trotts','Hedge','Fiddler','Mallet'])assert.ok(b.requiredElements.includes(name));
 assert.ok(!b.requiredElements.includes('Sorry'));assert.match(b.scene,/po odchodu Sorry/);
});
test('map reconstruction cannot be marked ready with an unreviewed map',()=>{
 const b=structuredClone(briefs.find(x=>x.id==='darujhistan-block'));b.status='ready';assert.ok(validateBrief(b).includes('blocking unknown marked ready'));
});
test('later-book fact rejected even if the rest of the brief is valid',()=>{
 const b=structuredClone(briefs[0]);b.facts[0].book='moi';assert.ok(validateBrief(b).some(x=>x.startsWith('unsafe book')));
});
test('unscoped absence and unsupported evidence are not accepted',()=>{
 const b=structuredClone(briefs[0]);delete b.unknowns[0].scope;b.facts[0].verification='guessed';assert.ok(validateBrief(b).includes('unscoped unknown'));assert.ok(validateBrief(b).some(x=>x.startsWith('invalid verification')));
});
test('source change marks dependent card and preserves asset references',()=>{
 const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'malaz-test-'));try{
 fs.writeFileSync(path.join(tmp,'source.md'),'before');const b={id:'a',status:'ready',assets:['portrait-v1.png'],dependencies:[{path:'source.md',claimId:'claim-a',sha256:hash('before')}]};
 assert.equal(impact(tmp,[b])[0].status,'ready');assert.equal(impact(tmp,[b],['claim-a'])[0].status,'requires-review');
 fs.writeFileSync(path.join(tmp,'source.md'),'after');const r=impact(tmp,[b])[0];assert.equal(r.status,'requires-review');assert.deepEqual(r.assets,['portrait-v1.png']);
 fs.unlinkSync(path.join(tmp,'source.md'));assert.match(impact(tmp,[b])[0].reasons[0],/unavailable/);
 }finally{fs.rmSync(tmp,{recursive:true});}
});
test('source traversal outside repository rejected',()=>assert.throws(()=>sourcePath(root,'../secret')));

test('game adaptation cannot enter bible through source paths or dependencies',()=>{
 for(const p of ['game/cities/darujhistan/DESIGN.md','./game/README.md','work/../game/README.md','GAME/README.md','game\\README.md',path.join(root,'game/README.md')]){
  assert.throws(()=>sourcePath(root,p),/Game adaptation/);
  const b={id:'blocked-import',status:'ready',assets:[],dependencies:[{path:p,sha256:'0'.repeat(64)}]};
  assert.throws(()=>impact(root,[b]),/Game adaptation/);
 }
 assert.equal(sourcePath(root,'work/malazan_design/BIBLE_INDEX.md'),path.join(root,'work/malazan_design/BIBLE_INDEX.md'));
});
test('all imported identities have unique IDs and places remain separate cards',()=>{
 const c=parseCharacters(fs.readFileSync(path.join(root,'work/malazan_design/named_character_information_catalog.md'),'utf8'));
 assert.equal(c.length,1273);assert.equal(new Set(c.map(x=>x.id)).size,c.length);
 const p=parsePlaces(fs.readFileSync(path.join(root,'work/malazan_design/places_geography_canon_bible.md'),'utf8'));assert.ok(p.some(x=>x.id==='place-darujhistan'));assert.ok(p.length>10);
});
test('generated browser data executes without HTML injection and preserves counts',()=>{
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const data=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));assert.equal(data.manifest.characterCount,1273);assert.ok(data.cards.some(x=>x.id==='character-whiskeyjack'));
});
test('source files are unchanged since briefing and existing cards validate',()=>{
 for(const b of briefs)assert.deepEqual(validateBrief(b),[]);assert.ok(impact(root,briefs).every(x=>x.status!=='requires-review'));
});
test('reviewed B73 corrections override stale longer summaries',()=>{
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const {cards}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
 const card=id=>cards.find(c=>c.id===id);
 for(const id of ['character-t-iam','character-t-morol','character-tak','character-talo-krafar','character-tanal-yathvanar'])assert.equal(card(id).bodySource,'work/malazan_design/character_tier3_profile_batch_73.md');
 assert.match(card('character-talo-krafar').body,/narration explicitly states his death/);
 assert.doesNotMatch(card('character-t-morol').body,/within the Teblor-related group/);
 assert.match(card('character-tak').body,/explicitly untested/);
 assert.match(card('character-tanal-yathvanar').body,/Janath kills Tanal/);
 assert.match(card('character-t-iam').body,/forming manifestation tears apart/);
});
test('browser loader decompresses offline data and loads the application',async()=>{
 const nodes=[];const context={window:{},atob,Uint8Array,Blob,DecompressionStream,Response,document:{createElement:()=>({}),body:{appendChild:n=>nodes.push(n)},getElementById:()=>({})}};
 vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 await vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/loader.js'),'utf8'),context);
 assert.equal(context.window.BIBLE_DATA.cards.length,1296);assert.equal(nodes[0].src,'app.js');
});
test('B74 correction survives identity reconciliation and preserves physical ageing distinction',()=>{
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const {cards}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));const card=id=>cards.find(c=>c.id===id);
 assert.match(card('character-the-mhybe').body,/young, unmarried woman less than a season earlier/);
 assert.equal(card('character-the-seer'),undefined);
 assert.equal(card('character-pannion-seer').bodySource,'work/malazan_design/character_canon_pannion_reconciliation.md');
 assert.equal(card('character-pannion-seer').issues.length,0);
 assert.doesNotMatch(card('character-temper').body,/Temper remains alive and active in late TCG conversations/);
});
test('browser interaction opens gated view, searches and routes a card',()=>{
 class Element {constructor(){this.children=[];this.hidden=false;this.value='';this.textContent='';}append(...n){this.children.push(...n);}replaceChildren(...n){this.children=n;}}
 const ids=Object.fromEntries(['gate','workspace','open','search','kind','review','count','list','detail'].map(k=>[k,new Element()]));ids.workspace.hidden=true;
 const window={addEventListener:()=>{}};const context={window,document:{getElementById:id=>ids[id],createElement:()=>new Element()},location:{hash:'#character-whiskeyjack'}};
 vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);window.BIBLE_DATA=JSON.parse(gunzipSync(Buffer.from(window.BIBLE_PACKED,'base64')));
 vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/app.js'),'utf8'),context);assert.equal(ids.workspace.hidden,true);
 ids.open.onclick();assert.equal(ids.workspace.hidden,false);assert.equal(ids.detail.children[0].textContent,'Whiskeyjack');
 ids.search.value='Whiskeyjack';ids.search.oninput();assert.equal(ids.list.children.length,1);assert.equal(ids.list.children[0].href,'#character-whiskeyjack');
 ids.kind.value='place';ids.kind.onchange();assert.equal(ids.list.children.length,0);
 ids.kind.value='';ids.search.value='The Seer';ids.search.oninput();assert.equal(ids.list.children.length,1);assert.equal(ids.list.children[0].href,'#character-pannion-seer');
 context.location.hash='#character-the-seer';ids.open.onclick();assert.equal(ids.detail.children[0].textContent,'Pannion Seer');
 ids.search.value='Thorn Tissy';ids.search.oninput();assert.equal(ids.list.children.length,1);assert.equal(ids.list.children[0].href,'#character-thom-tissy');
 context.location.hash='#character-thorn-tissy';ids.open.onclick();assert.equal(ids.detail.children[0].textContent,'Thom Tissy');
 ids.search.value='';ids.review.value='candidates';ids.review.onchange();
 assert.equal(ids.list.children.length,window.BIBLE_DATA.manifest.reviewScreen.cardsWithCandidates);
 assert.match(ids.count.textContent,/nikoli potvrzené chyby/);
 const flagged=window.BIBLE_DATA.cards.find(c=>c.reviewCandidates.length);context.location.hash='#'+flagged.id;ids.open.onclick();
 assert.ok(ids.detail.children.some(n=>n.textContent.includes('nikoli potvrzenou chybu')));
 ids.search.value='Tiserra';ids.search.oninput();assert.equal(ids.list.children.length,0);
 ids.review.value='';ids.review.onchange();assert.equal(ids.list.children.length,1);
});

test('review candidates preserve provenance and never imply a confirmed semantic error',()=>{
 const text='profile text',source='work/malazan_design/character_tier3_profile_batch_01.md';
 const row={name:'Example',source,signals:['unknowns-without-explicit-review-scope']};
 const screen={sourceFingerprints:{[source]:hash(text)},rows:[row],sectionsScreened:1,flaggedSections:1,flaggedDeclaredClosed:1};
 const cards=[{name:'Example',bodySource:source,routes:[{path:source}],issues:[],body:'unchanged'}, {name:'Other',routes:[]}];
 assert.throws(()=>attachReviewCandidates(cards,screen,()=>text+'changed'),/Stale profile screen/);
 const summary=attachReviewCandidates(cards,screen,()=>text);assert.equal(summary.cardsWithCandidates,1);
 assert.equal(cards[0].reviewCandidates[0].appliesToSelectedBody,true);assert.equal(cards[0].body,'unchanged');assert.deepEqual(cards[0].issues,[]);assert.deepEqual(cards[1].reviewCandidates,[]);
 cards[0].bodySource='new-reviewed-profile.md';attachReviewCandidates(cards,screen,()=>text);assert.equal(cards[0].reviewCandidates[0].appliesToSelectedBody,false);
 assert.throws(()=>attachReviewCandidates(cards,{...screen,rows:[{...row,source:'untracked.md'}]},()=>text),/Invalid review-screen/);
});

test('B76 preserves disappearing versus dying and conflicting survival testimony',()=>{
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const {cards,manifest}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));const card=id=>cards.find(c=>c.id==='character-'+id);
 for(const id of ['tiserra','toc-the-elder','toes','togg','tomad-sengar'])assert.equal(card(id).bodySource,'work/malazan_design/character_tier3_profile_batch_76.md');
 assert.match(card('tiserra').body,/Torvald Nom's wife/);assert.match(card('tiserra').body,/p1493\.txt/);
 assert.match(card('toc-the-elder').body,/death unconfirmed/);assert.match(card('toc-the-elder').body,/p0271\.txt/);
 assert.match(card('toes').body,/Moon's Spawn burial/);assert.match(card('toes').body,/conflicting report/);assert.match(card('toes').body,/p0346\.txt/);
 assert.match(card('togg').body,/does not identify which one/);assert.match(card('togg').body,/not make Togg the source or patron of that conch/);
 assert.match(card('tomad-sengar').body,/witnessed imprisonment/);assert.match(card('tomad-sengar').body,/Neither passage establishes their escape/);
 const census=JSON.parse(fs.readFileSync(path.join(root,'work/malazan_design/named_character_census.json'))),toes=census.records.find(r=>r.characterId==='toes');
 assert.equal(toes.entityType,'named-person-bridgeburner-squad-mage');assert.ok(toes.lexicalDiscoveryAnchors.some(a=>a.bookId==='gotm'));assert.ok(!toes.sourceAnchors.some(a=>a.bookId==='gotm'));
 const evidence=JSON.parse(fs.readFileSync(path.join(root,'work/malazan_design/production/b76-evidence-review.json')));
 assert.equal(evidence.pages.length,evidence.reviewedPageCount);assert.equal(evidence.pdfInspections.length,2);
 for(const claim of evidence.claimSourceMap)for(const source of claim.sourcePages)assert.ok(evidence.pages.some(p=>p.path===source),'Unread page '+source);
 assert.ok(manifest.sourceFingerprints['work/malazan_design/production/b76-evidence-review.json']);
});

test('B77 routes reviewed outcomes and keeps lexical matches out of character evidence',()=>{
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const {cards,manifest}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
 const card=id=>cards.find(c=>c.id==='character-'+id);
 for(const id of ['touchy','travale','tufty','tugg','tulas-shorn']){
  assert.equal(card(id).bodySource,'work/malazan_design/character_tier3_profile_batch_77.md');
  assert.equal(card(id).reviewCandidates.filter(c=>c.appliesToSelectedBody).length,0);
 }
 assert.match(card('travale').body,/explicitly reports Travale's death/);
 assert.match(card('travale').body,/p0229\.txt/);
 assert.match(card('tugg').body,/speared below the sternum and dying/);
 assert.match(card('tulas-shorn').body,/destruction in the draconic War of Awakening/);
 assert.match(card('tulas-shorn').body,/their inference in conversation/);
 assert.match(card('tufty').body,/does not show the animation process/);
 assert.match(card('touchy').body,/promotes both Touchy and Brethless/);
 const census=JSON.parse(fs.readFileSync(path.join(root,'work/malazan_design/named_character_census.json'))),touchy=census.records.find(r=>r.characterId==='touchy');
 assert.deepEqual(touchy.locallyAttestedBooks,['bh','rg','dod','tcg']);
 assert.ok(touchy.lexicalDiscoveryAnchors.some(a=>a.bookId==='dhg'));
 assert.ok(!touchy.sourceAnchors.some(a=>['dhg','mt'].includes(a.bookId)));
 assert.ok(touchy.preB77Evidence.sourceAnchors.some(a=>a.bookId==='mt'));
 const evidence=JSON.parse(fs.readFileSync(path.join(root,'work/malazan_design/production/b77-evidence-review.json')));
 assert.equal(evidence.pages.length,evidence.reviewedPageCount);
 for(const claim of evidence.claimSourceMap)for(const source of claim.sourcePages)assert.ok(evidence.pages.some(p=>p.path===source),'Unread page '+source);
 assert.ok(manifest.sourceFingerprints['work/malazan_design/production/b77-evidence-review.json']);
});

test('Tissy merge retains evidence and the reviewed profile resolves from the retired spelling',()=>{
 const census=JSON.parse(fs.readFileSync(path.join(root,'work/malazan_design/named_character_census.json'),'utf8'));
 const c=census.records.find(r=>r.characterId==='thom_tissy'),a=census.records.find(r=>r.characterId==='thorn_tissy');
 assert.equal(a.disposition,'alias');assert.equal(a.canonicalCharacterId,c.characterId);assert.equal(a.previousAdjudication.disposition,'named-character');
 assert.deepEqual(c.locallyAttestedBooks,['hoc','bh','rg','dod']);assert.ok(c.directContextAnchors.some(r=>r.bookId==='rg'&&r.page===1034));
 assert.match(c.aliasScope.sourceVariantOrigin,/Already visible in supplied PDF/);
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const data=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
 assert.ok(!data.cards.some(r=>r.id==='character-thorn-tissy'));
 assert.equal(data.cards.find(r=>r.id==='character-thom-tissy').bodySource,'work/malazan_design/character_tier3_profile_batch_75.md');
});

test('B74 and B75 carry the expanded scene evidence into the generated cards',()=>{
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const {cards,manifest}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
 const body=id=>cards.find(c=>c.id==='character-'+id).body;
 for(const id of ['thenik-the-shattered','theradas-buhn','thom-tissy','thurule'])assert.equal(cards.find(c=>c.id==='character-'+id).bodySource,'work/malazan_design/character_tier3_profile_batch_75.md');
 assert.match(body('theradas-buhn'),/p1208\.txt/);assert.doesNotMatch(body('theradas-buhn'),/no later individual outcome is established/);
 assert.match(body('thurule'),/p0167\.txt/);assert.doesNotMatch(body('thurule'),/excerpt does not establish victory/);
 assert.match(body('tavos-pond'),/p0475\.txt/);assert.match(body('temper'),/p0727\.txt/);assert.match(body('the-mhybe'),/p1111\.txt/);
 const evidence=JSON.parse(fs.readFileSync(path.join(root,'work/malazan_design/production/b74-b75-evidence-review.json'),'utf8'));
 assert.equal(evidence.reviewedPageCount,evidence.pages.length);assert.equal(evidence.pdfInspections.length,2);
 for(const claim of evidence.claimSourceMap)for(const source of claim.sourcePages)assert.ok(evidence.pages.some(p=>p.path===source),'Unaudited claim page '+source);
 assert.ok(manifest.sourceFingerprints['work/malazan_design/production/b74-b75-evidence-review.json']);
});

test('census merge preserves ledger, resolves alias and excludes lexical noise from accepted anchors',()=>{
 const census=JSON.parse(fs.readFileSync(path.join(root,'work/malazan_design/named_character_census.json'),'utf8'));
 const records=census.records, p=records.find(r=>r.characterId==='pannion_seer'), a=records.find(r=>r.characterId==='the_seer');
 assert.equal(records.length,1600);assert.equal(records.filter(r=>r.disposition==='named-character').length,1273);
 assert.equal(records.filter(r=>r.disposition==='alias').length,89);assert.equal(a.canonicalCharacterId,p.characterId);assert.equal(a.disposition,'alias');
 assert.equal(a.previousAdjudication.disposition,'named-character');assert.ok(a.lexicalDiscoveryAnchors.some(x=>x.bookId==='gotm'&&x.page===13));
 assert.ok(!a.sourceAnchors.some(x=>x.bookId==='gotm'));assert.ok(!p.sourceAnchors.some(x=>x.bookId==='gotm'&&[13,14,366].includes(x.page)));
 assert.deepEqual(p.locallyAttestedBooks,['gotm','moi']);assert.equal(p.aliasScope.identityRevealBook,'moi');
 assert.ok(p.directContextAnchors.some(x=>x.bookId==='moi'&&x.page===1119));assert.ok(!p.searchAliases.includes('The Seer'));
 for(const r of records.filter(r=>r.disposition==='alias')){
  const seen=new Set();let target=r;
  while(target?.disposition==='alias'){assert.ok(!seen.has(target.characterId),'Alias cycle '+r.characterId);seen.add(target.characterId);target=records.find(t=>t.characterId===target.canonicalCharacterId);}
  assert.equal(target?.disposition,'named-character','Dangling alias '+r.characterId);
 }
 const counts={};for(const r of records)counts[r.status]=(counts[r.status]||0)+1;assert.deepEqual(census.summary.statusCounts,counts);
 const tiers={};for(const r of records.filter(r=>r.disposition==='named-character'))tiers[r.importanceTier]=(tiers[r.importanceTier]||0)+1;assert.deepEqual(census.summary.importanceTierCounts,tiers);
});
