import './b383-b387.test.mjs';
import './b379-b382.test.mjs';
import './b374-b378.test.mjs';
import './b364-b373.test.mjs';
import './b314-b363.test.mjs';
import {CURRENT} from './current-release.mjs';
import './b294-b313.test.mjs';
import './b284-b293.test.mjs';
import './b274-b283.test.mjs';
import './b264-b273.test.mjs';
import './b254-b263.test.mjs';
import './b244-b253.test.mjs';
import './b234-b243.test.mjs';
import './b186-b195.test.mjs';
import test from 'node:test';
import './b196-b205.test.mjs';
import './reader.test.mjs';
import './game-context.test.mjs';
import './b91-b100.test.mjs';
import './b101-b110.test.mjs';
import './b111-b120.test.mjs';
import './b121-b130.test.mjs';
import './b131-b140.test.mjs';
import './b141-b150.test.mjs';
import './b151-b165.test.mjs';
import './b166-b185.test.mjs';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import vm from 'node:vm';
import {gunzipSync} from 'node:zlib';
import {hash,parseCharacters,parsePlaces,impact,validateBrief,sourcePath} from './bible-core.mjs';
import {attachReviewCandidates} from './profile-review.mjs';
import {loadWorldCatalog,attachWorldRelationships} from './world-catalog.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const briefs=JSON.parse(fs.readFileSync(path.join(root,'work/malazan_design/production/briefs.json')));
test('B81 source review reaches all five cards while retaining prior records and admission boundaries',()=>{
 const dir='work/malazan_design/',file=dir+'character_tier3_profile_batch_81.md';
 const read=p=>fs.readFileSync(path.join(root,p),'utf8');
 const census=JSON.parse(read(dir+'named_character_census.json'));
 const ledger=JSON.parse(read(dir+'production/b81-evidence-review.json'));
 const claims=JSON.parse(read(dir+'canon_evidence_index_seed.json')).claims;
 const admitted=new Set(JSON.parse(read(dir+'production/reader-claim-review.json')).entries.map(e=>e.claimId));
 const context={window:{}};vm.runInNewContext(read('catalog/data.js'),context);
 const {cards,manifest}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
 for(const id of ['vaneb','varandas','varat_taun','vastly_blank','vedith']){
  const record=census.records.find(r=>r.characterId===id);
  assert.equal(record.preB81Evidence.characterId,id);
  assert.equal(record.disposition,record.preB81Evidence.disposition);
  assert.equal(record.reviewedProfile.source,file);
  assert.equal(cards.find(c=>c.id==='character-'+id.replaceAll('_','-')).bodySource,file);
 }
 assert.equal(new Set(ledger.pages.map(p=>p.path)).size,ledger.reviewedPageCount);
 for(const c of ledger.claimSourceMap){
  const central=claims.find(x=>x.claimId===c.claimId);
  assert.equal(central.claimSummary,c.summary);
  assert.deepEqual(central.evidenceRefs.map(e=>e.pageTextPath),c.sourcePages);
  assert.equal(central.safeVisibleFromBook,c.bookGates.at(-1));
  assert.ok(!admitted.has(c.claimId),'No automatic scene-context admission');
  for(const p of c.sourcePages)assert.ok(ledger.pages.some(e=>e.path===p),'Unreviewed source '+p);
 }
 assert.ok(manifest.sourceFingerprints[dir+'production/b81-evidence-review.json']);
 const body=id=>cards.find(c=>c.id==='character-'+id).body;
 assert.match(body('varandas'),/female undead Jaghut/);
 assert.match(body('varat-taun'),/book title here, not evidence/);
 assert.match(body('vedith'),/unit name, not a living reappearance/);
 assert.match(body('vastly-blank'),/tendon belongs to the Dal Honese speaker Reliko/);
});

