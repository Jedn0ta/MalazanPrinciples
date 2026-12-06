import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {books,hash} from './bible-core.mjs';
import {buildReaderPack} from './reader-core.mjs';
import {buildBookSources} from './game-context.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const dir='work/malazan_design/';
const indexPath=dir+'canon_evidence_index_seed.json',reviewPath=dir+'production/reader-claim-review.json';
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const index=JSON.parse(read(indexPath)),review=JSON.parse(read(reviewPath));
const counts={};
fs.mkdirSync(path.join(root,'catalog/reader'),{recursive:true});
fs.mkdirSync(path.join(root,'catalog/book-sources'),{recursive:true});
for(const book of books){
 const pack=buildReaderPack(index,review,book);
 fs.writeFileSync(path.join(root,'catalog/reader',book+'.js'),'window.MALAZ_READER_PACK = '+JSON.stringify(pack)+';\n');
 fs.writeFileSync(path.join(root,'catalog/book-sources',book+'.json'),JSON.stringify(buildBookSources(index,review,book),null,2)+'\n');
 counts[book]=pack.cards.length;
}
fs.writeFileSync(path.join(root,dir+'production/reader-manifest.json'),JSON.stringify({schemaVersion:1,boundary:'Target book for game production, not reading progress. Whole-book evidence ceiling; separate scene and character-knowledge review required.',sourceFingerprints:{[indexPath]:hash(read(indexPath)),[reviewPath]:hash(read(reviewPath))},counts},null,2)+'\n');
console.log(JSON.stringify({sourceClaimsByTargetBook:counts}));
