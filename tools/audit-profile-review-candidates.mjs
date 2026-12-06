import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const dir='work/malazan_design/';
const rows=[];let sectionsScreened=0;
for(const name of fs.readdirSync(path.join(root,dir)).filter(n=>/^character_tier3_profile_batch_\d+\.md$/.test(n)).sort()){
 const text=fs.readFileSync(path.join(root,dir,name),'utf8');
 const status=text.match(/Status: ([^.\n]+)/)?.[1]||'unreported';
 for(const m of text.matchAll(/^## (.+)\r?\n([\s\S]*?)(?=^## |$(?![\s\S]))/gm)){
  if(m[1].startsWith('Review boundary'))continue;
  sectionsScreened++;
  // This is a work-priority screen, never a factual verdict or automatic rewrite.
  const unknown=m[2].match(/\*\*canonical_unknowns:\*\* ([^\n]+)/)?.[1]||'';
  const outcome=m[2].match(/\*\*state_change_or_outcome:\*\* ([^\n]+)/)?.[1]||'';
  const signals=[];
  if(/\b(are|is|remain) unknown\b/i.test(unknown)&&!/(review|audit|scope|passage|page|excerpt)/i.test(unknown))signals.push('unknowns-without-explicit-review-scope');
  if(/excerpt does not establish|no later individual outcome|last (directly )?referenced|not a later individual fate/i.test(outcome))signals.push('outcome-may-stop-at-first-extract');
  if(!signals.length)continue;
  rows.push({name:m[1],source:dir+name,declaredStatus:status,signals,evidenceRequired:'Read source scene through its end and inspect later-name contexts; do not treat this heuristic as proof of error.',sourceLinks:[...new Set([...m[2].matchAll(/\]\((\.\.\/source_cache\/[^)]+)\)/g)].map(x=>x[1]))]});
 }
}
const result={schemaVersion:1,method:'Deterministic wording screen across tier-3 profile sections, not a semantic or corpus audit. A flag can be a false positive; no record is changed by this tool.',sectionsScreened,flaggedSections:rows.length,flaggedDeclaredClosed:rows.filter(r=>r.declaredStatus.startsWith('closed')).length,rows};
const out=path.join(root,dir,'production/profile-review-candidates.json');fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify({sectionsScreened,flaggedSections:result.flaggedSections,flaggedDeclaredClosed:result.flaggedDeclaredClosed}));
