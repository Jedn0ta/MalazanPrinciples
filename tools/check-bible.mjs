import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import vm from 'node:vm';
import {gunzipSync} from 'node:zlib';
import {hash,impact,validateBrief,sourcePath} from './bible-core.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const read=p=>fs.readFileSync(sourcePath(root,p),'utf8');
const context={window:{}};vm.runInNewContext(read('catalog/data.js'),context);const {cards,manifest}=JSON.parse(gunzipSync(Buffer.from(context.window.BIBLE_PACKED,'base64')));
const errors=[];let links=0;
for(const [p,h] of Object.entries(manifest.sourceFingerprints))if(hash(read(p))!==h)errors.push('Stale catalog: '+p);
if(new Set(cards.map(c=>c.id)).size!==cards.length)errors.push('Duplicate ID');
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
