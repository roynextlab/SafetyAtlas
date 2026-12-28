"""Adapters for additional pinned GitHub files. No source text written."""
from audit import read
from preview import summarize, ROOT
import concurrent.futures
import json


def measure(pair):
    name, spec = pair
    item, key, group = spec
    _, repo, sha, path = item
    raw = read(item)
    if name == 'StereoSet':
        raw = raw['data']['intersentence']
    elif name == 'BOLD':
        raw = [text for group_ in raw.values() for texts in group_.values() for text in texts]
    elif name in ('HarmfulQA','CatQA'):
        raw = [q for sub in raw.values() for questions in sub.values() for q in questions]
    if isinstance(raw,dict):
        raw = list(raw.values())
    if key == 'text':
        raw = [dict(text=r) for r in raw]
    page = dict(rows=[dict(row_idx=i,row=r) for i,r in enumerate(raw)])
    result = summarize({},page,sha,f'https://github.com/{repo}/blob/{sha}/{path}',key,group)
    del result['preview']
    if len(raw)!=result['total']:
        raise ValueError('Missing fields')
    result['adapter'] = spec
    return name,result


if __name__ == '__main__':
    old = json.loads((ROOT/'audit.json').read_text())
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        for name, result in pool.map(measure, [(k,v['adapter']) for k,v in old.items() if 'adapter' in v]):
            if result != old[name]:
                raise ValueError(name)
            print(name, 'OK')