test('B81 fixes the recovered B80 commander comparison in profile and both evidence layers',()=>{
 const dir='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,dir+p),'utf8');
 const ledger=JSON.parse(read('production/b80-evidence-review.json'));
 const local=ledger.claimSourceMap.find(c=>c.claimId==='b80-unnutal-hebaz-later-reputation');
 const central=JSON.parse(read('canon_evidence_index_seed.json')).claims.find(c=>c.claimId===local.claimId);
 assert.match(local.summary,/his commander Yan Tovis/);
 assert.equal(central.claimSummary,local.summary);
 assert.ok(read('character_tier3_profile_batch_80.md').includes(local.summary));
 assert.deepEqual(central.evidenceRefs.map(r=>r.page),[1496,1497]);
 assert.equal(central.safeVisibleFromBook,'bh');
});

test('B80 reconciles Urual without losing provenance or selecting the alias stub as the profile',()=>{
 const dir='work/malazan_design/';
 const census=JSON.parse(fs.readFileSync(path.join(root,dir+'named_character_census.json')));
 const record=id=>census.records.find(r=>r.characterId===id);
 assert.equal(record('urual').disposition,'alias');
 assert.equal(record('urual').canonicalCharacterId,'urugal_the_woven');
 assert.equal(record('urual').preB80Evidence.disposition,'named-character');
 assert.equal(record('urugal_the_woven').disposition,'named-character');
 for(const name of ['Urual','Urugal','Mossy Bone'])assert.ok(record('urugal_the_woven').searchAliases.includes(name));
 assert.deepEqual(record('uru_hela').locallyAttestedBooks,['hoc','bh','rg']);
 assert.deepEqual(record('ursto_hoobutt').locallyAttestedBooks,['mt','rg','dod']);
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const data=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
 const card=id=>data.cards.find(c=>c.id==='character-'+id);
 assert.equal(card('urual'),undefined);
 assert.equal(data.redirects.find(r=>r.from==='character-urual').to,'character-urugal-the-woven');
 for(const id of ['unnutal-hebaz','ursto-hoobutt','uru-hela','urugal-the-woven'])assert.equal(card(id).bodySource,dir+'character_tier3_profile_batch_80.md');
 assert.match(card('urugal-the-woven').body,/Sister Freedom/);
 assert.match(card('unnutal-hebaz').body,/A woman/);
 assert.match(card('uru-hela').body,/A woman/);
 assert.match(card('uru-hela').body,/explicitly ends her heartbeat/);
 assert.match(card('pinosel').body,/does not confirm recovery/);
 assert.doesNotMatch(card('pinosel').body,/leaves her alive among/);
});

test('B80 evidence keeps revelations and terminal uncertainty attached to their books',()=>{
 const dir='work/malazan_design/';
 const ledger=JSON.parse(fs.readFileSync(path.join(root,dir+'production/b80-evidence-review.json')));
 const index=JSON.parse(fs.readFileSync(path.join(root,dir+'canon_evidence_index_seed.json')));
 assert.equal(ledger.reviewedPageCount,187);assert.equal(new Set(ledger.pages.map(p=>p.path)).size,187);
 assert.equal(ledger.claimSourceMap.length,28);
 const claim=id=>index.claims.find(c=>c.claimId==='b80-'+id);
 assert.equal(claim('urual-identity-redirect').entityId,'urugal_the_woven');
 for(const [id,book] of [['ursto-hoobutt-first-read','mt'],['ursto-hoobutt-rg-relationship-and-guardianship','rg'],['ursto-hoobutt-dod-identity','dod'],['uru-hela-bh-malaz-injury','bh'],['uru-hela-rg-death','rg'],['urugal-the-woven-tcg-battle-outcome','tcg'],['pinosel-reading-outcome','dod']])assert.equal(claim(id).safeVisibleFromBook,book,id);
 assert.match(claim('unnutal-hebaz-battle-outcome').claimSummary,/strongly implied/);
 assert.match(claim('ursto-hoobutt-dod-reading-and-outcome').claimSummary,/not a certain permanent death/);
 const order=['gotm','dhg','moi','hoc','mt','bh','rg','tth','dod','tcg'];
 for(const c of ledger.claimSourceMap){
  const registered=index.claims.find(x=>x.claimId===c.claimId);assert.ok(registered,c.claimId);
  assert.equal(registered.claimSummary,c.summary);
  for(const p of c.sourcePages)assert.ok(ledger.pages.some(r=>r.path===p));
  for(const ref of registered.evidenceRefs)assert.ok(order.indexOf(ref.bookId)<=order.indexOf(registered.safeVisibleFromBook));
 }
 assert.ok(ledger.pages.every(p=>/^[a-f0-9]{64}$/.test(p.sha256)));
 assert.ok(ledger.excludedSearchHits.some(h=>h.actualText==='Sourstone'));
 assert.ok(!ledger.claimSourceMap.some(c=>c.character==='Ursto Hoobutt'&&c.sourcePages.some(p=>p.endsWith('/p1027.txt'))));
});

