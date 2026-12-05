#!/usr/bin/env python3
"""Create an OpenAlex snapshot candidate for manual review."""
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import unicodedata
from datetime import datetime, timezone
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import content

AUTHOR = 'A5113014816'
API = 'https://api.openalex.org/'
OUTPUT = Path(__file__).resolve().parent.parent / 'data' / 'openalex.candidate.json'

def get(path, params=None):
    params = dict(params or {})
    key = os.environ.get('OPENALEX_API_KEY')
    url = API + path + ('?' + urlencode(params) if params else '')
    headers = {'User-Agent': 'shyandram-site-metrics/1.0'}
    if key:
        headers['Authorization'] = 'Bearer ' + key
    request = Request(url, headers=headers)
    with urlopen(request, timeout=30) as response:
        return json.load(response)

def normalized(title):
    return re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFKD', title).lower()).strip()

def nonnegative(value):
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0

def main():
    author = get('authors/' + AUTHOR)
    if author.get('id') != 'https://openalex.org/' + AUTHOR:
        raise ValueError('Unexpected author ID')
    stats = author.get('summary_stats') or {}
    values = [stats.get('h_index'), author.get('cited_by_count'), author.get('works_count')]
    if not all(nonnegative(value) for value in values):
        raise ValueError('Incomplete author metrics')
    by_title = {}
    page = 1
    while True:
        data = get('works', {'filter': 'authorships.author.id:' + AUTHOR,
                             'per-page': 100, 'page': page,
                             'select': 'id,title,cited_by_count'})
        works = data.get('results')
        total = (data.get('meta') or {}).get('count')
        if not isinstance(works, list) or not nonnegative(total):
            raise ValueError('Incomplete works response')
        for work in works:
            title, wid, citations = work.get('title'), work.get('id'), work.get('cited_by_count')
            if not isinstance(title, str) or not isinstance(wid, str) or not re.fullmatch(r'https://openalex\.org/W\d+', wid) or not nonnegative(citations):
                continue
            by_title.setdefault(normalized(title), []).append({'id': wid, 'citations': citations})
        if page * 100 >= total:
            break
        if not works or page >= 100:
            raise ValueError('Incomplete works pagination')
        page += 1
    site_titles = {}
    for pub in content.PUBLICATIONS:
        site_titles.setdefault(normalized(pub['title']), []).append(pub['id'])
    matches = {ids[0]: by_title[title][0] for title, ids in site_titles.items()
               if len(ids) == 1 and len(by_title.get(title, [])) == 1}
    snapshot = {'source': 'https://openalex.org/authors/' + AUTHOR,
                'retrieved': datetime.now(timezone.utc).date().isoformat(),
                'author': dict(zip(('h_index', 'citations', 'works'), values)), 'works': matches}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=OUTPUT.parent, delete=False) as f:
        temp = Path(f.name)
        json.dump(snapshot, f, ensure_ascii=False, indent=2)
        f.write('\n')
    temp.replace(OUTPUT)
    print(f'Wrote {OUTPUT}: {len(matches)} works matched; review before replacing the published snapshot.')

if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        print(f'OpenAlex refresh failed; published snapshot unchanged: {exc}', file=sys.stderr)
        sys.exit(1)
