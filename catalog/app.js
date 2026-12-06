/* Internal all-book editor: no unverified spoiler filter. Text nodes prevent source HTML injection. */
const data=window.BIBLE_DATA, $=id=>document.getElementById(id);
function node(tag,text){const n=document.createElement(tag);n.textContent=text;return n;}
function link(label,target){const a=node('a',label);a.href=target;return a;}
function readable(text){return text.replace(/\[([^\]]+)\]\([^)]+\)/g,'[$1]').replace(/\*\*/g,'').replace(/`/g,'');}
function renderCard(){
 let id;try{id=decodeURIComponent(location.hash.slice(1));}catch{return;}
 const redirect=(data.redirects||[]).find(r=>r.from===id);
 const c=data.cards.find(c=>c.id===(redirect?.to||id));if(!c)return;
 const out=$('detail');out.replaceChildren(node('h2',c.name),node('p',c.type+' · '+c.tier),node('p','Doklady v knihách: '+c.attestedBooks+' · první kotva: '+c.anchor));
 out.append(node('p',c.depth),link('Výchozí registr','../'+c.source));
 if(redirect)out.append(node('p','Tento starší odkaz byl sloučen s touto identitou; původní záznam a kontext jsou zachovány.'),link('Ověření identity','../'+redirect.source));
 for(const issue of c.issues||[]){const warning=node('p',(issue.status==='documented-ambiguity'?'Nejednoznačný doklad: ':'Otevřený obsahový nález: ')+issue.finding+' '+issue.impact);warning.className='notice';if(issue.source)warning.append(link(' Podklad','../'+issue.source));out.append(warning);}
 for(const candidate of c.reviewCandidates||[]){
  const reasons=candidate.signals.map(s=>s==='unknowns-without-explicit-review-scope'?'neznámé údaje bez vymezení rozsahu prověrky':'závěr o osudu může končit prvním výňatkem');
  const warning=node('p','Podklad k prověrce ('+(candidate.appliesToSelectedBody?'zobrazený profil':'jiný podklad této postavy')+'): '+reasons.join('; ')+'. Jde o podnět k četbě, nikoli potvrzenou chybu. ');warning.className='notice';warning.append(link('Otevřít dotčený podklad','../'+candidate.source));out.append(warning);
 }
 if(c.relationships?.length){out.append(node('h3','Souvislosti'));for(const r of c.relationships){const p=node('p','');p.append(link(r.targetName,'#'+r.target),node('span',' — '+r.label+' ['+r.visibleFromBook+'; '+r.voice+'; '+r.direction+']'));out.append(p);}}
 if(c.bodyScope)out.append(node('p',c.bodyScope));
 if(c.kind==='scene')out.append(node('p',c.domainLabel+' • '+c.catalogId+' • '+c.sourceGroup),node('p','Původní stav evidence: '+c.evidenceState+'. Záznam může sdílet téma s dalšími scénami.'));
 const routes=node('ul','');for(const r of c.routes){const li=node('li','');li.append(link(r.label,'../'+r.path),node('small',r.heading?' — oddíl '+r.heading:''));routes.append(li);}out.append(routes);
 out.append(node('h3',({summary:'Stručný souhrn',profile:'Souvislý profil','bounded-note':'Omezená scénová poznámka',scene:'Původní scénový záznam'})[c.bodyKind]||'Souvislý podklad'),node('pre',readable(c.body)||'Souvislý profil není v této kartě automaticky převzat. Použijte odkaz na dossier výše; samotná registrace jména není plnohodnotný popis.'),node('p',c.unknowns));
 for(const b of c.briefs||[]){const s=node('section','');const impact=data.manifest.briefs.find(x=>x.id===b.id);s.append(node('h3',b.title),node('p',b.scene+' · '+b.profile+' · '+impact.status),node('h4','Doložené rysy'));for(const f of b.facts)s.append(node('p',f.text+' ['+f.book+' '+f.locator+'; '+f.verification+']'));s.append(node('h4','Neznámé'));for(const u of b.unknowns)s.append(node('p',u.text+' — '+u.status+'; rozsah: '+u.scope));s.append(node('h4','Produkční volby'));for(const x of b.choices)s.append(node('p',x.text+' — '+x.status));s.append(link('Úplný podklad a závislosti','../work/malazan_design/production/briefs.json'));out.append(s);}
}
function renderList(){
 const q=$('search').value.toLocaleLowerCase(),kind=$('kind').value,domain=$('domain').value,review=$('review').value;
 const matches=data.cards.filter(c=>(!kind||c.kind===kind)&&(!domain||c.domain===domain)&&(!review||(c.reviewCandidates||[]).length)&&(c.name+' '+(c.aliases||[]).join(' ')+' '+c.type+' '+(c.domain||'')+' '+c.depth+(c.kind==='scene'?' '+c.body+' '+c.catalogId+' '+c.sourceGroup:'')).toLocaleLowerCase().includes(q));
 $('count').textContent=matches.length+' výsledků • '+data.manifest.characterCount+' postav, '+data.manifest.placeCount+' míst, '+data.manifest.worldCount+' témat světa a '+data.manifest.sceneRecordCount+' scénových záznamů (mohou se překrývat)'+(review?' • podněty k četbě, nikoli potvrzené chyby':'');
 $('list').replaceChildren(...matches.map(c=>link(c.name+(c.kind==='scene'?' ['+c.domainLabel+'; '+c.catalogId+']':''),'#'+c.id)));
}
$('open').onclick=()=>{$('gate').hidden=true;$('workspace').hidden=false;renderList();renderCard();};
$('search').oninput=renderList;$('kind').onchange=renderList;$('domain').onchange=renderList;$('review').onchange=renderList;window.addEventListener('hashchange',()=>{if(!$('workspace').hidden)renderCard();});