test('B79 keeps the Ulfas historical namesake separate while merging the two Kalam names',()=>{
 const dir='work/malazan_design/';
 const census=JSON.parse(fs.readFileSync(path.join(root,dir+'named_character_census.json')));
 const record=id=>census.records.find(r=>r.characterId===id);
 assert.equal(record('kalam').disposition,'named-character');
 assert.equal(record('kalam_mekhar').disposition,'alias');
 assert.equal(record('kalam_mekhar').canonicalCharacterId,'kalam');
 assert.equal(record('kalam_mekhar').preB79Evidence.disposition,'named-character');
 assert.equal(record('ulfas').disposition,'named-character');
 assert.deepEqual(record('ulfas').directContextAnchors.map(a=>[a.bookId,a.page]),[['hoc',408]]);
 assert.equal(record('ulfas').preB79Evidence.entityType,'named-person-dogslayer-deserter');
 assert.ok(!record('kalam').searchAliases.includes('Ulfas'));
 assert.equal(record('kalam').contextualNameUses[0].namesakeCharacterId,'ulfas');
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const data=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
 const card=id=>data.cards.find(c=>c.id==='character-'+id);
 assert.equal(card('kalam-mekhar'),undefined);assert.ok(card('ulfas'));
 assert.equal(data.redirects.find(r=>r.from==='character-kalam-mekhar').to,'character-kalam');
 assert.ok(!data.redirects.some(r=>r.from==='character-ulfas'));
 assert.equal(card('kalam').bodySource,dir+'character_audit_major_cross_series_batch_05.md');
 assert.ok(card('kalam').routes.some(r=>r.path===dir+'character_canon_bible_bridgeburners.md'&&r.heading==='Kalam Mekhar'));
 assert.ok(card('kalam').aliases.includes('Kalam Mekhar'));
 for(const name of ['ulag-togtil','ulfas','ulshun-pral','ultentha','unn'])assert.equal(card(name).bodySource,dir+'character_tier3_profile_batch_79.md');
});

