import {books,hash} from './bible-core.mjs';
const dir='work/malazan_design/',prod=dir+'production/';
const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const same=(a,b)=>Array.isArray(a)&&a.length===b.length&&new Set(a).size===a.length&&a.every(x=>b.includes(x));
const required=(v,label)=>{if(typeof v!=='string'||!v.trim())throw Error('Missing '+label);};
const keys=(value,expected)=>{if(!value||!same(Object.keys(value),expected.split(' ')))throw Error('Unexpected magic record fields');};
export function loadMagicCases(read,cards){
 const inputs=new Map(),tracked=p=>{const s=read(p);inputs.set(p,hash(s));return JSON.parse(s);};
 const registry=tracked(prod+'magic-use-register.json'),ledger=tracked(prod+'b254-b263-evidence-review.json');
 const facts=new Map(tracked(dir+'canon_evidence_index_seed.json').claims.map(c=>[c.claimId,c]));
 const world=new Map(tracked(prod+'world-catalog.json').entries.map(e=>[e.id,e]));
 const entities=new Map(cards.map(c=>[c.id,c])),sources=new Map(ledger.claimSourceMap.map(c=>[c.claimId,c])),reviews=new Map(ledger.caseSourceMap.map(c=>[c.caseId,c]));
 if(registry.schemaVersion!==1||registry.package!=='B254-B263'||!Array.isArray(registry.cases)||reviews.size!==ledger.caseSourceMap.length||sources.size!==ledger.claimSourceMap.length)throw Error('Invalid magic registry');
 const pages=new Map(ledger.pages.map(p=>[p.path,p]));
 if(pages.size!==ledger.pages.length||ledger.reviewedPageCount!==pages.size||[...pages.values()].some(p=>!books.includes(p.book)||!Number.isInteger(p.page)||p.page<1||!/^[a-f0-9]{64}$/.test(p.sha256)))throw Error('Invalid magic source pages');
 const used=new Set(),ids=new Set();
 for(const s of registry.cases){
  keys(s,'caseId bookId title recordKind gameAdmission power participants resultStatus boundary claimIds worldDossierIds sourcePages evidenceVoices');
  if(!s.caseId?.startsWith('magic-b263-')||ids.has(s.caseId)||!books.includes(s.bookId)||s.recordKind!=='editorial-magic-case'||s.gameAdmission!=='not-admitted')throw Error('Invalid magic case');
  ids.add(s.caseId);required(s.title,'case title');required(s.boundary,'result boundary');required(s.resultStatus,'result status');
  const review=reviews.get(s.caseId);
  if(!review||review.bookId!==s.bookId||!equal(review.claimIds,s.claimIds))throw Error('Unreviewed magic case scope');
  if(!s.claimIds?.length||new Set(s.claimIds).size!==s.claimIds.length)throw Error('Missing or duplicate magic claims');
  const cc=s.claimIds.map(id=>{
   const c=facts.get(id),l=sources.get(id);
   if(!c||!l||c.claimType!=='magic'||c.claimSummary!==l.summary||c.entityId!==l.entityId||!equal(l.bookGates,[s.bookId])||c.safeVisibleFromBook!==s.bookId||c.spoilerGate?.visibleFromBook!==s.bookId||c.firstAppearsBook!==s.bookId||!c.evidenceRefs?.length)throw Error('Unsafe or unresolved magic claim: '+id);
   if(!equal(c.evidenceRefs.map(e=>e.pageTextPath),l.sourcePages)||c.evidenceRefs.some(e=>{const pg=pages.get(e.pageTextPath);return !pg||e.bookId!==s.bookId||pg.book!==e.bookId||pg.page!==e.page;}))throw Error('Magic claim source mismatch');
   used.add(id);return c;
  });
  if(!same(s.sourcePages,[...new Set(cc.flatMap(c=>c.evidenceRefs.map(e=>e.pageTextPath)))]))throw Error('Magic case source mismatch');
  if(!same(s.worldDossierIds,[...new Set(cc.map(c=>c.entityId))])||cc.some(c=>!world.get(c.entityId)?.claimIds.includes(c.claimId)))throw Error('Magic dossier mismatch');
  keys(s.power,'label attribution');required(s.power.label,'power label');
  if(!['attributed','named-in-source','unspecified'].includes(s.power.attribution)||!equal(s.power,review.reviewedPower))throw Error('Unreviewed power attribution');
  if(!s.participants?.length||new Set(s.participants.map(a=>a.entityId)).size!==s.participants.length)throw Error('Invalid magic participants');
  for(const a of s.participants){keys(a,'entityId role knowledgeAdmission repertoireAdmission');required(a.role,'local role');if(entities.get(a.entityId)?.kind!=='character'||a.knowledgeAdmission!=='not-granted'||a.repertoireAdmission!=='not-granted')throw Error('Unsafe magic participant');}
  if(!equal(s.participants,review.reviewedParticipants))throw Error('Unreviewed participant role');
  if(s.resultStatus!==review.reviewedResultStatus||s.boundary!==review.reviewedBoundary)throw Error('Unreviewed magic outcome');
  if(!Array.isArray(s.evidenceVoices)||!same(s.evidenceVoices.map(v=>v.claimId),s.claimIds))throw Error('Missing magic voices');
  for(const v of s.evidenceVoices){keys(v,'claimId sourceBook voice knowledgeAdmission');if(v.voice!==sources.get(v.claimId)?.evidenceType||v.sourceBook!==s.bookId||v.knowledgeAdmission!=='not-granted')throw Error('Unsafe magic voice');}
 }
 if(!same([...ids],[...reviews.keys()])||!same([...used],[...sources.keys()])||!same([...pages.keys()],[...new Set(ledger.claimSourceMap.flatMap(c=>c.sourcePages))]))throw Error('Unlinked magic evidence');
 return {cases:registry.cases,inputs,facts,entities};
}
export function attachMagicRoutes(cards,data){
 const map=new Map(cards.map(c=>[c.id,c]));
 for(const s of data.cases)for(const id of new Set([...s.worldDossierIds,...s.participants.map(a=>a.entityId)]))map.get(id).routes.push({label:'B263 magic: '+s.title,path:dir+'whole_bible_expansion_batch_263.md#'+s.caseId,heading:s.caseId});
}
export function renderMagicCases(data){
 const card=id=>'['+data.entities.get(id).name+'](../../catalog/editor.html#'+id+')';
 const claimCount=new Set(data.cases.flatMap(s=>s.claimIds)).size;
 let text='# B263 - Magie v konkrétních situacích\n\nDokončeno: **'+data.cases.length+' karet**, které propojují **'+claimCount+' tvrzení** z B254–B262. Integrace tato tvrzení nezapočítává znovu. Jde o vybrané pasáže ze všech deseti knih, včetně dříve probíraných událostí; nejde o úplný soupis schopností. Přehled obsahuje spoilery všech knih.\n\n[Strojový registr](production/magic-use-register.json) · [Audit zdrojů](production/b254-b263-evidence-review.json) · [Stav celého balíku](production/STAV_BIBLE_PO_B263.md).\n\nKnižní hranice zpřístupňuje doklad redaktorovi. Sama nedává postavám znalost ani nepovoluje použití v herní scéně. Odkazy na profily jsou pouze redakční navigace a nepřenášejí pozdější aliasy či fakta. Role platí pro tuto pasáž: pasažér, pozorovatel a uživatel předmětu se nestávají sesilateli. Výsledek zachovává rozdíl mezi záměrem, tvrzením a pozorováním.\n\n## Přehled situací\n\n| Kniha | Situace | Stav výsledku |\n| --- | --- | --- |\n'+data.cases.map(s=>'| `'+s.bookId+'` | ['+s.title+'](#'+s.caseId+') | '+s.resultStatus+' |').join('\n')+'\n\n## Postavy a místní role\n\nTento rejstřík neslouží jako seznam kouzel, úplný repertoár ani společná zásoba znalostí.\n\n';
 const actors=new Map();for(const s of data.cases)for(const a of s.participants){if(!actors.has(a.entityId))actors.set(a.entityId,[]);actors.get(a.entityId).push({s,role:a.role});}
 text+='| Postava | Doklad a role |\n| --- | --- |\n'+[...actors].sort((a,b)=>data.entities.get(a[0]).name.localeCompare(data.entities.get(b[0]).name)).map(([id,rows])=>'| '+card(id)+' | '+rows.map(({s,role})=>'['+s.bookId+': '+s.title+'](#'+s.caseId+') — '+role).join('; ')+' |').join('\n')+'\n\n';
 text+=data.cases.map(s=>'## '+s.caseId+'\n\n**'+s.title+'** — kniha `'+s.bookId+'`.\n\n**Účast a role:** '+s.participants.map(a=>card(a.entityId)+' ('+a.role+')').join(', ')+'.\n\n**Označení moci:** '+s.power.label+'; status `'+s.power.attribution+'`.\n\n**Výsledek:** `'+s.resultStatus+'`. '+s.boundary+'\n\n**Tematické kapitoly:** '+s.worldDossierIds.map(card).join(', ')+'.\n\n| Tvrzení | Doklad, hlas a hranice |\n| --- | --- |\n'+s.evidenceVoices.map(v=>{const c=data.facts.get(v.claimId);return '| `'+v.claimId+'` | '+c.claimSummary+' **Hlas:** '+v.voice+'. **Strany extrakce:** '+c.evidenceRefs.map(e=>e.page).join(', ')+'. |';}).join('\n')).join('\n\n');
 return text+'\n\n## Dřívější podklady\n\n[Starší kanonická bible magie](magic_warrens_users_canon_bible.md) zachovává vlastní uzavřený rozsah. Zdejší karty ji doplňují; neodvozují se z historických herních modelů cen, úrovní ani archetypů kouzel.\n';
}
