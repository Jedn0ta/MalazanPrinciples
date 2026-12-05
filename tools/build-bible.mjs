import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {gzipSync} from 'node:zlib';
import {hash,slug,parseCharacters,parsePlaces,impact,validateBrief} from './bible-core.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const write=(p,t)=>{fs.mkdirSync(path.dirname(path.join(root,p)),{recursive:true});fs.writeFileSync(path.join(root,p),t);};
const dir='work/malazan_design/';
const characters=parseCharacters(read(dir+'named_character_information_catalog.md'));
const places=parsePlaces(read(dir+'places_geography_canon_bible.md'));
const cards=[...characters,...places];
if(new Set(cards.map(c=>c.id)).size!==cards.length)throw Error('Duplicate canonical card IDs');
const docs=fs.readdirSync(path.join(root,dir)).filter(n=>/^character_(audit|tier|canon).*\.md$/.test(n)).sort();
const inputs=new Map();
for(const p of [dir+'named_character_information_catalog.md',dir+'places_geography_canon_bible.md'])inputs.set(p,hash(read(p)));
for(const c of characters){
 c.routes=[];
 for(const m of c.depth.matchAll(/\[([^\]]+)\]\(([^)]+)\)/g))c.routes.push({label:m[1],path:dir+m[2]});
}
for(const n of docs){
 const p=dir+n, text=read(p);inputs.set(p,hash(text));
 const sections=[...text.matchAll(/^## (.+)\r?\n([\s\S]*?)(?=^## |$(?![\s\S]))/gm)];
 for(const m of sections){
  const c=characters.find(c=>c.name.toLowerCase()===m[1].trim().toLowerCase());
  if(!c)continue;
  c.routes.push({label:n.replace('.md',''),path:p,heading:m[1]});
  // Only substantial dossier sections become the readable consolidated view.
  if(/\*\*(identity|identity_and_belonging|first_read):\*\*/.test(m[2])&&(!c.body||m[2].length>c.body.length))c.body=m[2].trim();
 }
}
const briefs=JSON.parse(read(dir+'production/briefs.json'));
for(const b of briefs){const errors=validateBrief(b);if(errors.length)throw Error(b.id+': '+errors.join('; '));}
const results=impact(root,briefs,process.argv.slice(2));
for(const b of briefs){
 const c=cards.find(c=>c.id===b.entity);if(!c)throw Error('Unknown brief entity '+b.entity);
 (c.briefs??=[]).push(b);
}
for(const c of cards){c.routes??=[];c.body??='';c.unknowns='The source scope determines what is known. Missing fields are not proof that all books are silent. No new semantic audit was performed by this generator.';}
const manifest={schemaVersion:1,scope:'Internal editorial catalog; contains all-book spoilers. Not a reader-safe filtered edition.',characterCount:characters.length,placeCount:places.length,substantiveCharacterViews:characters.filter(c=>c.body).length,sourceFingerprints:Object.fromEntries(inputs),briefs:results};
write('catalog/data.js','window.BIBLE_PACKED = '+JSON.stringify(gzipSync(JSON.stringify({manifest,cards})).toString('base64'))+';\n');
write(dir+'production/impact-report.json',JSON.stringify(results,null,2)+'\n');
write(dir+'production/catalog-manifest.json',JSON.stringify(manifest,null,2)+'\n');
write('catalog/INDEX.md','# Jednotné karty bible\n\nInterní katalog se spoilery všech knih. HTML prohlížeč: stáhněte repozitář a otevřete `catalog/index.html`; GitHub samotný HTML aplikaci nevykresluje. Stabilní URL karty je `index.html#ID`.\n\n'+cards.map(c=>`- **${c.name}** — ID: \`${c.id}\`; [podklad](../${c.source})${c.routes.length?' · '+c.routes.map(r=>`[${r.label}](../${r.path})`).join(' · '):''}`).join('\n')+'\n');
console.log(JSON.stringify({characters:characters.length,places:places.length,substantiveViews:manifest.substantiveCharacterViews,briefs:briefs.length,requiresReview:results.filter(x=>x.status==='requires-review').length}));