test('B79 published evidence is unique, gated and linked to reviewed pages and central claims',()=>{
 const dir='work/malazan_design/';
 const ledger=JSON.parse(fs.readFileSync(path.join(root,dir+'production/b79-evidence-review.json')));
 const index=JSON.parse(fs.readFileSync(path.join(root,dir+'canon_evidence_index_seed.json')));
 assert.equal(ledger.reviewedPageCount,160);assert.equal(ledger.pages.length,160);
 assert.equal(new Set(ledger.pages.map(p=>p.path)).size,160);
 assert.equal(new Set(index.claims.map(c=>c.claimId)).size,index.claims.length);
 const order=['gotm','dhg','moi','hoc','mt','bh','rg','tth','dod','tcg'];
 for(const c of ledger.claimSourceMap){
  const indexed=index.claims.find(i=>i.claimId===c.claimId);assert.ok(indexed,c.claimId);
  assert.equal(indexed.claimSummary,c.summary);
  for(const p of c.sourcePages)assert.ok(ledger.pages.some(r=>r.path===p));
  for(const ref of indexed.evidenceRefs)assert.ok(order.indexOf(ref.bookId)<=order.indexOf(indexed.safeVisibleFromBook));
 }
 assert.ok(ledger.pages.every(p=>/^[a-f0-9]{64}$/.test(p.sha256)));
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const {cards,manifest}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
 const body=id=>cards.find(c=>c.id==='character-'+id).body;
 assert.match(body('ulshun-pral'),/continuous life/);assert.match(body('ulshun-pral'),/prediction, not a witnessed completed resettlement/);
 assert.match(body('unn'),/assailant is not named/);assert.match(body('unn'),/Alive in RG/);
 assert.match(body('ultentha'),/female pronouns are not supported/);
 assert.match(body('ulag-togtil'),/not an observed portrait/);
 assert.ok(manifest.sourceFingerprints[dir+'production/b79-evidence-review.json']);
 assert.ok(manifest.sourceFingerprints[dir+'canon_evidence_index_seed.json']);
});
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
 assert.equal(c.length,1260);assert.equal(new Set(c.map(x=>x.id)).size,c.length);
 const p=parsePlaces(fs.readFileSync(path.join(root,'work/malazan_design/places_geography_canon_bible.md'),'utf8'));assert.ok(p.some(x=>x.id==='place-darujhistan'));assert.ok(p.length>10);
});
test('generated browser data executes without HTML injection and preserves counts',()=>{
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const data=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));assert.equal(data.manifest.characterCount,CURRENT.counts.characterCount);assert.ok(data.cards.some(x=>x.id==='character-whiskeyjack'));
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
 assert.equal(context.window.BIBLE_DATA.cards.length,context.window.BIBLE_DATA.manifest.characterCount+context.window.BIBLE_DATA.manifest.placeCount+context.window.BIBLE_DATA.manifest.worldCount+context.window.BIBLE_DATA.manifest.sceneRecordCount);assert.equal(nodes[0].src,'app.js');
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
 const ids=Object.fromEntries(['gate','workspace','open','search','kind','domain','review','count','list','detail'].map(k=>[k,new Element()]));ids.workspace.hidden=true;
 const window={addEventListener:()=>{}};const context={window,document:{getElementById:id=>ids[id],createElement:()=>new Element()},location:{hash:'#character-whiskeyjack'}};
 vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);window.BIBLE_DATA=JSON.parse(gunzipSync(Buffer.from(window.BIBLE_PACKED,'base64')));
 vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/app.js'),'utf8'),context);assert.equal(ids.workspace.hidden,true);
 ids.open.onclick();assert.equal(ids.workspace.hidden,false);assert.equal(ids.detail.children[0].textContent,'Whiskeyjack');
 ids.kind.value='character';ids.search.value='Whiskeyjack';ids.search.oninput();assert.equal(ids.list.children.length,1);assert.equal(ids.list.children[0].href,'#character-whiskeyjack');
 ids.kind.value='place';ids.kind.onchange();assert.equal(ids.list.children.length,0);
 ids.kind.value='character';ids.search.value='The Seer';ids.search.oninput();assert.equal(ids.list.children.length,1);assert.equal(ids.list.children[0].href,'#character-pannion-seer');
 context.location.hash='#character-the-seer';ids.open.onclick();assert.equal(ids.detail.children[0].textContent,'Pannion Seer');
 ids.search.value='Thorn Tissy';ids.search.oninput();assert.equal(ids.list.children.length,1);assert.equal(ids.list.children[0].href,'#character-thom-tissy');
 context.location.hash='#character-thorn-tissy';ids.open.onclick();assert.equal(ids.detail.children[0].textContent,'Thom Tissy');
 ids.search.value='Turudal Brizad';ids.search.oninput();assert.equal(ids.list.children.length,1);assert.equal(ids.list.children[0].href,'#character-errant');
 context.location.hash='#character-turudal-brizad';ids.open.onclick();assert.equal(ids.detail.children[0].textContent,'Errant');
 ids.search.value='Errastas';ids.search.oninput();assert.equal(ids.list.children.length,1);assert.equal(ids.list.children[0].href,'#character-errant');
 context.location.hash='#character-errastas';ids.open.onclick();assert.equal(ids.detail.children[0].textContent,'Errant');
 ids.search.value='Veed';ids.search.oninput();assert.equal(ids.list.children.length,1);assert.equal(ids.list.children[0].href,'#character-taralack-veed');
 context.location.hash='#character-veed';ids.open.onclick();assert.equal(ids.detail.children[0].textContent,'Taralack Veed');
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

