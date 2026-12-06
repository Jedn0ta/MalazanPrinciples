"""Verify references against the supplied private corpus; never export book text.
Usage: python verify_sources.py /path/to/private/page/corpus
This verifies provenance and reference integrity, not the interpretation of a passage.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def verify(corpus):
    index = json.loads((ROOT / 'environment-candidates.json').read_text(encoding='utf-8'))
    reviewed = json.loads((ROOT / 'environment-reviewed.json').read_text(encoding='utf-8'))
    candidates = {row['id']: row for row in index['candidates']}
    assert len(candidates) == len(index['candidates'])
    pages = {}
    books = []
    for book in index['books']:
        raw = (corpus / (book['bookId'] + '_pages.jsonl')).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        assert digest == book['pageCorpusSha256'], book['bookId']
        rows = [json.loads(line) for line in raw.decode('utf-8-sig').splitlines() if line.strip()]
        assert len(rows) == book['pagesScanned']
        for row in rows:
            key = (book['bookId'], row['page'])
            assert key not in pages
            pages[key] = row
        books.append({'bookId': book['bookId'], 'pages': len(rows), 'sha256': digest})
    source_pages = {}
    for note in reviewed['entries']:
        ident = note['evidenceId']
        candidate = candidates[ident]
        assert candidate['bookId'] == note['bookId']
        assert candidate['corpusPage'] == note['corpusPage']
        assert candidate['reviewStatus'] == note['reviewStatus'] == 'PASSAGE_READ'
        page = pages[note['bookId'], note['corpusPage']]
        assert page['text'].strip()
        source_pages[ident] = {
            'evidenceId': ident,
            'bookId': note['bookId'],
            'corpusPage': note['corpusPage'],
            'pageTextSha256': hashlib.sha256(page['text'].encode('utf-8')).hexdigest(),
        }
    for file, collection in [('landmarks.json', 'assets'), ('placements.json', 'placements')]:
        rows = json.loads((ROOT / file).read_text(encoding='utf-8'))[collection]
        for item in rows.values() if isinstance(rows, dict) else rows:
            assert all(ref in source_pages for ref in item['sourceEvidence'])
    report = {
        'status': 'PASS', 'containsBookText': False,
        'scope': 'Corpus hashes, page existence, review flags and asset/placement references; not semantic verification.',
        'books': books, 'pagesScanned': len(pages),
        'candidatePages': len(candidates), 'reviewedNotes': len(reviewed['entries']),
        'reviewedPages': len(source_pages), 'sources': list(source_pages.values()),
    }
    (ROOT / 'source-verification-report.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('SOURCE_REFERENCES_PASS', len(books), len(candidates), len(source_pages))


if __name__ == '__main__':
    verify(Path(sys.argv[1]))
