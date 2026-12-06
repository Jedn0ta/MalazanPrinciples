"""Find review candidates in a privately supplied page corpus. Never copies book text.
Usage: python index_environment.py /private/path/to/corpus
Candidate discovery is intentionally broad; it is not canon verification.
"""
import json,re,hashlib,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
ANCHORS={
 'city':r'\bdarujhistan\b', 'lake':r'\b(?:lake azur|daru bay)\b',
 'districts':r'\b(?:daru|gadrobi|lakefront|marsh|estate|noble) (?:district|quarter)\b',
 'hills':r'\b(?:majesty|high gallows|k[’\x27]?rul.s) hill\b',
 'streets':r'\b(?:second tier|third tier|old k[’\x27]?rul.s|two.ox|twin.ox)\b',
 'landmarks':r'\b(?:phoenix inn|hinter.s tower|despot.s barbican|quip.s bar|borthen park)\b',
 'people_context':r'\b(?:baruk|simtal|d.arle|turban orr|kruppe|coll|murillio|rallick|crokus|scillara|challice|torvald nom|krul.s bar|k.rul.s bar)\b'}
CATEGORIES={
 'routes':r'\b(?:street|alley|lane|avenue|road|path|intersection|corner|gate|bridge|stairs|staircase|step|cobbl|pavement)\w*',
 'architecture':r'\b(?:roof|wall|tower|window|balcon|courtyard|arch|door|building|temple|belfry|inn|tavern|estate|palace|mansion)\w*',
 'terrain_water':r'\b(?:hill|slope|harbour|harbor|quay|dock|pier|shore|lake|bay|waterfront|island|mole)\w*',
 'vegetation':r'\b(?:garden|tree|oak|acacia|moss|weed|ivy|vine|pond|grass|shrub|root)\w*',
 'materials_light':r'\b(?:gas|lamp|blue|bronze|marble|limestone|plaster|stone|tile|copper|wood|cobble)\w*',
 'function':r'\b(?:market|bazaar|smith|merchant|workshop|warehouse|barracks|stable|fountain|well|sewer|drain)\w*'}

def build(corpus):
    rows=[];books=[]
    for path in sorted(corpus.glob('*_pages.jsonl')):
        raw=path.read_bytes();pages=[json.loads(line) for line in raw.decode('utf-8-sig').splitlines() if line.strip()]
        counts={};direct=[]
        for i,p in enumerate(pages):
            hits=[k for k,v in ANCHORS.items() if re.search(v,p['text'],re.I)]
            if hits:direct.append(i)
            counts[i]=hits
        nearby={j for i in direct for j in range(max(0,i-2),min(len(pages),i+3))}
        for i in sorted(nearby):
            p=pages[i];cats={k:len(re.findall(v,p['text'],re.I)) for k,v in CATEGORIES.items()}
            if not any(cats.values()) and not counts[i]:continue
            rows.append({'id':f"ENV-{p['book_id'].upper()}-{p['page']:03}",
                         'bookId':p['book_id'],'title':p['title'],'corpusPage':p['page'],
                         'anchorHits':counts[i],'candidateReason':'direct-match' if counts[i] else 'within-two-pages-of-match',
                         'categoryCounts':{k:v for k,v in cats.items() if v},
                         'reviewStatus':'UNREVIEWED','locationConfirmed':False,'periodCompatibility':'unreviewed'})
        books.append({'bookId':pages[0]['book_id'],'title':pages[0]['title'],'pagesScanned':len(pages),
                      'pageCorpusSha256':hashlib.sha256(raw).hexdigest(),'directCandidatePages':len(direct)})
    out={'schemaVersion':1,'authority':'discovery-index-not-canon','containsBookText':False,
         'coverage':'All pages of the ten available Book of the Fallen page corpora; other novels and editions not included.',
         'completeness':'Not exhaustive semantic recall. Names, OCR errors and indirect scene descriptions can evade discovery; false positives are expected.',
         'pageConvention':'Page field from project extraction; edition/printed-page equivalence must be checked before external citation.',
         'method':'Case-insensitive city/place/character anchors plus two adjacent pages; environment category counts aid review.',
         'books':books,'candidates':rows}
    (ROOT/'environment-candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'books':len(books),'pagesScanned':sum(b['pagesScanned'] for b in books),'candidates':len(rows),
                      'perBook':{b['bookId']:sum(r['bookId']==b['bookId'] for r in rows) for b in books}},indent=2))

if __name__=='__main__':build(Path(sys.argv[1]))
