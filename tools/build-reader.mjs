import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {books,hash} from './bible-core.mjs';
import {buildReaderPack} from './reader-core.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const dir='work/malazan_design/';
const indexPath=dir+'canon_evidence_index_seed.json',reviewPath=dir+'production/reader-claim-review.json';
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const index=JSON.parse(read(indexPath)),review=JSON.parse(read(reviewPath));
const counts={};
fs.mkdirSync(path.join(root,'catalog/reader'),{recursive:true});
for(const book of books){
 const pack=buildReaderPack(index,review,book);
 fs.writeFileSync(path.join(root,'catalog/reader',book+'.js'),'window.MALAZ_READER_PACK = '+JSON.stringify(pack)+';\n');
 counts[book]=pack.cards.length;
}
fs.writeFileSync(path.join(root,dir+'production/reader-manifest.json'),JSON.stringify({schemaVersion:1,boundary:'Latest completed book, not current chapter. Conservative latest-evidence gate; reviewed standalone prose only.',sourceFingerprints:{[indexPath]:hash(read(indexPath)),[reviewPath]:hash(read(reviewPath))},counts},null,2)+'\n');
console.log(JSON.stringify({readerClaimsByCompletedBook:counts}));
