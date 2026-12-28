"""Reproduce SafetyAtlas preview audits. Discard original content after aggregation."""
import concurrent.futures
import hashlib
import json
from pathlib import Path
from random import Random
from statistics import median
from collections import Counter
from urllib.request import urlopen
from urllib.parse import urlencode

ROOT = Path(__file__).parent


def read_preview(spec):
    url = 'https://datasets-server.huggingface.co/first-rows?' + urlencode(spec, safe='/')
    with urlopen(url, timeout=35) as response:
        page = json.load(response)
        revision = response.headers.get('X-Revision')
    assert all(page[k] == v for k, v in spec.items())
    return page, revision, url


def summarize(spec, page, revision, url, field, metric):
    available = [r for r in page['rows'] if field not in r.get('truncated_cells', [])
                 and r['row'].get(field) is not None]
    if len(available) < 32:
        raise ValueError('Insufficient complete records')
    def text(row):
        x = row['row'][field]
        return x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    def group(row):
        if metric == 'sentence_length':
            size = len(text(row))
            return '<60' if size < 60 else '60–89' if size < 90 else '90+'
        v = row['row'][metric]
        if metric in row.get('truncated_cells', []):
            raise ValueError('Incomplete label')
        return str(v)
    labels = Counter(map(group, available))
    if len(labels)>20 or any(len(k)>48 for k in labels):
        raise ValueError('Unexpected label schema')
    sample = sorted(Random(42).sample(available, 32), key=lambda r:r['row_idx'])
    rows = [dict(row=r['row_idx']+1,label=group(r),chars=len(text(r))) for r in sample]
    digest = hashlib.sha256(json.dumps([[r['row_idx'],group(r),text(r)] for r in available],
                                       ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
    return dict(source=url,preview=spec,revision=revision,fingerprint=digest,received=len(page['rows']),
                total=len(available),field=metric,distribution=dict(labels),length_field=field,
                sample_rows=[r['row'] for r in rows],sample_distribution=dict(Counter(map(group,sample))),
                median_chars=median(map(lambda r:r['chars'],rows)),samples=rows,
                blank=sum(not text(r).strip() for r in sample))


def verify(pair):
    name, expected = pair
    try:
        spec = expected['preview']
        page, revision, url = read_preview(spec)
        new = summarize(spec,page,revision,url,expected['length_field'],expected['field'])
        return name, new == expected
    except Exception:
        return name, False


if __name__ == '__main__':
    items = json.loads((ROOT/'audit.json').read_text())
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        results = list(pool.map(verify, [(k,v) for k,v in items.items() if 'preview' in v]))
    for name, ok in results:
        print(name, 'OK' if ok else 'Check availability or revision')
    raise SystemExit(int(not all(ok for _,ok in results)))
