from pathlib import Path
from collections import Counter
import fitz, json, re

def clean_pages(pdf):
    with fitz.open(pdf) as doc:
        pages = [p.get_text(sort=True).splitlines() for p in doc]
    pages = [[s.strip() for s in lines if s.strip()] for lines in pages]
    edges = Counter(s for lines in pages for s in set(lines[:1]+lines[-1:]))
    for number, lines in enumerate(pages, 1):
        kept = []
        for i, s in enumerate(lines):
            if i in (0, len(lines)-1) and (edges[s] >= max(2, len(pages)*0.6)
                or s.startswith('PYTHON FOUNDATIONS') or re.fullmatch(r'(?:page\s*)?\d+(?:\s*(?:of|/)\s*\d+)?', s, re.I)):
                continue
            kept.append(s)
        words = ' '.join(kept).split()
        if not words:
            print('No text. Check for scanned pages:', pdf, number)
        yield number, words

def prepare(folder='notes'):
    records = []
    for pdf in sorted(Path(folder).glob('*.[pP][dD][fF]')):
        tokens = [(w,n) for n,words in clean_pages(pdf) for w in words]
        start = 0
        while start < len(tokens):
            part = tokens[start:start+400]
            records.append(dict(id=len(records)+1,source=pdf.name,page=part[0][1],
                end_page=part[-1][1],word_count=len(part),text=' '.join(w for w,n in part)))
            if start+len(part)==len(tokens):
                break
            start += 350
    if not records:
        raise ValueError('Add text-based PDFs to notes/')
    Path('chunks.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),encoding='utf8')
    return records

def search(records, query):
    terms = set(re.findall(r'\w+', query.casefold()))
    return [r for r in records if terms and terms.issubset(re.findall(r'\w+',r['text'].casefold()))]

if __name__ == '__main__':
    records = prepare()
    for r in records:
        print(r['source'], 'page', r['page'], '-', r['end_page'], '| words', r['word_count'])
    for hit in search(records,'casefold'):
        print('Search result:',hit['source'],hit['page'])