test('B78 reconciliation has one god, preserved persona evidence and bounded outcomes',()=>{
 const census=JSON.parse(fs.readFileSync(path.join(root,'work/malazan_design/named_character_census.json')));
 const r=id=>census.records.find(x=>x.characterId===id);
 assert.equal(r('turudal_brizad').disposition,'alias');assert.equal(r('turudal_brizad').canonicalCharacterId,'errant');
 assert.equal(r('turudal_brizad').preB78Evidence.disposition,'named-character');
 assert.equal(r('turudal_brizad').aliasScope.identityRevealBook,'mt');
 assert.equal(r('errant').importanceTier,'tier_1_deep_audited');
 assert.ok(r('twist').lexicalDiscoveryAnchors.some(a=>a.bookId==='gotm'));assert.ok(r('twist').sourceAnchors.every(a=>a.bookId==='moi'));
 for(const id of ['errant','errastas','the_errant_errastas'])assert.ok(!r(id).sourceAnchors.some(a=>a.bookId==='tth'&&a.page===204));
 const context={window:{}};vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);
 const {cards,manifest}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));const card=id=>cards.find(c=>c.id==='character-'+id);
 assert.equal(card('turudal-brizad'),undefined);assert.equal(card('errant').bodySource,'work/malazan_design/character_canon_errant_reconciliation.md');
 for(const id of ['tulip','tumlit','turqa','twist'])assert.equal(card(id).bodySource,'work/malazan_design/character_tier3_profile_batch_78.md');
 assert.match(card('errant').body,/later one-eyed state must not be projected/);assert.match(card('errant').body,/departs southward alive/);
 assert.match(card('tumlit').body,/Nethpara reports/);assert.match(card('turqa').body,/private guard attached to Kimloc/);
 assert.match(card('twist').body,/identifies Twist's sarcophagus/);assert.match(card('tulip').body,/medium-infantry squad group/);
 const evidence=JSON.parse(fs.readFileSync(path.join(root,'work/malazan_design/production/b78-evidence-review.json')));
 assert.equal(evidence.pages.length,evidence.reviewedPageCount);assert.equal(new Set(evidence.pages.map(p=>p.path)).size,evidence.pages.length);
 for(const claim of evidence.claimSourceMap)for(const source of claim.sourcePages)assert.ok(evidence.pages.some(p=>p.path===source),'Unread page '+source);
 assert.ok(manifest.sourceFingerprints['work/malazan_design/production/b78-evidence-review.json']);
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
 assert.equal(records.length,1600);assert.equal(records.filter(r=>r.disposition==='named-character').length,1260);
 assert.equal(records.filter(r=>r.disposition==='alias').length,102);assert.equal(a.canonicalCharacterId,p.characterId);assert.equal(a.disposition,'alias');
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

test('five batches preserve alias provenance and select corrected authorities over old stubs',()=>{
 const dir='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8');
 const census=JSON.parse(read(dir+'named_character_census.json'));
 const alias=census.records.find(r=>r.characterId==='veed');
 assert.equal(alias.disposition,'alias');assert.equal(alias.canonicalCharacterId,'taralack_veed');
 assert.equal(alias.preFiveBatchEvidence.disposition,'named-character');assert.equal(alias.aliasScope.identityRevealBook,'rg');
 const context={window:{}};vm.runInNewContext(read('catalog/data.js'),context);
 const {cards,redirects}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
 assert.equal(cards.filter(c=>c.id==='character-veed').length,0);
 assert.equal(redirects.find(r=>r.from==='character-veed').to,'character-taralack-veed');
 for(const r of census.records.filter(r=>r.preFiveBatchEvidence&&r.disposition==='named-character')){
  const c=cards.find(c=>c.name===r.displayName);assert.equal(c.bodySource,r.reviewedProfile.source);
 }
 const body=name=>cards.find(c=>c.name===name).body;
 assert.match(body('Vedor'),/beheads him/);assert.doesNotMatch(body('Vedor'),/no individual terminal event/);
 assert.match(body('Venaz'),/does not explicitly pronounce him dead/);assert.match(body('Taralack Veed'),/inside him/);
 assert.match(body('Ampelas'),/three Eleint from Emurlahn as surviving/);assert.doesNotMatch(body('Ampelas'),/after release joins the Eleint storm against Korabas/);
 assert.match(body('Anaster'),/female Shield Anvil/);assert.doesNotMatch(body('Anaster'),/Itkovian removes the pain/);
 assert.match(body('Baaljagg'),/distinct undead guardian/);assert.doesNotMatch(body('Baaljagg'),/Returns in undead form/);
});

