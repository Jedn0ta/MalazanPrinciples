import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {buildBookSources,buildGameContext} from './game-context.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const args=process.argv.slice(2),options={};
for(let i=0;i<args.length;i+=2){
 if(!['--book','--request','--out'].includes(args[i])||!args[i+1]||args[i+1].startsWith('--')||options[args[i]])throw Error('Use --book BOOK or --request FILE, and --out FILE');
 options[args[i]]=args[i+1];
}
if(!options['--out']||Boolean(options['--book'])===Boolean(options['--request']))throw Error('Explicit book or scene request and output file required');
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const index=read(path.join(root,'work/malazan_design/canon_evidence_index_seed.json'));
const review=read(path.join(root,'work/malazan_design/production/reader-claim-review.json'));
const result=options['--book']?buildBookSources(index,review,options['--book']):buildGameContext(index,review,read(path.resolve(options['--request'])));
const output=path.resolve(options['--out']);
const gameRoot=path.join(root,'game'),relative=path.relative(gameRoot,output);
if(!relative||relative.startsWith('..')||path.isAbsolute(relative)||path.extname(output)!=='.json')throw Error('Write game exports to a .json file inside this repository game/ directory');
// Exclusive create protects both authored requests and existing reviewed assets.
fs.mkdirSync(path.dirname(output),{recursive:true});fs.writeFileSync(output,JSON.stringify(result,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({output,purpose:result.purpose||'generation-context',targetBook:result.targetBook,facts:result.facts.length}));
