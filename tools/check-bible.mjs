import {loadCharacterPortraits} from './character-portraits.mjs';
import {loadDarujhistanLocalPackages} from './darujhistan-local.mjs';
import {CURRENT,renderCurrentStatus} from './current-release.mjs';
import {loadCuratedReferences,renderCuratedReference} from './curated-reference.mjs';
import {loadRegionalCharacterStates,renderRegionalCharacterStates} from './regional-character-states.mjs';
import {loadIndividualCapabilities,renderIndividualCapabilities} from './individual-capabilities.mjs';
import {loadMagicSystemAtlas,renderMagicSystemAtlas} from './magic-system-atlas.mjs';
import {loadDarujhistanAtlas,renderDarujhistanAtlas} from './darujhistan-atlas.mjs';
import {loadMagicCases,renderMagicCases} from './magic-cases.mjs';
import {loadThematicScenes,renderThematicScenes} from './thematic-scenes.mjs';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import vm from 'node:vm';
import {gunzipSync} from 'node:zlib';
import {hash,impact,validateBrief,sourcePath} from './bible-core.mjs';
import {buildReaderPack} from './reader-core.mjs';
import {buildBookSources} from './game-context.mjs';
import {loadWorldCatalog,attachWorldRelationships} from './world-catalog.mjs';
import {loadSceneCatalogs} from './scene-catalog.mjs';
import {attachCharacterBodies} from './character-body-routes.mjs';
import {buildBookCoverage,renderBookCoverage} from './book-coverage.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const read=p=>fs.readFileSync(sourcePath(root,p),'utf8');
const context={window:{}};vm.runInNewContext(read('catalog/data.js'),context);const {cards,manifest}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
const errors=[];let links=0;
const curated=loadCuratedReferences(read);
for(const entry of curated.registry.entries)if(read(entry.source)!==renderCuratedReference(curated,entry))errors.push('Stale curated reference: '+entry.batch);
if(read('work/malazan_design/production/CURRENT_STATUS.md')!==renderCurrentStatus(CURRENT))errors.push('Stale current status');
const regionalStates=loadRegionalCharacterStates(read,cards);
for(const [kind,batch,key] of [['geography',303,'regionalGeographyEntryCount'],['character-state',313,'characterStateEntryCount']]){if(read('work/malazan_design/whole_bible_expansion_batch_'+batch+'.md')!==renderRegionalCharacterStates(regionalStates,kind))errors.push('Stale register: '+kind);if(manifest[key]!==regionalStates.entries.filter(e=>e.kind===kind).length)errors.push('Stale register count: '+kind);}
loadDarujhistanLocalPackages(read,cards);
loadCharacterPortraits(read,cards);
const capabilities=loadIndividualCapabilities(read,cards);
if(read('work/malazan_design/whole_bible_expansion_batch_293.md')!==renderIndividualCapabilities(capabilities))errors.push('Stale individual capabilities');
if(manifest.individualCapabilityCount!==capabilities.entries.length)errors.push('Stale capability count');
const systems=loadMagicSystemAtlas(read,cards);
if(read('work/malazan_design/whole_bible_expansion_batch_283.md')!==renderMagicSystemAtlas(systems))errors.push('Stale magic system atlas');
if(manifest.magicSystemEntryCount!==systems.entries.length)errors.push('Stale magic system count');
const atlas=loadDarujhistanAtlas(read,cards);
if(read('work/malazan_design/whole_bible_expansion_batch_273.md')!==renderDarujhistanAtlas(atlas))errors.push('Stale Darujhistan atlas');
const coverage=buildBookCoverage(read);
if(JSON.stringify(coverage)!==JSON.stringify(JSON.parse(read('work/malazan_design/production/book-coverage-after-'+CURRENT.snapshot.toLowerCase()+'.json'))))errors.push('Stale book coverage inventory');
for(const b of coverage.books){const p='work/malazan_design/production/coverage-'+b.book+'-after-'+CURRENT.snapshot.toLowerCase()+'.md';if(read(p)!==renderBookCoverage(b,CURRENT.snapshot))errors.push('Stale book coverage page: '+b.book);for(const m of read(p).matchAll(/\[[^\]]*\]\(([^)]+)\)/g)){if(/^https?:/.test(m[1]))continue;links++;const target=path.resolve(root,path.dirname(p),m[1].split('#')[0]);if(!fs.existsSync(target))errors.push('Broken inventory link: '+p+' -> '+m[1]);}}
const thematic=loadThematicScenes(read,cards);
if(read('work/malazan_design/whole_bible_expansion_batch_253.md')!==renderThematicScenes(thematic))errors.push('Stale thematic scene document');
if(manifest.editorialSceneDossierCount!==thematic.scenes.length||manifest.relationshipStateCount!==thematic.states.length)errors.push('Stale thematic counts');
const magic=loadMagicCases(read,cards);
if(read('work/malazan_design/whole_bible_expansion_batch_263.md')!==renderMagicCases(magic))errors.push('Stale magic document');
if(manifest.magicCaseCount!==magic.cases.length)errors.push('Stale magic case count');
const readerManifest=JSON.parse(read('work/malazan_design/production/reader-manifest.json'));
for(const [p,h] of Object.entries(readerManifest.sourceFingerprints))if(hash(read(p))!==h)errors.push('Stale reader input: '+p);
const readerIndex=JSON.parse(read('work/malazan_design/canon_evidence_index_seed.json'));
const readerReview=JSON.parse(read('work/malazan_design/production/reader-claim-review.json'));
for(const [book,count] of Object.entries(readerManifest.counts)){
 const context={window:{}};vm.runInNewContext(read('catalog/reader/'+book+'.js'),context);
 const actual=context.window.MALAZ_READER_PACK,expected=buildReaderPack(readerIndex,readerReview,book);
 if(JSON.stringify(actual)!==JSON.stringify(expected)||count!==actual.cards.length)errors.push('Stale reader pack: '+book);
 if(JSON.stringify(JSON.parse(read('catalog/book-sources/'+book+'.json')))!==JSON.stringify(buildBookSources(readerIndex,readerReview,book)))errors.push('Stale game source pool: '+book);
}
for(const [p,h] of Object.entries(manifest.sourceFingerprints))if(hash(read(p))!==h)errors.push('Stale catalog: '+p);
if(new Set(cards.map(c=>c.id)).size!==cards.length)errors.push('Duplicate ID');
const scenes=loadSceneCatalogs(read,cards.filter(c=>c.kind!=='scene'));
if(scenes.cards.length!==manifest.sceneRecordCount||JSON.stringify(scenes.counts)!==JSON.stringify(manifest.sceneRecordsByDomain))errors.push('Stale scene inventory');
for(const expected of scenes.cards){const actual=cards.find(c=>c.id===expected.id);if(!actual||Object.keys(expected).some(k=>JSON.stringify(actual[k])!==JSON.stringify(expected[k])))errors.push('Stale scene record: '+expected.id);}
const routes=JSON.parse(read('work/malazan_design/production/character-body-routes.json'));
const routedIds=new Set(routes.entries.map(r=>r.id));
const reconstructed=cards.filter(c=>c.kind==='character').map(c=>({...c,body:routedIds.has(c.id)?undefined:c.body,routes:[]}));
attachCharacterBodies(read,reconstructed);
for(const c of reconstructed){const actual=cards.find(x=>x.id===c.id);if(['body','bodySource','bodyKind','bodyScope'].some(k=>actual[k]!==c[k]))errors.push('Stale routed body: '+c.id);}
for(const [key,count] of Object.entries({characterCount:reconstructed.length,readableCharacterViews:reconstructed.filter(c=>c.body).length,substantiveCharacterViews:reconstructed.filter(c=>c.bodyKind==='profile').length,summaryCharacterViews:reconstructed.filter(c=>c.bodyKind==='summary').length,boundedCharacterNotes:reconstructed.filter(c=>c.bodyKind==='bounded-note').length}))if(manifest[key]!==count)errors.push('Stale character count: '+key);
const world=loadWorldCatalog(read,cards.filter(c=>c.kind!=='world'));
if(world.cards.length!==manifest.worldCount||world.relations.length!==manifest.worldRelationshipCount)errors.push('Stale world counts');
const expectedCards=cards.filter(c=>c.kind!=='world').map(c=>({...c,relationships:[]})).concat(world.cards);
attachWorldRelationships(expectedCards,world.relations);
for(const expected of expectedCards){const actual=cards.find(c=>c.id===expected.id);if(JSON.stringify(actual.relationships||[])!==JSON.stringify(expected.relationships||[]))errors.push('Stale relationship: '+expected.id);if(expected.kind==='world'&&(actual.body!==expected.body||JSON.stringify(actual.claimIds)!==JSON.stringify(expected.claimIds)))errors.push('Stale world dossier: '+expected.id);}
for(const c of cards)for(const r of [{path:c.source},...c.routes]){links++;if(!fs.existsSync(sourcePath(root,r.path.split('#')[0])))errors.push('Missing route: '+r.path);}
const briefs=JSON.parse(read('work/malazan_design/production/briefs.json'));
for(const b of briefs)errors.push(...validateBrief(b).map(x=>b.id+': '+x));
for(const b of impact(root,briefs))if(b.status==='requires-review')errors.push('Review required: '+b.id);
for(const p of ['work/malazan_design/production/README.md','work/malazan_design/production/DARUJHISTAN_SCENE_REVIEW.md']){
 for(const m of read(p).matchAll(/\[[^\]]*\]\(([^)]+)\)/g)){
  if(/^https?:/.test(m[1]))continue;links++;const target=path.resolve(root,path.dirname(p),m[1].split('#')[0]);if(!fs.existsSync(target))errors.push('Broken link: '+p+' -> '+m[1]);
 }
}
console.log(JSON.stringify({cards:cards.length,characters:manifest.characterCount,places:manifest.placeCount,linksChecked:links,briefs:briefs.length,errors},null,2));
if(errors.length)process.exitCode=1;