test('five batch evidence agrees across ledgers, census, manifest and central gates without automatic admission',()=>{
 const dir='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8');
 const claims=JSON.parse(read(dir+'canon_evidence_index_seed.json')).claims;
 const admitted=new Set(JSON.parse(read(dir+'production/reader-claim-review.json')).entries.map(x=>x.claimId));
 const manifest=JSON.parse(read(dir+'production/catalog-manifest.json'));
 const pages=new Map(),ids=new Set();
 for(const b of ['b82','b01','b02','b03','b04']){
  const file=dir+'production/five-'+b+'-evidence-review.json',ledger=JSON.parse(read(file));
  assert.equal(ledger.pages.length,ledger.reviewedPageCount);assert.equal(manifest.sourceFingerprints[file],hash(read(file)));
  for(const p of ledger.pages){assert.match(p.sha256,/^[a-f0-9]{64}$/);if(pages.has(p.path))assert.equal(pages.get(p.path),p.sha256);pages.set(p.path,p.sha256);}
  for(const c of ledger.claimSourceMap){
   assert.ok(!ids.has(c.claimId));ids.add(c.claimId);assert.ok(!admitted.has(c.claimId));
   const indexed=claims.find(x=>x.claimId===c.claimId);assert.equal(indexed.claimSummary,c.summary);
   assert.equal(indexed.safeVisibleFromBook,c.bookGates.at(-1));assert.equal(indexed.spoilerGate.visibleFromBook,c.bookGates.at(-1));
   for(const source of c.sourcePages)assert.ok(ledger.pages.some(p=>p.path===source));
  }
 }
 assert.equal(ids.size,52);assert.equal(pages.size,230);
 const progress=JSON.parse(read(dir+'production/tier3-progress.json'));
 for(const n of ['01','02','03','04','82'])assert.ok(progress.batches.find(b=>b.file.endsWith('batch_'+n+'.md')).status.startsWith('corrected'));
 assert.equal(progress.declaredOpen,0);
});

