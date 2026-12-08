import {loadCharacterPortraits} from './character-portraits.mjs';
import {loadDarujhistanLocalPackages,attachDarujhistanLocalRoutes} from './darujhistan-local.mjs';
import {CURRENT,renderCurrentStatus} from './current-release.mjs';
import {loadCuratedReferences,renderCuratedReference,attachCuratedRoutes} from './curated-reference.mjs';
import {loadRegionalCharacterStates,attachRegionalCharacterRoutes,renderRegionalCharacterStates} from './regional-character-states.mjs';
import {loadIndividualCapabilities,attachIndividualCapabilityRoutes,renderIndividualCapabilities} from './individual-capabilities.mjs';
import {loadMagicSystemAtlas,attachMagicSystemRoutes,renderMagicSystemAtlas} from './magic-system-atlas.mjs';
import {loadDarujhistanAtlas,attachDarujhistanRoutes,renderDarujhistanAtlas} from './darujhistan-atlas.mjs';
import {loadMagicCases,attachMagicRoutes,renderMagicCases} from './magic-cases.mjs';
import {loadThematicScenes,attachThematicRoutes,renderThematicScenes} from './thematic-scenes.mjs';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {gzipSync} from 'node:zlib';
import {hash,slug,parseCharacters,parsePlaces,impact,validateBrief,sourcePath} from './bible-core.mjs';
import {attachReviewCandidates} from './profile-review.mjs';
import {loadWorldCatalog,attachWorldRelationships} from './world-catalog.mjs';
import {attachCharacterBodies} from './character-body-routes.mjs';
import {loadSceneCatalogs} from './scene-catalog.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
import './build-reader.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const read=p=>fs.readFileSync(sourcePath(root,p),'utf8');
const write=(p,t)=>{fs.mkdirSync(path.dirname(path.join(root,p)),{recursive:true});fs.writeFileSync(path.join(root,p),t);};
const dir='work/malazan_design/';
const characters=parseCharacters(read(dir+'named_character_information_catalog.md'));
const places=parsePlaces(read(dir+'places_geography_canon_bible.md'));
const curated=loadCuratedReferences(read);
for(const entry of curated.registry.entries)write(entry.source,renderCuratedReference(curated,entry));
const world=loadWorldCatalog(read,[...characters,...places]);
const scenes=loadSceneCatalogs(read,[...characters,...places,...world.cards]);
const cards=[...characters,...places,...world.cards,...scenes.cards];
attachWorldRelationships(cards,world.relations);
if(new Set(cards.map(c=>c.id)).size!==cards.length)throw Error('Duplicate canonical card IDs');
const docs=fs.readdirSync(path.join(root,dir)).filter(n=>/^character_(audit|tier|canon).*\.md$/.test(n)).sort();
const inputs=new Map([...world.inputs,...scenes.inputs,...curated.inputs]);
for(const p of [dir+'production/current-release.json',dir+'production/b314-b363-semantic-review.json',dir+'production/b314-b363-profile-review.json'])inputs.set(p,hash(read(p)));
const thematic=loadThematicScenes(read,cards);
for(const [p,h] of thematic.inputs)inputs.set(p,h);
write(dir+'whole_bible_expansion_batch_253.md',renderThematicScenes(thematic));
const magic=loadMagicCases(read,cards);
for(const [p,h] of magic.inputs)inputs.set(p,h);
write(dir+'whole_bible_expansion_batch_263.md',renderMagicCases(magic));
const atlas=loadDarujhistanAtlas(read,cards);
for(const [p,h] of atlas.inputs)inputs.set(p,h);
write(dir+'whole_bible_expansion_batch_273.md',renderDarujhistanAtlas(atlas));
const systems=loadMagicSystemAtlas(read,cards);
for(const [p,h] of systems.inputs)inputs.set(p,h);
write(dir+'whole_bible_expansion_batch_283.md',renderMagicSystemAtlas(systems));
const capabilities=loadIndividualCapabilities(read,cards);
for(const [p,h] of capabilities.inputs)inputs.set(p,h);
write(dir+'whole_bible_expansion_batch_293.md',renderIndividualCapabilities(capabilities));
const regionalStates=loadRegionalCharacterStates(read,cards);
for(const [p,h] of regionalStates.inputs)inputs.set(p,h);
write(dir+'whole_bible_expansion_batch_303.md',renderRegionalCharacterStates(regionalStates,'geography'));
write(dir+'whole_bible_expansion_batch_313.md',renderRegionalCharacterStates(regionalStates,'character-state'));
const coverage=buildBookCoverage(read);
for(const [p,h] of Object.entries(coverage.sourceFingerprints))inputs.set(p,h);
const b234EvidencePath=dir+'production/b234-b243-evidence-review.json';inputs.set(b234EvidencePath,hash(read(b234EvidencePath)));
const b196EvidencePath=dir+'production/b196-b205-evidence-review.json';inputs.set(b196EvidencePath,hash(read(b196EvidencePath)));
const b186EvidencePath=dir+'production/b186-b195-evidence-review.json';inputs.set(b186EvidencePath,hash(read(b186EvidencePath)));
const b166EvidencePath=dir+'production/b166-b185-evidence-review.json';inputs.set(b166EvidencePath,hash(read(b166EvidencePath)));
const b151EvidencePath=dir+'production/b151-b165-evidence-review.json';inputs.set(b151EvidencePath,hash(read(b151EvidencePath)));
const b141EvidencePath=dir+'production/b141-b150-evidence-review.json';inputs.set(b141EvidencePath,hash(read(b141EvidencePath)));
const b131EvidencePath=dir+'production/b131-b140-evidence-review.json';inputs.set(b131EvidencePath,hash(read(b131EvidencePath)));
const b121EvidencePath=dir+'production/b121-b130-evidence-review.json';inputs.set(b121EvidencePath,hash(read(b121EvidencePath)));
const b111EvidencePath=dir+'production/b111-b120-evidence-review.json';inputs.set(b111EvidencePath,hash(read(b111EvidencePath)));
const b101EvidencePath=dir+'production/b101-b110-evidence-review.json';inputs.set(b101EvidencePath,hash(read(b101EvidencePath)));
write(dir+'production/book-coverage-after-'+CURRENT.snapshot.toLowerCase()+'.json',JSON.stringify(coverage,null,2)+'\n');
for(const book of coverage.books)write(dir+'production/coverage-'+book.book+'-after-'+CURRENT.snapshot.toLowerCase()+'.md',renderBookCoverage(book,CURRENT.snapshot));
const b91EvidencePath=dir+'production/b91-b94-evidence-review.json';inputs.set(b91EvidencePath,hash(read(b91EvidencePath)));
const worldEvidencePath=dir+'production/b85-b88-evidence-review.json';inputs.set(worldEvidencePath,hash(read(worldEvidencePath)));
const kchainEvidencePath=dir+'production/b89-b90-evidence-review.json';inputs.set(kchainEvidencePath,hash(read(kchainEvidencePath)));
const geographyExpansionPath=dir+'whole_bible_expansion_batch_85.md';inputs.set(geographyExpansionPath,hash(read(geographyExpansionPath)));
const overridePath=dir+'production/reviewed-profile-overrides.json';
const overrides=JSON.parse(read(overridePath));inputs.set(overridePath,hash(read(overridePath)));
const queuePath=dir+'production/semantic-review-queue.json';const queue=JSON.parse(read(queuePath));inputs.set(queuePath,hash(read(queuePath)));
const redirectsPath=dir+'production/identity-redirects.json';const redirects=JSON.parse(read(redirectsPath));inputs.set(redirectsPath,hash(read(redirectsPath)));
const censusPath=dir+'named_character_census.json';const census=JSON.parse(read(censusPath));inputs.set(censusPath,hash(read(censusPath)));
const evidencePath=dir+'production/pannion-evidence-review.json';inputs.set(evidencePath,hash(read(evidencePath)));
const expansionEvidencePath=dir+'production/b74-b75-evidence-review.json';inputs.set(expansionEvidencePath,hash(read(expansionEvidencePath)));
const b76EvidencePath=dir+'production/b76-evidence-review.json';inputs.set(b76EvidencePath,hash(read(b76EvidencePath)));
const b77EvidencePath=dir+'production/b77-evidence-review.json';inputs.set(b77EvidencePath,hash(read(b77EvidencePath)));
for(const b of ['b82','b01','b02','b03','b04']){const p=dir+'production/five-'+b+'-evidence-review.json';inputs.set(p,hash(read(p)));}
for(const p of [dir+'production/b83-b84-evidence-review.json',dir+'whole_bible_expansion_batch_84.md',dir+'production/expansion-backlog.json'])inputs.set(p,hash(read(p)));
const b81EvidencePath=dir+'production/b81-evidence-review.json';inputs.set(b81EvidencePath,hash(read(b81EvidencePath)));
const b80EvidencePath=dir+'production/b80-evidence-review.json';inputs.set(b80EvidencePath,hash(read(b80EvidencePath)));
const b79EvidencePath=dir+'production/b79-evidence-review.json';inputs.set(b79EvidencePath,hash(read(b79EvidencePath)));
const evidenceIndexPath=dir+'canon_evidence_index_seed.json';inputs.set(evidenceIndexPath,hash(read(evidenceIndexPath)));
const b78EvidencePath=dir+'production/b78-evidence-review.json';inputs.set(b78EvidencePath,hash(read(b78EvidencePath)));
const screenPath=dir+'production/profile-review-candidates.json';const screen=JSON.parse(read(screenPath));inputs.set(screenPath,hash(read(screenPath)));
const accepted=census.records.filter(r=>r.disposition==='named-character');
if(accepted.length!==characters.length||accepted.some(r=>!characters.some(c=>c.id==='character-'+slug(r.displayName))))throw Error('Census and catalog identity mismatch');
for(const r of redirects){
 const target=characters.find(c=>c.id===r.to);
 const alias=census.records.find(a=>'character-'+slug(a.displayName)===r.from&&a.disposition==='alias');
 const canonical=alias&&accepted.find(a=>a.characterId===alias.canonicalCharacterId);
 if(!target||characters.some(c=>c.id===r.from)||!canonical||'character-'+slug(canonical.displayName)!==r.to)throw Error('Invalid contextual identity redirect: '+r.from);
 (target.aliases??=[]).push(r.name);(target.retiredCardIds??=[]).push(r.from);
 (target.routes??=[]).push({label:'Contextual identity reconciliation',path:r.source});
}
for(const p of [dir+'named_character_information_catalog.md',dir+'places_geography_canon_bible.md'])inputs.set(p,hash(read(p)));
for(const c of characters){
 c.routes??=[];
 for(const m of c.depth.matchAll(/\[([^\]]+)\]\(([^)]+)\)/g))c.routes.push({label:m[1],path:dir+m[2]});
}
for(const n of docs){
 const p=dir+n, text=read(p);inputs.set(p,hash(text));
 const sections=[...text.matchAll(/^## (.+)\r?\n([\s\S]*?)(?=^## |$(?![\s\S]))/gm)];
 for(const m of sections){
  const heading=m[1].trim().toLowerCase();
  const c=characters.find(c=>c.name.toLowerCase()===heading||(c.aliases||[]).some(a=>a.toLowerCase()===heading));
  if(!c)continue;
  c.routes.push({label:n.replace('.md',''),path:p,heading:m[1]});
  // Only substantial dossier sections become the readable consolidated view.
  if(/\*\*(identity|identity_and_belonging|first_read):\*\*/.test(m[2])&&
    (overrides[c.id]===p||(!overrides[c.id]&&(!c.body||m[2].length>c.body.length)))){c.body=m[2].trim();c.bodySource=p;c.bodyKind='profile';}
 }
}
const routedBodies=attachCharacterBodies(read,characters);for(const [p,h] of routedBodies.inputs)inputs.set(p,h);
const portraits=loadCharacterPortraits(read,cards);for(const [p,h] of portraits.inputs)inputs.set(p,h);
const briefs=JSON.parse(read(dir+'production/briefs.json'));
for(const [id,p] of Object.entries(overrides)){const c=cards.find(c=>c.id===id);if(!c||c.bodySource!==p)throw Error('Reviewed profile override not resolved: '+id);}
for(const b of briefs){const errors=validateBrief(b);if(errors.length)throw Error(b.id+': '+errors.join('; '));}
const results=impact(root,briefs,process.argv.slice(2));
for(const b of briefs){
 const c=cards.find(c=>c.id===b.entity);if(!c)throw Error('Unknown brief entity '+b.entity);
 (c.briefs??=[]).push(b);
}
for(const c of cards){c.routes??=[];c.body??='';c.issues=queue.filter(q=>['open','documented-ambiguity'].includes(q.status)&&q.entities.includes(c.id));c.unknowns='The source scope determines what is known. Missing fields are not proof that all books are silent. No new semantic audit was performed by this generator.';}
const reviewScreen=attachReviewCandidates(cards,screen,read);
attachThematicRoutes(cards,thematic);
attachMagicRoutes(cards,magic);
attachDarujhistanRoutes(cards,atlas);
attachMagicSystemRoutes(cards,systems);
attachIndividualCapabilityRoutes(cards,capabilities);
attachRegionalCharacterRoutes(cards,regionalStates);
attachCuratedRoutes(cards,curated);
for(const localPlaces of loadDarujhistanLocalPackages(read,cards)){
 for(const [p,h] of localPlaces.inputs)inputs.set(p,h);
 attachDarujhistanLocalRoutes(cards,localPlaces);
}
inputs.set(dir+'production/b374-b378-plan.json',hash(read(dir+'production/b374-b378-plan.json')));
for(const p of [dir+'production/b364-b373-profile-review.json',dir+'production/b364-b373-plan.json'])inputs.set(p,hash(read(p))); 
const manifest={schemaVersion:1,currentPackage:CURRENT.package,curatedReferenceCount:curated.registry.entries.length,knowledgeCaseCount:curated.links.knowledge.length,stateChainCount:curated.links.chains.length,regionalGeographyEntryCount:regionalStates.entries.filter(e=>e.kind==='geography').length,characterStateEntryCount:regionalStates.entries.filter(e=>e.kind==='character-state').length,individualCapabilityCount:capabilities.entries.length,magicSystemEntryCount:systems.entries.length,darujhistanSpatialRelationCount:atlas.relations.length,magicCaseCount:magic.cases.length,editorialSceneDossierCount:thematic.scenes.length,relationshipStateCount:thematic.states.length,scope:'Internal editorial catalog; contains all-book spoilers. Scene records can overlap and are not unique entities. Not a reader-safe filtered edition.',characterCount:characters.length,placeCount:places.length,worldCount:world.cards.length,worldRelationshipCount:world.relations.length,sceneRecordCount:scenes.cards.length,sceneRecordsByDomain:scenes.counts,readableCharacterViews:characters.filter(c=>c.body).length,substantiveCharacterViews:characters.filter(c=>c.bodyKind==='profile').length,summaryCharacterViews:characters.filter(c=>c.bodyKind==='summary').length,boundedCharacterNotes:characters.filter(c=>c.bodyKind==='bounded-note').length,sourceFingerprints:Object.fromEntries(inputs),reviewScreen,briefs:results};
const batches=docs.filter(n=>/^character_tier3_profile_batch_/.test(n)).map(n=>{
 const text=read(dir+n);return {file:dir+n,status:text.match(/Status: ([^.\n]+)/)?.[1]||'unreported',profiles:[...text.matchAll(/^## (.+)$/gm)].map(m=>m[1]).filter(x=>x!=='Review boundary and propagation')};
});
write(dir+'production/tier3-progress.json',JSON.stringify({meaning:'Document declarations, not new independent semantic verification. Names may require explicit alias reconciliation; do not treat heading count as unique completed characters.',batchCount:batches.length,declaredClosed:batches.filter(b=>b.status.startsWith('closed')).length,declaredOpen:batches.filter(b=>b.status.startsWith('open')).length,directlyCorrected:batches.filter(b=>b.status.startsWith('corrected')).length,profileHeadings:batches.reduce((n,b)=>n+b.profiles.length,0),batches},null,2)+'\n');
write('catalog/data.js','window.BIBLE_PACKED = '+JSON.stringify(gzipSync(JSON.stringify({manifest,cards,redirects})).toString('base64'))+';\n');
write(dir+'production/impact-report.json',JSON.stringify(results,null,2)+'\n');
write(dir+'production/catalog-manifest.json',JSON.stringify(manifest,null,2)+'\n');
write(dir+'production/CURRENT_STATUS.md',renderCurrentStatus(CURRENT));
write('catalog/INDEX.md','[Darujhistan civic places and taverns B378](../work/malazan_design/production/B374_B378_DARUJHISTAN.md) · [Darujhistan local places and residents B373](../work/malazan_design/whole_bible_expansion_batch_373.md) · [Current release](../work/malazan_design/production/CURRENT_STATUS.md) · [Chronology and knowledge](../work/malazan_design/whole_bible_expansion_batch_314.md) · [Objects and life](../work/malazan_design/whole_bible_expansion_batch_343.md) · [English art and writing](../work/malazan_design/whole_bible_expansion_batch_353.md) · [Program closure](../work/malazan_design/whole_bible_expansion_batch_363.md)\n\n[Regional geography B303](../work/malazan_design/whole_bible_expansion_batch_303.md) · [Character states B313](../work/malazan_design/whole_bible_expansion_batch_313.md) · [Individual capabilities B293](../work/malazan_design/whole_bible_expansion_batch_293.md) · [Magic systems and exceptions B283](../work/malazan_design/whole_bible_expansion_batch_283.md) · [Darujhistan textual atlas B273](../work/malazan_design/whole_bible_expansion_batch_273.md) · [Expansion program](../work/malazan_design/production/B264_B363_PROGRAM.md)\n\n# Jednotné karty bible\n\nInterní katalog se spoilery všech knih. HTML prohlížeč: stáhněte repozitář a otevřete `catalog/editor.html`; GitHub samotný HTML aplikaci nevykresluje. Stabilní URL karty je `editor.html#ID`.\n\n[Karty magických situací B263](../work/malazan_design/whole_bible_expansion_batch_263.md) · [Propojené scénové podklady B253](../work/malazan_design/whole_bible_expansion_batch_253.md).\n\nPokrytí všech deseti knih: '+coverage.books.map(b=>'['+b.title+'](../'+dir+'production/coverage-'+b.book+'-after-'+CURRENT.snapshot.toLowerCase()+'.md)').join(' · ')+'.\n\n'+cards.map(c=>`- **${c.name}** — ID: \`${c.id}\`; [podklad](../${c.source})${c.routes.length?' · '+c.routes.map(r=>`[${r.label}](../${r.path})`).join(' · '):''}`).join('\n')+'\n');
console.log(JSON.stringify({characters:characters.length,places:places.length,substantiveViews:manifest.substantiveCharacterViews,briefs:briefs.length,requiresReview:results.filter(x=>x.status==='requires-review').length}));
