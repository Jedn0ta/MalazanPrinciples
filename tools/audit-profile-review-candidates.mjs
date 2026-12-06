import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {hash} from './bible-core.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const dir='work/malazan_design/';
const rows=[],sourceFingerprints={};let sectionsScreened=0;
for(const name of fs.readdirSync(path.join(root,dir)).filter(n=>/^character_tier3_profile_batch_\d+\.md$/.test(n)).sort()){
 const text=fs.readFileSync(path.join(root,dir,name),'utf8');
 sourceFingerprints[dir+name]=hash(text);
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
const result={schemaVersion:1,method:'Deterministic wording screen across tier-3 profile sections, not a semantic or corpus audit. A flag can be a false positive; no record is changed by this tool.',sourceFingerprints,sectionsScreened,flaggedSections:rows.length,flaggedDeclaredClosed:rows.filter(r=>r.declaredStatus.startsWith('closed')).length,rows};
const out=path.join(root,dir,'production/profile-review-candidates.json');fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');
fs.writeFileSync(path.join(root,dir,'production/PROFILE_REVIEW_SCREEN.md'),`# Podklady k další obsahové prověrce\n\n**Jde o kandidáty k četbě, nikoli o seznam prokázaných chyb.** Tento přehled a jeho počty vytváří stejný nástroj jako [strojovou frontu](profile-review-candidates.json).\n\nNástroj prošel ${sectionsScreened} profilových oddílů v ${Object.keys(sourceFingerprints).length} dávkách. U ${rows.length} našel neznámé údaje bez výslovného rozsahu prověrky nebo závěr o osudu omezený na první výňatek. ${result.flaggedDeclaredClosed} takových oddílů pochází z dávek označených jako uzavřené. Počty se týkají podkladů, nikoli nezávisle znovu ověřených identit.\n\n## Použití\n\nV interním katalogu lze vybrat **Podklady k prověrce**. Karta uvádí konkrétní důvod i původní dokument a rozlišuje současný souvislý profil od jiného podkladu téže postavy. Upozornění není kanonickým tvrzením ani potvrzenou chybou. Chybějící upozornění není důkazem úplnosti nebo správnosti profilu.\n\n1. Pokračovat otevřenými dávkami podle [aktuálního stavu](../CURRENT_STATUS.md); potom revidovat starší kandidáty podle rizika záměny identity, smrti/přežití, nositele vlastnosti a časového stavu.\n2. Dočíst celé scény a relevantní pozdější výskyty. Rozlišit děj, promluvu, domněnku a redakční závěr. Nenalezeno v jednom výňatku neznamená neznámé ve všech knihách.\n3. Upravit autoritativní profil, návazné registry, rozsah důkazů a prioritu katalogu. Zaznamenat neřešené rozpory.\n4. Spustit \`node tools/audit-profile-review-candidates.mjs\`, potom \`node tools/build-bible.mjs\` a validace. Generátor odmítne screening, jehož zdrojové otisky už neodpovídají profilům.\n\nPředchozí přímé revize: [B74/B75](b74-b75-evidence-review.json), [B76](b76-evidence-review.json), [B77](b77-evidence-review.json), [B78](b78-evidence-review.json). Samotný screening tyto audity nenahrazuje a žádný životopis automaticky nepřepisuje.\n`);
console.log(JSON.stringify({sectionsScreened,flaggedSections:result.flaggedSections,flaggedDeclaredClosed:result.flaggedDeclaredClosed}));