test('new expansion covers every accepted tier-3 identity and preserves independently gated domain claims',()=>{
 const d='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8');
 const census=JSON.parse(read(d+'named_character_census.json'));
 const progress=JSON.parse(read(d+'production/tier3-progress.json'));
 const names=new Set(progress.batches.flatMap(b=>b.profiles));
 assert.deepEqual(census.records.filter(r=>r.disposition==='named-character'&&r.importanceTier==='tier_3_supporting_recurring'&&!names.has(r.displayName)).map(r=>r.displayName),[]);
 const ledger=JSON.parse(read(d+'production/b83-b84-evidence-review.json')),index=JSON.parse(read(d+'canon_evidence_index_seed.json'));
 const admitted=new Set(JSON.parse(read(d+'production/reader-claim-review.json')).entries.map(e=>e.claimId));
 for(const c of ledger.claimSourceMap){const fact=index.claims.find(x=>x.claimId===c.claimId);assert.ok(fact);assert.equal(fact.claimSummary,c.summary);assert.equal(fact.safeVisibleFromBook,c.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(r=>r.pageTextPath),c.sourcePages);assert.equal(admitted.has(c.claimId),false);}
 const rat=census.records.find(r=>r.characterId==='y_ghatan_rat');assert.deepEqual(rat.locallyAttestedBooks,['bh']);assert.ok(!rat.searchAliases.includes('Baby Smiles'));assert.ok(!rat.searchAliases.includes('Little Koryk'));
 const y=census.records.find(r=>r.characterId==='yedan_derryg');assert.deepEqual(y.locallyAttestedBooks,['rg','dod','tcg']);
 assert.equal(census.records.find(r=>r.characterId==='bern').identityResolution.status,'documented-ambiguity');
 const places=parsePlaces(read(d+'places_geography_canon_bible.md'));for(const id of ['place-kharkanas','place-road-of-gallan','place-first-shore-lightfall'])assert.ok(places.some(p=>p.id===id));
 const context={window:{}};vm.runInNewContext(read('catalog/data.js'),context);const data=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
 for(const name of ledger.profileNames)assert.equal(data.cards.find(c=>c.name===name).bodySource,d+'character_tier3_profile_batch_83.md');
 assert.equal(data.manifest.sourceFingerprints[d+'whole_bible_expansion_batch_84.md'],hash(read(d+'whole_bible_expansion_batch_84.md')));
 assert.equal(JSON.parse(read(d+'production/expansion-backlog.json')).knownContinuationPlanComplete,CURRENT.knownContinuationPlanComplete);
});

test('world registry resolves source sections and keeps evidence outside game admission',()=>{
 const d='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8');
 const base=[...parseCharacters(read(d+'named_character_information_catalog.md')),...parsePlaces(read(d+'places_geography_canon_bible.md'))];
 const world=loadWorldCatalog(read,base);assert.equal(world.cards.length,CURRENT.counts.worldCount);assert.equal(world.relations.length,CURRENT.counts.worldRelationshipCount);
 const all=[...base,...world.cards];attachWorldRelationships(all,world.relations);
 assert.ok(all.find(c=>c.id==='place-icarias').relationships.some(r=>r.target==='world-icarias-memory-engine'));
 const ledger=JSON.parse(read(d+'production/b85-b88-evidence-review.json')),index=JSON.parse(read(d+'canon_evidence_index_seed.json'));
 const admitted=new Set(JSON.parse(read(d+'production/reader-claim-review.json')).entries.map(e=>e.claimId));
 assert.equal(ledger.domainSubjects.length,21);assert.equal(ledger.claimSourceMap.length,56);
 for(const claim of ledger.claimSourceMap){const fact=index.claims.find(c=>c.claimId===claim.claimId);assert.equal(fact.claimSummary,claim.summary);assert.equal(fact.safeVisibleFromBook,claim.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),claim.sourcePages);assert.equal(admitted.has(claim.claimId),false);assert.ok(claim.sourcePages.every(p=>ledger.pages.some(e=>e.path===p)));}
 const early=index.claims.find(c=>c.claimId==='expansion-b86-glass-desert-scavengers-children-names');assert.equal(early.safeVisibleFromBook,'dod');
 const later=index.claims.find(c=>c.claimId==='expansion-b86-glass-desert-scavengers-later-identity-boundary');assert.equal(later.safeVisibleFromBook,'tcg');
});
test('world registry rejects source escape, stale evidence, unknown endpoints and premature relationship gates',()=>{
 const d='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8');
 const base=[...parseCharacters(read(d+'named_character_information_catalog.md')),...parsePlaces(read(d+'places_geography_canon_bible.md'))];
 const registry=d+'production/world-catalog.json',graph=d+'production/world-relationships.json';
 const changed=(file,mutate)=>p=>{const s=read(p);if(p!==file)return s;const data=JSON.parse(s);mutate(data);return JSON.stringify(data);};
 assert.throws(()=>loadWorldCatalog(changed(registry,x=>x.entries[0].source='game/invention.md'),base),/Game adaptation/);
 assert.throws(()=>loadWorldCatalog(changed(registry,x=>x.entries[0].source=d+'../../outside.md'),base),/outside/);
 assert.throws(()=>loadWorldCatalog(changed(registry,x=>x.entries[0].heading='Absent heading'),base),/Missing or ambiguous/);
 assert.throws(()=>loadWorldCatalog(changed(registry,x=>x.entries[0].claimIds=['missing-claim']),base),/Unresolved world evidence/);
 assert.throws(()=>loadWorldCatalog(changed(graph,x=>x.relations[0].to='unknown-card'),base),/Unresolved world relationship/);
 assert.throws(()=>loadWorldCatalog(changed(graph,x=>x.relations[0].visibleFromBook='gotm'),base),/Unsafe relationship/);
});
test('world filter finds dossiers and renders evidence-backed peer links as text',()=>{
 class Element{constructor(){this.children=[];this.value='';this.hidden=true;}append(...xs){this.children.push(...xs);}replaceChildren(...xs){this.children=xs;}set textContent(v){this.text=String(v);}get textContent(){return this.text||'';}}
 const ids=Object.fromEntries(['open','gate','workspace','search','kind','domain','review','count','list','detail'].map(id=>[id,new Element()]));
 const window={addEventListener:()=>{}},context={window,document:{getElementById:id=>ids[id],createElement:()=>new Element()},location:{hash:'#world-icarias-memory-engine'}};
 vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/data.js'),'utf8'),context);window.BIBLE_DATA=JSON.parse(gunzipSync(Buffer.from(window.BIBLE_PACKED,'base64')));
 vm.runInNewContext(fs.readFileSync(path.join(root,'catalog/app.js'),'utf8'),context);ids.open.onclick();assert.equal(ids.detail.children[0].textContent,'Icarias memory engine');
 ids.kind.value='world';ids.kind.onchange();assert.equal(ids.list.children.length,CURRENT.counts.worldCount);ids.search.value='Chal Managal';ids.search.oninput();assert.equal(ids.list.children.length,1);
 const flatten=n=>[n,...n.children.flatMap(flatten)];assert.ok(flatten(ids.detail).some(n=>n.href==='#place-icarias'));
});

test('B89 and B90 distinguish the original commission from later officeholders',()=>{
 const d='work/malazan_design/',read=p=>fs.readFileSync(path.join(root,p),'utf8'),ledger=JSON.parse(read(d+'production/b89-b90-evidence-review.json')),index=JSON.parse(read(d+'canon_evidence_index_seed.json'));
 const admitted=new Set(JSON.parse(read(d+'production/reader-claim-review.json')).entries.map(c=>c.claimId));
 assert.equal(ledger.domainSubjects.length,5);assert.equal(ledger.claimSourceMap.length,14);
 for(const claim of ledger.claimSourceMap){const fact=index.claims.find(c=>c.claimId===claim.claimId);assert.equal(fact.claimSummary,claim.summary);assert.equal(fact.safeVisibleFromBook,claim.bookGates.at(-1));assert.deepEqual(fact.evidenceRefs.map(e=>e.pageTextPath),claim.sourcePages);assert.equal(admitted.has(claim.claimId),false);}
 const commission=index.claims.find(c=>c.claimId==='expansion-b90-human-champions-of-the-k-chain-commission'),later=index.claims.find(c=>c.claimId==='expansion-b90-human-champions-of-the-k-chain-later-officeholders');assert.equal(commission.safeVisibleFromBook,'dod');assert.equal(later.safeVisibleFromBook,'tcg');
});
